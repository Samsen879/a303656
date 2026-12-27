"""Here: python3 -I -B -S code/intersections.py >.work/intersections.txt
Use only the rows of a DP with the corresponding prices and cutoff.
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys,io,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nonzeroparts import parts,prefix,parse,read,native,root,groupfee,up,sq,cuts,a,b,rate
def common():
    with contextlib.redirect_stdout(io.StringIO()):
        return parts(),*prefix(),read()
bounds=[0,2**18,2**21,2**24,2**28,2**32,2**90]
# Every upper endpoint is even and > 2. Only odd prime q can occur.
def support(g):
    l,h=bounds[g:g+2]
    out=[]
    for i in range(1,35):
        bottom=3 if i==1 else cuts[i]
        if max(bottom,l+1)<min(cuts[i+1],h):
            out.append(i)
    return out
support0=[support(g) for g in range(6)]
assert support0==[list(range(i,k)) for i,k in ((1,23),(22,28),(27,30),(30,32),(31,33),(32,35))]
def sigma(p):
    w,z=rate(p)
    return z/(1-w*z)
def orig(p):
    if p<37 or p>2**24:return F(1)
    if p<101:return F(11,10)
    w,_=rate(p)
    return w/(w-1)
def price(inputs,j,c,W,weight=orig,oldrate=sigma):
    U,sm,span,x=inputs
    assert j>=38 and W>=0 and (c!=0 or W==0)
    r=max(h for h in x[c] if h<=j)
    p0,p1=native()
    past=[list(map(int,line.split())) for line in (root/'past.txt').read_text().splitlines()[6:23]]
    assert len(past)==17 and all(oldrate(t[0]+1)==oldrate(t[1]) for t in past)
    assert past[-1][1]==5000000 and all(k[1]==t[0] for k,t in zip(past,past[1:]))
    O=sum(F(t[6+c],2**148)*oldrate(t[1]) for t in past)
    def z(i=6,k=12):return sq(sum(x[c][r][i:k]))
    def P(i,k):return span(c,i,k)
    v=[0,sq(sm[c])+p0,P(2,3)+p1]+[P(s,s+1)+U[s] for s in range(3,30)]+[P(30,35)+U[30]+z()]
    m=[0]+[weight(cuts[i]) for i in range(1,30)]+[weight(2**24+1)]
    assert len(m)==len(v)==31 and min(m[1:])>=1 and m[1]==m[30]==1
    assert all(weight(cuts[i+1]-1)==m[i] for i in range(1,30))
    main=sum(w*t*t for w,t in zip(m,v))
    p=[sq(sum((m[i]*v[i])**2 for i in g)) for g in support0[:3]]
    for g,(i,k) in zip(support0[3:],[(6,7),(7,8),(8,12)]):
        p.append(m[30]*(P(g[0],g[-1]+1)+U[30]+z(i,k)))
    M=[max(m[min(i,30)] for i in g) for g in support0]
    extra=sum(h*(h*w+2*f) for h,w,f in zip(groupfee,M,p))
    high=max(M[2:])*b*b+2*b*sq(sum((h*w+f)**2 for h,w,f in zip(groupfee[2:],M[2:],p[2:])))
    D=main+extra+high+O+W+F(2,5)*a
    L=ceil(25000*(F(1,25)-D))-1
    assert D+F(L,25000)<F(1,25)<=D+F(L+1,25000) and a+F(L,10000)<=F(1,5)
    print('p',*(up(t,15) for t in p),'M',*M)
    print('pay',j,r,c,*(up(t,15) for t in (W,main,extra,high,O,D)),L,up(D+F(L,25000),15))
    return D,L
def main():
    inputs=common()
    print('support',*((g[0],g[-1]+1) for g in support0))
    print('pay J row c W main extra high old D Lx1e4 D+.4L x1e15')
    for j,u in [(51,10),(50,12),(49,12)]:
        files=[f'priority_{j}_{u}_815_4.txt',f'aux_{j}_{u}_7_4.txt']
        if j==49:files=files[:1]
        for f,cases in zip(files,((0,1,3),(2,))):
            meta,groups,_,_,val=parse(root/f)
            assert meta==(j,u,101,0)
            for c in cases:price(inputs,j,c,F(val[c][1],2**128) if c else F(0))
if __name__=='__main__':main()
