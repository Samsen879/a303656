"""Here: python3 -I -B -S code/powerstrip.py | cmp - code/receipts/powerstrip.txt
Rational thresholds for repeated top powers and direct small-axis comparisons.
"""
from fractions import Fraction as F
from math import prod,ceil,isqrt,gcd,lcm
from pathlib import Path
from functools import lru_cache
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kernelcheck import coeffs
from toppower import fk,fac
from rowlarge import single
def tree(A):
    while len(A)>1:
        if len(A)%2:A.append(1)
        A=[a*b for a,b in zip(A[::2],A[1::2])]
    return A[0] if A else 1
def eta():
    P=fk.primes_upto(3**12)[1:]
    res=[]
    for j in range(1,13):
        A=[];B=[]
        for p in P:
            if p>=3**j:break
            s=0
            while (2*s+3)**j>p*(2*s+1)**j:s+=1
            assert 1<=s<=j
            A.append((2*s+1)**j)
            B.append(p**s)
        n=tree(A);d=tree(B)
        u=(n.bit_length()-d.bit_length())//j
        while n>(d<<(u*j)):u+=1
        assert n<=(d<<(j*u)) and (u==0 or n>(d<<(j*(u-1))))
        res.append((j,F(1,j),F(u)))
    assert (2*13+1)*3**13<4**13
    for j in range(13,140):res.append((j,F(1,j),F(4**j)))
    return res
def constants():
    # Norm, dyadic grouping, individual bounds, large-power endpoints.
    assert F(24,2**55*2*511**2)<F(1,2**68)
    assert F(1096261885,10**15)+F(1,2**34)<F(11,10**7)
    assert F(4,3)*F(21,10)+6<9
    assert F(4,3)*F(41,10)+9<25
    assert F(4,3)*F(21,10)+4<16
    assert F(2000)+F(2*44**4,3)<2**22
    assert 2*44**2*2*2*2*2*6<2**19
    assert 2*3*256*1024*2**22<=2**43
    L=33
    assert 2**(L-1)>19*2**((L+1)//2)+19+13*L+1 and F('4.32')/L**2<F(1,2)
    for a in range(2,2000):
        u=F(1,a);d=F(1,3)-u/2
        assert F(2,3)/(F(4,3)-2*u/3)==F(a,2*a-1)
        assert F(5,3)/(F(7,3)-u/2)==F(10*a,14*a-3)
        assert F(5,3)/(F(7,3)-u-d/3)==F(8,3)/(F(10,3)-u+2*d/3)==F(6*a,8*a-3)
        assert F(10*a,14*a-3)<F(6*a,8*a-3)
        assert F(10*a,14*a-3)<F(8*a,10*a-1)
        assert F(5,6)*F(7,12)+F(1,12)==F(41,72)
        assert (11-13*F(5,6))/12==F(1,72)
    print('constant tests, exact endpoint identities',1998)
def sample():
    c=Counter();ex=[]
    for p in fk.inert_primes(7,1<<21):
        h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g)
        if D==1:continue
        ff=fac(D);q=max(ff);a=ff[q];Q=q**a;r=D//Q
        c['labels']+=1
        if a<2:continue
        c['repeat']+=1
        b=a-fac(n).get(q,0);U=q**b;k=D//n
        assert U==gcd(k,Q) and k//U<=r and r%(k//U)==0
        assert ((h//n)*(g//n)==k and (h//n)%U*(g//n)%U==0)
        c['complete' if b==0 else 'partial']+=1
        if Q<r:continue
        assert (Q//U)**3*k*k>=D and min(h,g)<=D//U
        c['upper']+=1
        if a==2 and b==1:
            C=(p//2)//D
            H,f=(h,g) if h%Q==0 else (g,h)
            if H<f:c['reversed']+=1
            assert H%Q==0 and f%q==0
            x=H//Q;y=f//q;d=gcd(x,y)
            assert lcm(x,y)==r and n==q*d and k==q*r//d and C*D==p//2
            c['square']+=1
            # Necessary lower bound in (680), cubed and denominators cleared.
            j=p.bit_length()-1
            R=single(p,h,g)
            if Q**6>=D**5:
                c['at5/6']+=1
                if (R*y**4)**3*D**10 <= (n*d**2*r**4*j**4)**3*Q**12:c['smallR']+=1
            if len(ex)<3 and d>1:ex.append((p,q,h,g,x,y,d,C))
    print('prime tests',*sorted(c.items()))
    print('examples p q h g x y d C',*ex)
def curves():
    t=coeffs();v=eta()
    print('j, e (j=1..12)',*(int(x[2]) for x in v[:12]))
    print('columns in order, each z times 1e6 up, t and eta indices')
    data=[('I3',1,3),('I8',1,8),('II2',2,2),('II8',2,8),('III8',3,8),
          ('IV2',4,2),('IV8',4,8),('V',5,2),('VI2',6,2),('III16',3,16),('IV16',4,16)]
    rows=[]
    for name,i,a in data:
        u=F(1,a);d=F(1,3)-u/2
        la,mu,nu,b=[
            (F(1,3),F(1,3),2*u/3,0),(F(1,3),F(4,3),u/2,1),
            (F(1,3),F(4,3),u+d/3,1),(F(1,3),F(7,3),u-2*(d if a>=5 else u)/3,0),
            (-F(1,6),F(1),F(1),2),(F(1),F(1),-u,0)][i-1]
        rows.append((la+mu,1+mu-nu,b))
    print('log2 L',*(s[0] for s in data))
    N=10**6
    for m in (10,12,14,16,20,24,32,48,64,128):
        L=1<<m
        def prep(a):
            out=[]
            for i,x,y in a:
                A=N*y;B=L*x
                if A>N*L:continue
                d=lcm(A.denominator,B.denominator)
                out.append((int(d*A),int(d*B),d,i))
            return out
        X=prep(t);Y=prep(v)
        @lru_cache(None)
        def one(z,second):
            a,b,i=0,0,None
            for A,B,d,j in (Y if second else X):
                n=A+(N-z)*B
                if not b or n*b<a*d:a,b,i=n,d,j
            return F(a,b),i
        row=[]
        for a,d,b in rows:
            def test(z):
                x,i=one(z,False);y,k=one(z,True)
                return (z*d-N*a)*L>=x+b*y+N*(108+10*m),i,k if b else 0
            l=0;h=N+1
            while h>l+1:
                z=(l+h)//2
                if test(z)[0]:h=z
                else:l=z
            if h>N:row.append('-');continue
            ok,i,k=test(h)
            assert ok and not test(l)[0]
            # Direct substitution of the selected rational pair.
            _,x,E=next(e for e in t if e[0]==i)
            _,y,H=v[k-1] if k else (0,F(0),F(0))
            assert F(h,N)>=(a+x+b*y+(108+10*m+E+b*H)/L)/(d+x+b*y)
            row.append(f'{h}/{i}/{k}')
        print(m,*row)
if __name__=='__main__':constants();curves();sample()
