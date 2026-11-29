# Contributing to the Blueprint

This repository contains the Eonvyrt planning proposal. The formal Eonvyrt implementation project is separate and private. Contributions here do not authorize work in or publication of that project.

## Current status and license

The Blueprint is not an implemented compiler or supported product. All planned execution tasks remain `BACKLOG`; a task listing is not permission to execute it.

This repository's Blueprint contents are licensed under Apache-2.0; see the root `LICENSE`. On 2026-11-29, the owner confirmed they have rights to license these contents and that the plan was produced by agents. No separate CLA/DCO policy is published; contributions intentionally submitted for inclusion are governed by Apache-2.0 Section 5 unless explicitly designated otherwise. Only submit material you are authorized to share and license. Linked or quoted third-party material remains under its own terms, and citations do not grant reuse rights. Do not include employer-confidential material, private information, secrets, or incompatible third-party content.

## Propose a change

1. Open an issue for a proposal, ambiguity, or defect. Identify the affected requirement, spec, task, gate, or source ID when known.
2. Use an RFC for changes to semantics, identity, security assumptions, evidence gates, release policy, or compatibility. Describe alternatives, consequences, migration, and a falsifiable acceptance condition.
3. Keep changes scoped to the Blueprint. Do not add formal-project implementation files or imply that a draft has been implemented or verified.
4. For new research claims, cite primary sources where available and record the URL, access date, limitations, and review status in `research/sources.csv`. Citations are not permission to copy the source.
5. For every added or materially changed file, update `research/provenance.csv` with origin, cited sources, and license/notice status. Update `SHA256SUMS` for changed and new files.
6. Describe validation actually performed. Distinguish proposal review, structural plan checks, tests, proofs, and runtime evidence; never claim evidence that was not produced.

## Review

Changes to acceptance criteria, gates, threat assumptions, schemas, or source attribution require independent review. The author does not approve their own work. Preserve stable IDs and explicit `unknown` states. A passing evidence gate does not itself authorize publication outside the project's established scope.

### Review quorum and validation when CI is absent

The task/policy names the required reviewer roles and risk tier before review begins. A protected authorization/effect contract or enforcement change requires two distinct reviewers who are not the author, including one SEC or FORMAL-equivalent reviewer; a lower-risk documentation-only clarification requires one independent reviewer unless it changes a protected contract. Any unresolved blocking finding means review is not complete. Additional requested reviewers are advisory unless explicitly assigned a required role; quorum does not require unanimous approval from every requested reviewer.

When CI is unavailable for a documentation-only proposal, run this reproducible static path from the repository root (Python 3 available as `python` and Git required):

```sh
python -c "import json,pathlib; [json.loads(p.read_text(encoding='utf-8')) for p in pathlib.Path('.').rglob('*.json') if '.git' not in p.parts]; print('JSON parse: PASS')"
python -c "import csv,pathlib,sys; files={p.as_posix() for p in pathlib.Path('.').rglob('*') if p.is_file() and '.git' not in p.parts}; rows={r['path'] for r in csv.DictReader(open('research/provenance.csv',encoding='utf-8',newline=''))}; missing=sorted(files-rows); print('provenance missing:',missing); sys.exit(bool(missing))"
python -c "import hashlib,pathlib,sys; root=pathlib.Path('.'); lines=(root/'SHA256SUMS').read_text(encoding='utf-8').splitlines(); records=[line.split('  ',1) for line in lines]; bad=[path for expected,path in records if not (root/path).is_file() or hashlib.sha256((root/path).read_bytes()).hexdigest()!=expected]; listed={path for _,path in records}; missing=sorted(p.as_posix() for p in root.rglob('*') if p.is_file() and '.git' not in p.parts and p.name!='SHA256SUMS' and p.as_posix() not in listed); print('SHA256SUMS bad:',bad,'missing:',missing); sys.exit(bool(bad or missing))"
git diff --check
```

Record every command and exit code in the proposal. This path checks JSON syntax, provenance coverage, byte integrity and whitespace only; it is not a substitute for implementation tests, proofs, runtime evidence, or a passing project gate. Authorization/effect enforcement code and release changes remain in their risk tier and require the pinned CI/runner and protected-change review; absent CI leaves them blocked.
