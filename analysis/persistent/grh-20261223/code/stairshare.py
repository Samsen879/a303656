"""Here: python3 -I -B -S code/stairshare.py 13 >.work/stairshare13.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixplan import Share,sp,grid,root,high,ranges,addplan,piunit,fixedparts,final
from ordpay import data

steps=[(376,0),(512,0),(576,1),(640,2),(704,3),(768,5),(832,7),
       (896,9),(960,11),(1024,13),(1088,15),(1216,18),(1344,21),
       (1472,24),(1600,27),(1728,30),(1856,33),(1984,36)]

def plan(sig,col,g):
    lines=(root/f'mixplan{sig}_cut.txt').read_text().splitlines()
    i=next(i for i,l in enumerate(lines) if l.startswith(f'result {col} 0 '))
    q={}
    for k in range(1,int(lines[i].split()[-1])+1):
        _,a,s,*t=lines[i+k].split()
        z=tuple(int(j)-20 for j in t),tuple(map(int,s))
        q[z]=addplan(g,z,int(a)/piunit)
    return q

def main(sig):
    d=data(32,2,True)
    amt=[sum(d[l][j]*2**k for l,k in steps) for j in range(52)]
    extra=F(117,2**27)+F(1,2**20)
    late=high('cut')
    print('signature',sig,'high',late,flush=True)
    for col in range(4):
        g=grid((0,1,0,2)[col])
        r,outside=fixedparts(sig,None,late,g,col,0)
        r['H']=Share([(sp(ranges[i],ranges[i+1]),w*w) for i,w in enumerate(amt)])
        a,b,Q,v=final(r,g,plan(sig,col,g),outside+extra,True)
        print('result',col,'x1e12',ceil(a*10**12),ceil(b*10**12),
              int((F(1,5)-a-b)*10**12),len(Q),flush=True)
        for p,mass in Q.items():
            print('plan',mass,''.join(map(str,p[1])),*(20+t for t in p[0]))
        for c in sorted(set(c for c,i in v)):
            print('weights',c,*(v.get((c,i),0)for i in range(32)))
if __name__=='__main__':
    main(int(sys.argv[1]))
