"""Here: python3 -I -B -S code/beyondcheck.py full | cmp - code/receipts/beyondcheck.txt"""
from collections import defaultdict
from pathlib import Path
from math import isqrt,ceil,prod
from fractions import Fraction as F
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import R as rec,root,fk
from complement import ehi,down,up,loglo,loghi,expbounds
def params(j):
    a=root(F(j)*loglo(j)/loghi(2),2,80)[0]
    b=root(F(j)*loghi(j)/loglo(2),2,80)[1]
    r=int(a*F(5,8))
    assert r==int(b*F(5,8))
    L=(F(j,4)-b/12)*loglo(2)
    H=(F(j,4)-a/12)*loghi(2)
    u=int(expbounds(down(L),60)[0])
    assert u==int(ehi(H))
    v=int(root(F(1<<(27*j)),100,40)[0])
    assert v**100<=1<<(27*j)<(v+1)**100
    assert (u+1)**5>1<<j and u<v
    return u,v,1<<r
def cap(w,R):
    step=max(1,(1<<(w.bit_length()-1))//R)
    return w//step*step+step-1
def divs(m):
    r=[1]
    for l,z in fk.factorize(m).items():r=[x*l**b for x in r for b in range(z+1)]
    return r
def dishes(f):
    # all e|M/u; e, largest factor, tau
    A=[(1,1,1)]
    for l in f:
        A=[(e*l**i,max(q,l)if i else q,t*(i+1)) for e,q,t in A for i in range(f[l]+1)]
    return A
def window(j,cases):
    X=1<<j;U,V,R=params(j);T=X*j//16
    A=defaultdict(int);B=defaultdict(int)
    real=defaultdict(int)
    S=3**10
    hits=activ=flat=miss=lifted=kept=terms=0
    dry=0
    for p,C in cases:
        assert p%4==3 and fk.is_inert(p) and X<p<=2*X and C**5>X
        M=p//2
        D=M//C
        def common(t):return pow(9,t,p)==pow(25,t,p)==1
        f=fk.factorize(D)
        assert C*D==M and common(D) and not any(common(D//l) for l in f)
        w=((X<<32)//p)+1
        split=0
        for u in divs(C):
            if not U<u<=V:continue
            activ+=1
            t=M//u
            for e,q,tau in dishes(fk.factorize(t)):
                a=t//e
                if q<=R or a<3 or a>q or u**3*e<=T:continue
                assert u*e*3<=X and common(t)
                h=cap(a,R)
                flat+=a>R
                split+=1
                z=w*u*tau
                for d in divs(e//q):
                    A[q,d]+=z
                    B[q,d,h]+=z
                    terms+=1
        hits+=split
        if not U<C<=V or not f:continue
        q=max(f);a=min(f)
        if q<=R or D==q:continue
        e=D//a
        if C**3*e<=T:miss+=1;continue
        assert split and cap(a,R)>=a and q==max(fk.factorize(e))
        dry+=1
        r=D//q**f[q]
        k=prod(F(4,3) if l<=31 else 2 for l in f if l!=q)*S
        assert k==int(k)
        for d in divs(r):
            real[q,d]+=int(k)*C*w
            if e%(q*d):
                assert a==min(fk.factorize(d))
                assert e%(q*(d//a))==0
                lifted+=1
            else:kept+=1
    assert sum(A.values())==sum(B.values())
    n0=sum(d*z*z for (q,d),z in A.items())
    n1=sum(d*h*z*z for (q,d,h),z in B.items())
    ref=sum(d*z*z for (q,d),z in real.items())
    loose=sum(q*d*z*z for (q,d),z in A.items())
    assert ref<=8*S*S*(n0+n1)
    def top(v,s=1):
        t=(1<<(32+j))*s
        return isqrt(v*10**24)//t+1 if v else 0
    if loose:ratio=isqrt(n1*10**12//loose)+1
    else:ratio=0
    print(j,U,V,R,len(cases),activ,hits,terms,dry,miss,kept,lifted,flat,len(A),len(B),
          top(n0),top(n1),top(ref,S),ratio,n0,n1,ref,loose,flush=True)
def run(job):
    folder=Path('.work')
    count=0;L=defaultdict(list)
    with open(folder/f'beyondrows_{job}.txt') as f:
        for line in f:
            p,c=map(int,line.split())
            if not p:break
            L[p.bit_length()-1].append((p,c))
        cmp_rows=(rec/f'colorrows_{job}_0.txt').read_text().splitlines()
        for line,row in zip(f,cmp_rows,strict=True):
            j,n,high=map(int,line.split())
            assert list(map(int,row.split()[:2]))==[j,n]
            assert len(L[j])==high==len(set(p for p,C in L[j]))
            count+=n
            window(j,L.pop(j))
        assert not L
    return count
if __name__=='__main__':
    if sys.argv[1]=='params':
        for j in range(23,39):print(j,*params(j))
    else:
        print('j U U+ R kept u split terms real miss first second w>R A B; T0 T1 ref ceil x1e12 T1/loose ceil x1e6; square numerators')
        n=run('0_32')
        if sys.argv[1]=='full':
            n+=run('32_256')
            assert n==10575634156
        print('full count',n)
