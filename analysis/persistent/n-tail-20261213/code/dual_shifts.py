#!/usr/bin/env python3
"""Here: python3 -I -B -S code/dual_shifts.py"""
from math import prod
from collections import Counter,defaultdict
from itertools import permutations,product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors

def fall(a,k):
    return prod(range(a-k+1,a+1))
def test(p,H,I,st):
    Q=(p-1)//H
    def norm(X,Y):
        a,b=X[:2]
        def W(S):return tuple((x-a)*I[(b-a)%p]%p for x in S)
        return W(X),W(Y)
    def rev(X,Y,undo=False):
        y=Y[-1 if undo else 0]
        def W(T):return tuple(I[(z-y)%p] for z in T)
        if undo:return norm(W(Y[:-1]),(0,)+W(X))
        return norm(W(Y[1:]),W(X)+(0,))
    def ok(X,Y):
        assert X[:2]==(0,1) and len(set(X+Y))==len(X)+len(Y)
        return all(len({pow((z-x)%p,H,p) for z in Y})==1 for x in X)
    stats={}
    for j,k in ((3,5),(4,4)):
        N=0;P=0;T=0;M=0;G=0
        mu=F(p-j,Q**j)
        num=fall(p-2,j-2)*Q**j
        for U in permutations(range(2,p),j-2):
            X=(0,1)+U
            cells=defaultdict(list)
            for w in range(2,p):
                if w not in X:cells[tuple(pow((w-x)%p,H,p) for x in X)].append(w)
            for B in cells.values():
                m=len(B)
                T+=m;P+=fall(m,2);N+=fall(m,k)
                M+=m**5
                if j==3:assert m**5<=max(16**5*H**3,F(96*H**3,p**2)**5)
                if j==4 and m>=8*max(3,mu):
                    G+=m**4
                if (8<=m<=9 and p>17) or m>=10:
                    check=permutations(B[:k])
                else: check=permutations(B,k)
                for Y in check:
                    A,C=rev(X,Y)
                    assert ok(A,C) and rev(A,C,True)==(X,Y)
                    st['maps']+=1
        assert P==fall(H-1,j)
        assert T==num*mu==fall(p-2,j-1)
        var=P+T-num*mu*mu
        assert 0<=var<=100*num*mu
        if j==3:
            # The raw computation uses ordered tuples, including repeated choices in M.
            assert M>=num*mu**5
        stats[j]=(N,M,G,mu,num)
        st['classes including empty']+=num
    assert stats[3][0]==stats[4][0]
    m=stats[4][3]
    assert stats[4][0]>=stats[4][4]*(m**4-12*m**3)+F(1,4)*stats[4][2]
    st['dual tuples']+=stats[4][0]
    st['examples']+=1

def dimensions():
    for k in range(2,8):
        for J in range(2,25):
            I=J**k
            m=(I+1)//2 if k==3 else max(1,I//k)
            assert m*I+(k-1)*m*(m-1)//2<I*I
            assert 2*I*J**(k-1)+(k-2)*J**(k-1)*(J**(k-1)-1)<=k*J**(2*k-1)
    pows=0
    for H in range(2,2000):
        for Q in range(1,51):
            p=1+H*Q
            J=1
            while 3*(J+1)**5<=2*H and 3*J*H<=p-H:J+=1
            if J<2:assert H<48 or p<4*H;continue
            I=J**3;m=(I+1)//2
            assert I-1+3*H*(J-1)<p
            C=F(I-1+3*H*(J-1),m)
            assert C**5<=max(16**5*H**3,F(96*H**3,p**2)**5)
            pows+=1
    assert F(27,2)**5*F(3,2)**2<16**5
    print('dimensions',pows)
if __name__=='__main__':
    assert __debug__
    dimensions()
    st=Counter()
    for p in (11,13,17,19,23,29,31,37,43):
        I=[0]+[pow(v,-1,p) for v in range(1,p)]
        for H in divisors(p-1):
            if H>1 and (H<p-1 or p<=13):test(p,H,I,st)
    print(st)
