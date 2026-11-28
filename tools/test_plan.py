#!/usr/bin/env python3
"""Negative tests of blueprint metadata, not actual runtime enforcement."""
import copy,unittest,re
from validate_plan import ROOT,load,validate,ready
class Checks(unittest.TestCase):
    def setUp(self):
        self.raw=load('execution/tasks.json');self.g=load('execution/gates.json');self.r=set(re.findall(r'^\| (R\d{2}) \|',(ROOT/'spec/constitution.md').read_text(),re.M))
    def task(self,i):return next(x for x in self.raw['tasks'] if x['id']==i)
    def check(self):return validate(self.raw,self.g,self.r)
    def reject(self):
        with self.assertRaises(ValueError):self.check()
    def test_valid(self):
        by,o,_=self.check();self.assertEqual(set(ready(by,o,set())),{'T001','T002','T003'})
    def test_cycle(self):self.task('T001')['dependencies']=['T008'];self.reject()
    def test_early_gate(self):self.task('T109')['dependencies'].remove('T111');self.reject()
    def test_branch_cross(self):self.task('T502')['dependencies'].append('T506');self.reject()
    def test_fake_done(self):self.task('T001')['status']='DONE';self.reject()
    def test_unauthorized_budget(self):self.task('T001')['budget_usd']=10;self.reject()
    def test_optional_default(self):self.g['initial_branch']='ui';self.reject()
    def test_gate_bypass(self):self.task('T101')['dependencies']=[];self.reject()
    def test_self_review(self):self.task('T001')['reviewer_role']='ARCH';self.reject()
    def test_path_escape(self):self.task('T001')['deliverables']=['../escape'];self.reject()
    def test_outside_scope(self):self.task('T001')['deliverables']=['unrelated/file'];self.reject()
    def test_unknown_done(self):
        b,o,_=self.check()
        with self.assertRaises(ValueError):ready(b,o,{'T999'})
    def test_unclosed_done(self):
        b,o,_=self.check()
        with self.assertRaises(ValueError):ready(b,o,{'T109'})
if __name__=='__main__':unittest.main(verbosity=2)
