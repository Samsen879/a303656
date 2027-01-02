"""Here: python3 -I -B -S code/oldjoint.py check"""
from pathlib import Path
from itertools import product
from math import prod
from fractions import Fraction as F
import contextlib,io,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from roundmass import setup,scheme,first,root
from signenergy import fk
P=7,19,163,487,1459,39367
D=19683*243
win=81*27
def tables(c):
    x=[];v=[]
    for line in (root/'oldjoint.txt').read_text().splitlines():
        key,num,*fields=line.split()
        if int(num)!=c:continue
        (x if key=='sizes' else v).append(list(map(int,fields)))
    with contextlib.redirect_stdout(io.StringIO()):
        _,choices,base=first(c)
    assert [p for p,*_ in x]==list(P)
    assert [(p,z,y,D//t) for p,(z,y,t) in choices.items()]==[tuple(z) for z in x]
    bounds=[]
    for rec,(u,old) in zip(v,base,strict=True):
        d,ct,g,s,a,b,z,fixed,a0=rec
        assert F(d,D)==old and 0<=a0<=fixed<=g<=s and 0<ct<=7*19*163
        assert F(s,D)<=u
        bounds.append((F(s,D),old))
    return x,v,bounds
def targets(p,d,z):
    if d and z==d:return (0,)
    return range(int(z>d),p)
def check(c):
    x,v,bounds=tables(c)
    cc=divmod(c,2)
    def mask(p):
        h,g=fk.periods(p)
        rows=[]
        for z in range(p):
            F=fk.fibre(p,cc,z)
            b=sum(1<<(27*i+j) for r,s in F for i in range(r,81,h) for j in range(s,27,g))
            assert b.bit_count()*h*g==len(F)*win
            rows.append(b)
        assert sum(a.bit_count() for a in rows)==win
        return rows
    M=[mask(p) for p in P[:3]]
    for d,ct,t,u,a,b,z,abz,ab in v:
        opts=[targets(p,d,zero*scale) for p,zero,_,scale in x]
        assert prod(map(len,opts[:3]))==ct
        assert (M[0][a]|M[1][b]).bit_count()*(D//win)==ab
        joint=M[0][a]|M[1][b]|M[2][z]
        assert joint.bit_count()*(D//win)==abz
        assert all(x0 in r for x0,r in zip([a,b,z],opts[:3]))
        assert max((M[0][i]|M[1][j]|M[2][k]).bit_count() for i,j,k in product(*opts[:3]))*(D//win)==t
        fee=abz
        ok=[[(joint>>(27*i+j))&1==0 for j in range(27)] for i in range(81)]
        for (p,_,_,scale),allowed in zip(x[3:],opts[3:]):
            h,g=fk.periods(p)
            A=[pow(3,cc[0]+2*i,p) for i in range(h)]
            B=[pow(5,cc[1]+2*j,p) for j in range(g)]
            hist=[0]*p
            for i,X in enumerate(A):
                valid=ok[i%81]
                for j,Y in enumerate(B):
                    if valid[j%27]:hist[(X+Y)%p]+=1
            assert sum(hist)*scale==D-abz
            fee+=max(hist[j] for j in allowed)*scale
        assert fee==u
    print(c,'branches, tested first triples, retested tail maxima',len(v),sum(x[1] for x in v),3*len(v),'PASS')
def run(stop,cap,split):
    inputs=setup(stop,cap)
    print('split',split,'joint old')
    for J in (46,47):scheme(inputs,2,J,f'combined_{J}_12_50',split,tables(2)[2])
    scheme(inputs,1,38,'manyline_38_15_50',split,tables(1)[2])
if __name__=='__main__':
    if sys.argv[1]=='check':
        for c in (1,2,3):check(c)
    else:run(*map(int,sys.argv[1:]))
