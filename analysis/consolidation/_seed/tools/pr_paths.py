#!/usr/bin/env python3
"""For every PR: merge-base(REST base.sha, head.sha) .. head.sha, no rename detection; record a changed-path summary.

  python3 pr_paths.py --repo CLONE --pulls 'pulls_p*.json' --out pr_paths.json
The clone needs refs/pr/* (git fetch origin '+refs/pull/*/head:refs/pr/*') and the PR heads that the advertisement omits.
"""
import argparse, json, glob, subprocess, collections, sys
from concurrent.futures import ThreadPoolExecutor
ap=argparse.ArgumentParser(); ap.add_argument('--repo',required=True); ap.add_argument('--pulls',required=True); ap.add_argument('--out',required=True)
A=ap.parse_args(); REPO=A.repo
rows=[x for f in sorted(glob.glob(A.pulls)) for x in json.load(open(f))]
def git(*a):
    return subprocess.run(['git','-C',REPO,*a],capture_output=True,text=True)
def topdir(p):
    parts=p.split('/')
    if parts[0]=='analysis' and len(parts)>3 and parts[1]=='analysis':
        return 'analysis/analysis/'+parts[2]
    if parts[0] in ('analysis','archive','audit','cert','docs','output','logs','src','tests','scripts','authority','baseline','bin') and len(parts)>2:
        return parts[0]+'/'+parts[1]
    return parts[0] if len(parts)>1 else '(root)'
def one(r):
    n=r['number']; h=r['head']['sha']; b=r['base']['sha']
    mb=git('merge-base',b,h)
    if mb.returncode: return n,{'error':'merge-base: '+mb.stderr.strip()[:200]}
    mb=mb.stdout.strip()
    d=git('diff','--no-renames','--name-status',mb,h)
    if d.returncode: return n,{'error':'diff: '+d.stderr.strip()[:200]}
    st=collections.Counter(); dirs=collections.Counter(); mds=[]
    for line in d.stdout.splitlines():
        s,p=line.split('\t',1); st[s[0]]+=1; dirs[topdir(p)]+=1
        if s[0]=='A' and p.lower().endswith('.md'): mds.append(p)
    return n,{'merge_base':mb,'n_files':sum(st.values()),'status_counts':dict(st),'top_dirs':dict(dirs.most_common()),
              'added_md':sorted(mds,key=lambda x:(x.count('/'),x))[:12],'n_added_md':len(mds)}
out={}
with ThreadPoolExecutor(4) as ex:
    for n,res in ex.map(one,rows): out[n]=res
json.dump(out,open(A.out,'w'))
errs={n:v for n,v in out.items() if 'error' in v}
print('done',len(out),'errors',len(errs),list(errs.items())[:5])
