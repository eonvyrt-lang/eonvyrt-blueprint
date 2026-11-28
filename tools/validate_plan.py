#!/usr/bin/env python3
"""Offline planning validator. NOT a scheduler, language verifier or permission grant."""
import argparse,csv,json,re,sys
from pathlib import Path,PurePosixPath
ROOT=Path(__file__).resolve().parents[1]
def load(path):return json.loads((ROOT/path).read_text(encoding='utf-8'))
def require(ok,msg):
    if not ok:raise ValueError(msg)
def validate(raw,gates,reqs):
    tasks=raw['tasks']; by={t['id']:t for t in tasks};roles={'ARCH','SEC','EVAL','ORCH','RELEASE','QA','FORMAL','IR','BACKEND','AGENTAPI','RUNTIME','DOMAIN'};covered=set()
    require(len(by)==len(tasks)==raw['task_count'],'duplicate IDs/count')
    require(raw['blueprint_version']==gates['blueprint_version']=='0.2.0','version mismatch')
    def safe(v):
        q=PurePosixPath(v);return bool(q.parts) and not q.is_absolute() and '..' not in q.parts and '\\' not in v
    for i,t in by.items():
        require(re.fullmatch(r'T[0-6]\d{2}',i),f'bad ID {i}')
        require(t['gate']=='G'+i[1],f'gate mismatch {i}')
        require(t['owner_role'] in roles and t['reviewer_role'] in roles and t['owner_role']!=t['reviewer_role'],f'role conflict {i}')
        require(t['conditional']==(i[1] in '56'),f'conditional mismatch {i}')
        require(t['status']=='BACKLOG',f'blueprint cannot pre-mark status {i}')
        require(t['budget_usd'] is None,f'blueprint cannot authorize budget {i}')
        require(t['branch'] in {None,'ui','tensor','realtime','circuit'},f'bad branch {i}')
        require((t['branch'] is not None)==(t['gate']=='G5' and i!='T501'),f'branch mismatch {i}')
        ds=t['dependencies'];require(len(ds)==len(set(ds)) and set(ds)<=by.keys() and i not in ds,f'bad dependency {i}')
        require(all(by[d]['gate']<=t['gate'] for d in ds),f'future dependency {i}')
        require(all(by[d]['branch'] is None or by[d]['branch']==t['branch'] for d in ds),f'cross branch dependency {i}')
        require(set(t['requirements'])<=reqs and t['requirements'],f'bad requirement {i}');covered.update(t['requirements'])
        require(t['write_set'] and t['deliverables'] and t['acceptance'],f'missing contract {i}')
        require(all(safe(v) for v in t['write_set']+t['deliverables']),f'unsafe path {i}')
        require(all(any(PurePosixPath(v).is_relative_to(PurePosixPath(w)) for w in t['write_set']) for v in t['deliverables']),f'output outside scope {i}')
        require(t['max_attempts']>0 and t['max_minutes_per_attempt']>0,f'bad limits {i}')
    require(covered==reqs,f'requirements uncovered {reqs-covered}')
    order=[];active=set();anc={}
    def visit(i):
        require(i not in active,f'cycle {i}')
        if i in anc:return anc[i]
        active.add(i);a=set()
        for d in by[i]['dependencies']:a.add(d);a.update(visit(d))
        active.remove(i);anc[i]=a;order.append(i);return a
    for i in by:visit(i)
    require(set(gates['main_gates'])=={f'G{i}' for i in range(5)},'missing main gate')
    for k,info in gates['main_gates'].items():
        g=info['gate_task'];require(by[g]['gate']==k,f'bad gate task {k}')
        needed={i for i,t in by.items() if t['gate']==k and i!=g}
        require(set(info['required_tasks'])==needed and needed<=anc[g],f'gate incomplete {k}')
        prev=info['previous_gate'];require(prev==(None if k=='G0' else f'G{int(k[1])-1}'),f'bad previous gate {k}')
        if prev:
            pg=gates['main_gates'][prev]['gate_task'];require(all(pg in anc[i] for i,t in by.items() if t['gate']==k),f'gate bypass {k}')
    require(gates['dispatch_requires_owner_authorization'] and gates['g5']['requires_separate_owner_approval'] and gates['g6']['requires_separate_owner_approval'],'missing authorization policy')
    require(gates['initial_branch'] is None and gates['initial_g6_authorized'] is False,'unsafe default')
    require(gates['g5']['requires']==gates['g6']['requires']=='T407' and gates['g5']['requires_decision']==gates['g6']['requires_decision']=='go','bad optional prerequisites')
    require('T407' in anc['T501'],'G5 approval bypass')
    require(set(gates['g5']['branches'])=={'ui','tensor','realtime','circuit'},'branch list')
    for b,info in gates['g5']['branches'].items():
        g=info['gate_task'];need={i for i,t in by.items() if t['branch']==b and i!=g}
        require(by[g]['branch']==b and set(info['required_tasks'])==need and need<=anc[g],f'branch gate incomplete {b}')
        require(all('T501' in anc[i] for i,t in by.items() if t['branch']==b),f'branch bypass {b}')
    g=gates['g6']['gate_task'];need={i for i,t in by.items() if t['gate']=='G6' and i!=g}
    require(set(gates['g6']['required_tasks'])==need and need<=anc[g] and all('T407' in anc[i] for i,t in by.items() if t['gate']=='G6'),'G6 gate incomplete')
    return by,order,anc

