#!/usr/bin/env python3
"""Reconstruct the exact G1-approved K03c candidate; optionally apply owner decisions."""
import argparse, hashlib, importlib.util, json, os, pathlib, re, shutil, subprocess, sys
P=pathlib.Path
W1='af44fecc5b102b94218d11a7be6ccf0857761afe286fc369fc6afc0b284aea3b'
NARROW='588bf41270c30701a080d947b792c84ef518331ac3484d2baed7fc38ccf49dd8'
FROZEN_REPORT='bec19da719533ce45d405698c7fb2b53c9e6925127bad1f1b42d0535e0467820'
REMOVED={(1819,1803),(2773,2765),(3661,3656)}
ADDED={(2091,2057),(2091,2077),(2091,2085)}

def check(ok,msg):
    if not ok: raise ValueError(msg)
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def mod(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
def serial(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('consolidation','history','out'):p.add_argument('--'+k,type=lambda x:P(x).resolve(),required=True)
    p.add_argument('--owner',type=lambda x:P(x).resolve())
    a=p.parse_args()
    C=a.consolidation; S=C/'_seed'; A=C/'G1-amended'; O=a.out
    O.mkdir()
    env={**os.environ,'GIT_NO_REPLACE_OBJECTS':'1','GIT_NO_LAZY_FETCH':'1'}
    prior=mod(A/'strict_amended.py','prior')
    small=mod(A/'final-three/rerun.py','three')
    small.load_prior()
    for f,s in prior.FROZEN.items():check(hashfile(S/f)==s,'frozen seed differs: '+f)
    def seedtool(f,*args,**kw):
        return subprocess.run([sys.executable,'-I','-B',str(S/'tools'/f),*map(str,args)],env=env,**kw)
    def merge(base,*append):
        seedtool('merge_batches.py','--seed',S/'seed/ledger_seed.jsonl.xz','--out-dir',O,base,*append,check=True)
    def strict(ledger,out):
        r=seedtool('validate_ledger.py','--seed',S/'seed/ledger_seed.jsonl.xz','--digests',S/'seed/digests.jsonl.xz',
                   '--taxonomy',S/'schema/route_taxonomy.json','--full','--strict','--repo',a.history,'--json',out,ledger)
        return r.returncode,load(out)
    def source(ref,path):
        return subprocess.check_output(['git','-C',str(a.history),'show',f'{ref}:{path}'],env=env)
    def rows(path):return {r['pr']:r for r in map(json.loads,path.read_bytes().splitlines())}
    def pairs(warnings):
        return {tuple(map(int,m.groups())) for w in warnings if (m:=prior.WARNING.fullmatch(w))}
    L=O/'ledger.jsonl'
    seedtool('apply_decisions.py',C/'K03a/ledger.jsonl',C/'W1/decisions.jsonl','--out',O/'w1_adjudicated.jsonl',check=True)
    merge(C/'K03a/ledger.jsonl',O/'w1_adjudicated.jsonl')
    check(hashfile(L)==W1,'W1 reconstruction hash')
    original,old=strict(L,O/'validation-original.json')
    check(original==1 and hashfile(O/'validation-original.json')==FROZEN_REPORT,'full frozen report did not reproduce')
    narrow,_=small.derive(L.read_bytes(),small.EXACT_CHANGES)
    (O/'stage.jsonl').write_bytes(narrow)
    check(hashfile(O/'stage.jsonl')==NARROW,'narrow candidate hash')
    # Render canonical CSV/STATS using the frozen merger; assert JSONL unchanged.
    merge(O/'stage.jsonl')
    check(hashfile(L)==NARROW,'canonical renderer changed G1 bytes')
    status,base=strict(L,O/'validation-narrow-strict.json')
    check(status==1 and not base['errors'] and len(base['warnings'])==85 and
          pairs(base['warnings'])==pairs(old['warnings'])-REMOVED,'unexpected narrow strict diagnostics')
    manifest=load(A/'exceptions.json')
    prior.LEDGER=NARROW
    manifest['ledger_sha256']=NARROW
    b=prior.decide(base,status,manifest,rows(L),source)
    check(b['amended_exit']==0 and len(b['verified_exceptions'])==85,'85-edge replay failed')
    serial(O/'exception-validation-85.json', b)
    if a.owner:
        d=[json.loads(s) for s in (a.owner/'decisions.jsonl').read_text().splitlines()]
        check(len(d)==2 and {v['pr'] for v in d}=={49,2091} and
              all(v['decision']=={'status':'SPINE_CANDIDATE'} for v in d),'unexpected owner decision scope')
        prev=rows(L)
        seedtool('apply_decisions.py',L,a.owner/'decisions.jsonl','--out',O/'owner-adjudicated.jsonl',check=True)
        merge(O/'stage.jsonl',O/'owner-adjudicated.jsonl')
        final=rows(L)
        check(len(prev)==len(final)==3734 and {n for n in prev if prev[n]!=final[n]}=={49,2091},'unexpected owner diff')
        for n in (49,2091):
            x,y=prev[n],final[n]
            check(x['status']=='SUPPORTING' and y['status']=='SPINE_CANDIDATE' and
                y['claim_type'] in {'PROVED','CONDITIONAL','FINITE'} and y['confidence']!='LOW' and
                len({(q['path'],q['line'],q['quote']) for q in y['evidence'] if q['line']>0})>=2,'owner eligibility')
            check(all(x[k]==y[k] for k in x if k not in ('status','evidence','notes')),'proof or deps changed')
            for ev in y['evidence']:
                if ev['line']==0:continue
                check(ev['quote'].encode() in source(y['head_sha'],ev['path']).split(b'\n')[ev['line']-1],'nonverbatim evidence')
        entries=load(a.owner/'new-exceptions.json')
        check(len(entries)==3 and {(r['parent'],r['target']) for r in entries}==ADDED,'unexpected additional exceptions')
        status,raw=strict(L,O/'validation-owner-strict.json')
        check(status==1 and not raw['errors'] and len(raw['warnings'])==88 and
            pairs(raw['warnings'])==pairs(base['warnings'])|ADDED,'unexpected owner strict diagnostics')
        manifest['edges']+=entries
        manifest['ledger_sha256']=prior.LEDGER=hashfile(L)
        x=prior.decide(raw,status,manifest,final,source)
        check(x['amended_exit']==0 and len(x['verified_exceptions'])==88,'owner exception replay failed')
        serial(O/'exception-validation-owner.json',x)
        serial(O/'exceptions-final.json',manifest)
    print('Frozen ledger SHA-256:',hashfile(L))
if __name__=='__main__':main()
