#!/usr/bin/env python3
"""Here: python3 -I -B -S code/five.py"""
from math import prod,comb
from itertools import permutations,product
from fractions import Fraction as R
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from dual_shifts import fall
from rms_window import log

def sample(p,H,st):
    q=(p-1)//H
    T={}
    for j in (2,3,4,5):
        K=fall(p-2,j-2)*q**j
        M=R(H**j,p**(j-1))
        b=R(K,p**(j-2))*R(H,p)**j
        assert 1-R(20,p)<=b<=1
        C=Counter()
        for J in permutations(range(2,p),j-2):
            X=(0,1)+J
            d=Counter(tuple(pow((x-z)%p,H,p) for z in X) for x in range(2,p) if x not in J)
            C.update(d.values())
        C[0]=K-sum(C.values())
        assert C[0]>=0
        A=[R(sum(fall(l,r)*n for l,n in C.items()),K) for r in range(7)]
        Z=[sum((l-M)**r*n for l,n in C.items())/K for r in range(7)]
        assert abs(A[1]/M-1)<=R(100,p)
        assert abs(A[2]/(M*M)-1)<=R(100,H)
        assert all((l-R(p-j,q**j))**2<=(j-1)**2*p for l,n in C.items() if n)
        for r in range(7):
            assert Z[r]==sum(c*(-M)**(r-i)*comb(r,i)*A[h] for i in range(r+1)
                    for h,c in enumerate(St[i]))
            st['central']+=1
            T[j,r]=b*A[r]/M**r
        if j==5:
            s=power_coeff(4,True)
            assert Z[5]+M*Z[4]==sum(v*M**u*A[h] for (h,u),v in s.items())
            st['tails']+=1
        st['positive cells']+=K-C[0]
    for j in range(2,6):
        for r in range(3,7):
            assert T[j,r]==T[r-1,j+1]
            st['transposed']+=1
    st['tests']+=1

St=[[1]]
for n in range(1,8):
    q=St[-1]+[0]
    St.append([j*q[j]+q[j-1] for j in range(n+1)])

def power_coeff(r,weighted=False):
    D=Counter()
    for i in range(r+1):
        for h,c in enumerate(St[i+int(weighted)]):D[h,r-i]+=c*(-1)**(r-i)*comb(r,i)
    return D

def coeff():
    for r in range(1,7):
        D=power_coeff(r)
        assert sum(abs(x) for x in D.values())<10**6
        v=Counter()
        for (h,u),n in D.items():v[h+u]+=n
        if r<=4:
            assert [v[i] for i in range(r+1)]==[[0],[0,0],[0,1,0],[0,1,0,0],[0,1,3,0,0]][r]
        if r==4:
            v=Counter()
            for (h,u),n in power_coeff(r,True).items():v[h+u]+=n
            assert [v[i] for i in range(6)]==[0,1,11,3,0,0]
        R0=Counter({(0,0):1})
        for j in range(r):
            b=Counter()
            for (u,w),n in R0.items():
                b[u+1,w]+=n;b[u,w+1]+=n;b[u,w]-=n*j
            R0=b
        assert sum(abs(v) for v in R0.values())<10**6
        if r>=2:
            assert R0[r,0]==1 and R0[r-1,0]==-comb(r,2) and R0[r-2,2]==comb(r,2)
    print('coefficients passed')

def powers():
    # Bounds valid on independent rectangles in a, beta; first and last
    # comparisons with sigma are checked also at the cone vertices.
    for a in [2-R(1,100000),2+R(1,100000)]:
        for v in [R(1,4),R(1,3)+R(1,1000),a/7]:
            m=lambda j:a-(j-1)*v
            w=(a+v)/2
            assert m(5)>R('.66') and m(5)<R('1.01')
            assert w<R('1.17') and m(3)>w and 2*m(2)-w>=a
            d=min(a,2*a-7*v);u=max(0,3*v-3*a/7)
            assert min(2*m(3),2*m(4))>=d
            assert d-2*u==min(a,R(20,7)*a-13*v)
            assert R(20,7)*a-13*v>2*m(5)
    for s in (R(0),R(1,1000)):
        a=2+s/100;b=R(1,4)+s
        assert a<=8*b
        assert 6*a-4*b-4+2*s<=7-s
    assert 512*log(10)<4096
    assert 165*log(10)<1024
    assert R(4,3)-R('1.17')>R(1,100)
    print('powers passed')
if __name__=='__main__':
    assert __debug__
    coeff();powers()
    st=Counter()
    for p in (11,13,17,19,23):
        for H in divisors(p-1):
            if H>1:sample(p,H,st)
    print(st)
