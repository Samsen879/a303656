#!/usr/bin/env python3
"""Replay: python3 -I -B code/field_checks.py"""
from math import gcd,isqrt,prod
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

def determinant(a):
    n=len(a)
    a=[row[:] for row in a]
    sign=w=1
    for i in range(n-1):
        pivot=next((j for j in range(i,n) if a[j][i]),None)
        if pivot is None:return 0
        if pivot!=i:
            a[pivot],a[i]=a[i],a[pivot]
            sign=-sign
        u=a[i][i]
        for j in range(i+1,n):
            for h in range(i+1,n):
                v=u*a[j][h]-a[j][i]*a[i][h]
                assert not v%w
                a[j][h]=v//w
        w=u
    return sign*a[-1][-1]

def rank(a,p):
    a=[[x%p for x in row] for row in a]
    k=0
    for i in range(len(a)):
        j=next((j for j in range(k,len(a)) if a[j][i]),None)
        if j is None:continue
        a[j],a[k]=a[k],a[j]
        d=pow(a[k][i],-1,p)
        for j in range(k+1,len(a)):
            if not a[j][i]:continue
            t=a[j][i]*d%p
            a[j]=[(x-t*y)%p for x,y in zip(a[j],a[k])]
        k+=1
    return k

def basis(r):
    return [(i,j) for j in range(r) for i in range(r-1)]

def multiply_col(out,r,w,i,j,c):
    # z^i t^j, with z^r=1, t^r=w.
    x=i%r
    pos=(j%r)*(r-1)
    s=c*w**(j//r)
    if x==r-1:
        for a in range(r-1):out[pos+a]-=s
    else:out[pos+x]+=s

def norm(r,w,coef):
    n=r*(r-1)
    mat=[]
    for i,j in basis(r):
        col=[0]*n
        for (a,b),c in zip(basis(r),coef):
            if c:multiply_col(col,r,w,i+a,j+b,c)
        mat.append(col)
    return determinant(mat)

def frob_test(r,w,p,e):
    n=r*(r-1)
    q=p**e
    mat=[]
    for i,j in basis(r):
        col=[0]*n
        # Reduce w-powers first for large p^e.
        multiply_col(col,r,w,q*i,(q*j)%r,pow(w,q*j//r,p))
        multiply_col(col,r,w,i,j,-1)
        mat.append(col)
    length=fk.order(p%r,r)
    if length==1 and pow(w,(p-1)//r,p)!=1:length=r
    assert n-rank(mat,p)==n*gcd(e,length)//length
    if e==1:
        assert (length==1)==(p%r==1 and len([u for u in range(p) if pow(u,r,p)==w%p])==r)

def kernels():
    rng=Random(873121)
    checked=norms=0
    for r in (3,5):
        for w in (3,5):
            n=r*(r-1)
            z=[0]*n
            z[0]=1
            b=-1 if (r,w)==(3,5) else 1
            z[r-1]=b
            v=norm(r,w,z)
            assert v==(1+b*w)**(r-1)
            assert v%r==1 and v%(r*r)!=1
            mods=[4,8,9,25,49,11,13,17,19,23,29,31,37]
            seen={m:{1} for m in mods}
            for _ in range(250):
                c=[rng.randrange(-4,5) for j in range(n)]
                v=norm(r,w,c)
                assert v>=0 and v%r==sum(c[i]*w**j for i,(_,j) in enumerate(basis(r)))**n%r
                norms+=1
                for m in mods:
                    if gcd(v,m)>1 or v%m in seen[m]:continue
                    new=set(seen[m])
                    for a in seen[m]:
                        u=a
                        while True:
                            u=u*v%m
                            if u in new:break
                            new.add(u)
                    seen[m]=new
            for m in mods:
                assert seen[m]=={a for a in range(m) if gcd(a,m)==1 and (m%r or a%r==1)}
            for p in range(7,501):
                if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
                for e in [1,2,3,4,5,6,20]:
                    frob_test(r,w,p,e)
                    checked+=1
    print("integral norms, local norm groups, Frobenius matrices",norms,4*len(mods),checked)

def gauss():
    count=0
    # Convolution in the group ring: compare primitive quadratic Gauss
    # squares at all primitive roots by the cyclotomic polynomial.
    for h in (1,3,5,7,11,13,15,21,35,55,65,77,105):
        for e in [1,4]:
            d=h*e
            if d==1:continue
            def ch(a):
                if gcd(a,d)>1:return 0
                v=-1 if e==4 and a%4==3 else 1
                for q in [3,5,7,11,13]:
                    if h%q==0 and pow(a,(q-1)//2,q)!=1:v=-v
                return v
            c=[ch(i) for i in range(d)]
            assert sum(c)==0
            # Each shift correlation is a Ramanujan sum. This checks the
            # square by Fourier transform without using polynomial packages.
            conv=[sum(c[a]*c[(b-a)%d] for a in range(d)) for b in range(d)]
            for b,val in enumerate(conv):
                x=0
                for l in range(1,d+1):
                    if d%l==0 and b%l==0:
                        t=d//l
                        mu=0 if t%4==0 else (-1)**sum(t%q==0 for q in [2,3,5,7,11,13])
                        x+=l*mu
                assert val==ch(-1)*x
            count+=1
    print("primitive quadratic Gauss products",count)

def parameters():
    assert 240*(20**2+1)<97000
    assert (2**97000+1)*10**5+2*10*12<2**98000
    assert 10*2**98000<2**100000
    assert 20*30*2**240<2**250
    assert 2**110000>40*(2**105000+2**100000+10000)
    assert 10**8>=40*40000*2
    assert 10**17>=2*6*10**7*10**8
    assert (1+12*7)**40<2**280
    assert 10**1000>2**280*(3*10**17)**40
    assert 10**1000>=(3*10**20)**40
    print("lattice and residue constants PASS")

if __name__=="__main__":
    assert __debug__
    parameters();kernels();gauss()
