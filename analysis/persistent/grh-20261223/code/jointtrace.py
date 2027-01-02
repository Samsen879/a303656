"""Here: python3 -I -B -S code/jointtrace.py | cmp - code/receipts/jointtrace.txt"""
from collections import defaultdict,Counter
from fractions import Fraction as R
from math import prod,gcd,lcm
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,phi
from abovehalf import crt
from empirical import dlog,panel

def sizes():
    L,Z,Y,S,T,H,B=map(R,(".445",".0549",".555",".028",".191",".4448",".44499"))
    assert L+Y==1 and 36*S>R('1.001') and 2*R('.015')<Z
    assert Y+R('.44495')==R('.99995') and Y+H==R('.9998')
    assert R('.44495')>R('.4449')>H
    assert 1-B-2*S==R('.49901')<R('.4991')<R('.4992')<R('.4995')
    assert 1-B-L==R('.11001')<R('.1101')
    assert Y-B==R('.11001')
    assert R('.4992')-H>R('.054') and H-Y<R('-.11')
    assert L-B-Z<R('-.0548') and R('-.0548')+R('.00001')<R('-.054')
    assert 2*T+R('.118')==R('.5')
    assert Y-1+R('.00001')<R('-.44')
    assert R('.1101')-R('.12')<R('-.009')
    assert R('.1101')-R('.25')<R('-.13')
    assert R('.4995')-R('.4997')<R('-.00019')
    print("powers PASS")

def best(T,s,q,n):
    F=T*s*q
    groups=defaultdict(list)
    for ell in fk.primes_upto(60000):
        if ell<103:continue
        M=F*ell
        p=2*M+1
        if not fk.is_inert(p):continue
        h,g=fk.periods(p)
        A,B=M//h,M//g
        if T%A or T%B:continue
        a=gcd(A,B)
        G=next(j for j in range(2,p) if all(pow(j,2*M//d,p)!=1 for d in (2,3,5,s,q,ell)))
        def logs(v):
            x=0
            h=1
            for t in (2,9,5,s,q):
                x=crt(x,h,dlog(G,v,p,t),t)
                h*=t
            assert h==2*F and pow(G,x*ell,p)==pow(v,ell,p)
            return x
        x,z=[logs(v) for v in (3,5)]
        assert x%2 and gcd(x,F)==A and gcd(z,F)==B
        mod=T//a
        key=min((b*(x//a)%mod,b*(z//a)%mod) for b in range(mod) if gcd(b,mod)==1)
        k=A,B,key
        groups[k].append((p,ell,G,x,z))
        if len(groups[k])==n and len(set((x%T,z%T) for p,ell,G,x,z in groups[k]))>1:
            return A,B,groups[k]
    raise AssertionError("too few")

def direct(s,a,p,dot,t):
    # One monomial matrix. Add the diagonal as root multiplicities and
    # reduce exactly by Phi_(s^a).  Its normalized trace is rational.
    m=s**a;d=m//s
    c=[0]*m
    for x in range(1,m):
        if not x%s:continue
        u=x;e=0
        for _ in range(t):
            e+=u*dot;u=u*p%m
        if u==x:c[e%m]+=1
    for j in range(d):
        v=c[j+m-d]
        for k in range(j,m,d):
            c[k]-=v
    assert not any(c[1:])
    return R(c[0],m-d)

def fast(s,a,p,dot,t):
    m=s**a
    if pow(p,t,m)!=1:return R(0)
    h=dot*((p**t-1)//(p-1))
    if h%m==0:return R(1)
    if h%(m//s)==0:return -R(1,s-1)
    return R(0)

def check(T,s,q,n,C):
    A,B,pts=best(T,s,q,n)
    a=gcd(A,B)
    F=T*s*q;D=F//a;r=D//q
    assert len({x%T for p,ell,G,x,z in pts}|{z%T for p,ell,G,x,z in pts})>1
    lines=[];L=set();out=[]
    for i,(p,ell,G,x,z) in enumerate(pts):
        M=F*ell;h,g=fk.periods(p)
        X=crt(x,2*F,0,ell)
        y=crt(z,2*T,3*x,s)
        y=crt(y,2*T*s,(2+i)*x,q)
        Z=crt(y,2*F,0,ell)
        C['positions']+=1
        assert (X-x)%(2*T)==(Z-z)%(2*T)==0
        h1,g1=h//ell,g//ell
        assert lcm(h1,g1)==D
        for u,b,d in [(X,9,h1),(Z,25,g1)]:
            w=pow(G,2*u,p)
            assert pow(w,d,p)==1 and all(pow(w,d//f,p)!=1 for f in fac(d))
            assert pow(b,d,p)!=1
            C['true_excluded']+=1
        b,c=X//a,Z//a
        assert gcd(b,c,D)==1
        lines.append(frozenset((i,j) for i,j in product(range(r),repeat=2) if (b*i-c*j)%r==0))
        L.add(c*pow(b,-1,q)%q)
        out.append((p,ell,(x,z),(X,Z)))
    assert len(set(lines))==1 and len(lines[0])==r and len(L)==n
    assert sum(any((i-t*j)%q==0 for t in L) for i,j in product(range(q),repeat=2))==1+n*(q-1)
    # Test the joint trace statement on every direction with several lifts.
    for b in (s,q):
        for w,v in [(0,1)]+[(1,z) for z in range(b)]:
            for d in [1,2,3]:
                m=b**d
                N=R(0);num=0
                for i,(p,ell,old,new) in enumerate(out):
                    w0=w+b*(i%4);v0=v+b*(i%3)
                    u,z=[(w0*x+v0*y)%m for x,y in (old,new)]
                    hit=(u*z)%b==0
                    if not hit:
                        k=pow(u,-1,m)*z%m
                        assert k%b and u*k%m==z
                        C["unit"]+=1
                    num+=hit
                    M=R(0)
                    for t in [1,2,3,b,2*b,b*b]:
                        oldval,newval=(fast(b,d,p,h,t) for h in (u,z))
                        if i<2 and (d==1 or (b==7 and d==2) or (d==2 and t<=3)):
                            assert oldval==direct(b,d,p,u,t)
                            assert newval==direct(b,d,p,z,t)
                            C['direct']+=2
                        assert hit or oldval==newval
                        C['changed']+=oldval!=newval
                        C['powers']+=1
                        M=max(M,abs(oldval-newval)/t)
                    N+=M
                assert N<=2*num
                C['directions']+=1
    print('group',T,s,q,n,'A B',A,B,'p',pts[0][0],pts[-1][0],'distinct T',len({(x%T,z%T) for p,l,G,x,z in pts}))

if __name__=="__main__":
    sizes()
    C=Counter()
    for s,q in [(7,17),(7,19),(11,17),(13,23)]: check(45,s,q,6,C)
    assert C["changed"] and C["true_excluded"]==2*C["positions"]
    print(*sorted(C.items()),"PASS")
    panel(4)
    panel(32)