def ready(by,order,done):
    require(done<=by.keys(),'unknown done IDs')
    require(all(set(by[i]['dependencies'])<=done for i in done),'done set not dependency-closed')
    require(all(not by[i]['conditional'] for i in done),'optional tasks not accepted by hypothetical main-path query')
    return [i for i in order if i not in done and not by[i]['conditional'] and set(by[i]['dependencies'])<=done]
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--ready',action='store_true');ap.add_argument('--done',nargs='*',default=[],help='Hypothetical completed main path IDs; not evidence or authorization');a=ap.parse_args()
    raw=load('execution/tasks.json');gates=load('execution/gates.json');reqs=set(re.findall(r'^\| (R\d{2}) \|',(ROOT/'spec/constitution.md').read_text(),re.M))
    by,order,anc=validate(raw,gates,reqs)
    with (ROOT/'research/sources.csv').open(encoding='utf-8-sig') as f:src=list(csv.DictReader(f))
    require(len({x['id'] for x in src})==len(src) and all(x['url'].startswith('https://') for x in src),'source records')
    m=load('execution/migration.json');require(len(m['mapping'])==46 and all(set(v)<=by.keys() for v in m['mapping'].values()) and set(m['new_ids'])==set(by)-set(m['mapping']),'migration mapping')
    try:import jsonschema
    except ImportError:status='SKIP (jsonschema not installed)'
    else:
        ss={x.name.split('.')[0]:json.loads(x.read_text()) for x in (ROOT/'schemas').glob('*.schema.json')}
        for s in ss.values():jsonschema.Draft202012Validator.check_schema(s)
        for t in by.values():jsonschema.validate(t,ss['task'])
        for name in ('target','genesis','engineering-model'):jsonschema.validate(load(f'examples/{name}.illustrative.json'),ss[name])
        status=f'PASS ({len(ss)} schemas, task instances, 3 illustrative examples)'
    if a.ready:
        for i in ready(by,order,set(a.done)):print(f"{i}\t{by[i]['gate']}\t{by[i]['owner_role']}\t{by[i]['title']}")
        print('HYPOTHETICAL ONLY — no task execution authorization.')
    else:
        print(f'PASS: {len(by)} tasks, {len(reqs)} requirements mapped, {len(src)} source records, acyclic DAG, main/branch gate closure, migration.')
        print('JSON Schema:',status)
        print('NOTE: No source availability, compiler, proof, hardware, actual scheduler, or authorization validated.')
if __name__=='__main__':
    try:main()
    except (ValueError,KeyError,OSError) as e:print('FAIL:',e,file=sys.stderr);sys.exit(1)
