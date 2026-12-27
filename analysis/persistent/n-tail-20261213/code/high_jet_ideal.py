# OPENBLAS_NUM_THREADS=1 python3 -I -B code/high_jet_ideal.py
from collections import Counter
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
Z=s.Symbol('Z')
cnt=Counter()

def samples(d):
    return sorted(set((a,b) for a in range(d) for b in range(d)
                      if gcd(d,a,b)==1 and
                      (a==1 or b==1 or (a<=5 and b<=5))))

def ideals(d,a,b):
    u,v=next((i,j) for i,j in product(range(d),repeat=2) if (a*i+b*j-1)%d==0)
    c=9**u*25**v
    f=s.Poly(s.cyclotomic_poly(d,Z),Z)
    q=gcd(int(f(c)),c**a-9,c**b-25)
    M=gcd(9**d-1,25**d-1)
    assert M%q==0
    expected=1
    for p,h in s.factorint(M).items():
        p=int(p)
        h=int(h)
        r=d
        while r%p==0:r//=p
        if p==2:
            e=1
        else:
            assert p>5
            e=lcm(fk.order(9,p),fk.order(25,p))
        hit=e==r and pow(c,r,p)==1 and all(pow(c,r//j,p)!=1 for j in s.factorint(r))
        if hit and pow(c,a,p)==9%p and pow(c,b,p)==25%p:
            if d%p==0:
                expected*=p;cnt['ramified']+=1
            else:
                expected*=p**h;cnt['ordinary']+=1
    assert q==expected
    n=f.degree()
    z=s.zeros(n)
    for i in range(1,n):z[i,i-1]=1
    for i in range(n):z[i,n-1]=-f.nth(i)
    assert z**d==s.eye(n)
    U=z**a-9*s.eye(n)
    V=z**b-25*s.eye(n)
    assert (z**a-9*s.eye(n)).det()%q==0
    cur=s.eye(n)
    for k in range(1,5):
        cur=hermite_normal_form((U*cur).row_join(V*cur))
        assert prod(cur[i,i] for i in range(n))==q**k
        cnt['ideal powers']+=1
    if q>1:print(d,a,b,q)
    cnt['orbits tested with repetitions']+=1

def hankel():
    for T in (1,2,3,4,5,7):
        for h in range(4):
            f=lambda i:(i//T+1)**h*(i%T+1)
            L=T*(h+1)
            S=5*L
            H=s.Matrix(L,L,lambda i,j:f(int(i+j)))
            l=L
            assert H.to_DM().det()
            G=s.Matrix(l,l,lambda i,j:f(int(i+j)+S))
            P=(H.inv()*s.Matrix(l,l,lambda i,j:f(int(i+j)+1)))
            assert P**S==H.inv()*G
            assert (P**T-s.eye(l))**(h+1)==s.zeros(l)
            for r in range(T):
                m=[sum((-1)**(h-i)*s.binomial(h,i)*f(r+i*b*T) for i in range(h+1))
                   for b in (1,5)]
                assert m[0] and m[1]==5**h*m[0]
                cnt['differences']+=1
            cnt['Hankel']+=1

def bounds():
    for H in (10**6,10**9,10**20):
        B=H**3010
        # logs of n and T are controlled symbolically, never construct the factorial.
        L=H.bit_length()+2*B*B*(2*B*B).bit_length()
        assert L<=H**6100
        for t in (20000,21000,30000):
            u=H**t
            assert u//2>=10**5*H*L
            assert 2*u*1000*H<=u**2
            k=u**2
            assert 4*B**2<k
            assert 2*B<k and 100*B**7<k
            assert (8+20*k.bit_length())*1000*H<k
            cnt['bounds']+=1

def periodic():
    # C = X^a Y^b - 1, primitive odd exponent on the second axis here.
    for p in (11,17,29,53):
        for a,b in product(range(1,6),(1,3,5)):
            if gcd(a,b)>1:continue
            d=p*b
            x=b
            y=(-a)%d
            assert gcd(x,y,d)==1
            for _ in range(12):
                assert (a*x+b*y)%d==0
                assert d//gcd(x,d)==p
                x=x*2%d;y=y*2%d
                cnt['squarings']+=1

if __name__=='__main__':
    for d in (1,3,5,7,9,11,13,15,21):
        for a,b in samples(d):
            ideals(d,a,b)
    periodic();hankel();bounds();print(cnt)
