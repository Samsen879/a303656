"""Here: python3 -I -B -S code/smallpacket.py | cmp - code/receipts/smallpacket.txt"""
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt,ceil
from pathlib import Path
from collections import Counter
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from needle import gamma16
from corridor import accept
S=2**192
PS=(3,5,7,11,13)
U=3*4**4
root=Path('code/receipts')

def floor3(n):
    if n==0:return 0
    x=1<<((n.bit_length()+2)//3)
    while True:
        z=(x*2+n//(x*x))//3
        if z>=x:break
        x=z
    assert x**3<=n<(x+1)**3
    return x

def fact(n):
    y=[]
    for l in PS:
        if n%l:continue
        m=1;k=0
        while n%l==0:n//=l;m*=l;k+=1
        y.append((l,m,k))
    assert n==1
    return y

def price(e):
    a=4
    for l,m,k in fact(e):
        a*=3*l-4 if k==1 else 3*(l-1)*(m//l)
    return a*4**(4-len(fact(e)))

def add(x,y):return tuple(t+s for t,s in zip(x,y))

def zeta(Q,ps):
    # Ascending order: a value propagated to a smaller key never moves twice.
    A=Q.copy()
    for l in ps:
        for r in sorted(A):
            z=A[r]
            while r%l==0:
                r//=l
                A[r]=add(A[r],z) if r in A else z
    return A

def compare():
    for b in (7,160,729,4300):
        Q={v:(v,v*v) for v in range(1,b+1,2) if 3**9*5**7*7**5*11**4%v==0}
        B=zeta(Q,PS[:4])
        for d in B:
            assert B[d]==tuple(sum(x[j] for v,x in Q.items() if v%d==0) for j in range(2))
        for j in range(2):
            assert sum(price(d)*x[j]**2 for d,x in B.items())==sum(
                U*4*gcd(d,e)*3**len(fact(gcd(d,e)))//(3*4**len(fact(gcd(d,e))))*x[j]*y[j]
                for d,x in Q.items() for e,y in Q.items())
    print('suffix sums and ordered gcd checks PASS')

def sqrtout(n,upper):
    a=10**18
    w=n*a*a
    t=U*S*S
    k=isqrt(w//t)
    return k+int(upper and t*k*k<w)

def panel():
    seen=set();C=Counter();vals={l:{} for l in PS}
    for path in sorted(root.glob('corridor_*.csv'))+[root/'needle_0_96_20.csv']:
        for line in csv.DictReader(open(path)):
            D,c,p,h,g=map(int,line.values())
            if p<=1<<39:continue
            assert 2*c*D+1==p and p not in seen and p%4==3
            assert accept(p,D,PS) and lcm(h,g)==D
            for b,j in ((9,h),(25,g)):
                assert pow(b,j,p)==1 and all(pow(b,j//l,p)!=1 for l in PS if j%l==0)
            seen.add(p)
            Fs=fact(D);d=r=1
            P=prod((l+1)*(m//l) for l,m,_ in Fs)
            k=D//gcd(h,g)
            for i,(q,m,_) in enumerate(Fs):
                d=r*m
                P//=(q+1)*(m//q)
                a=4**i*S;b=3**i*d*P**2
                u=gcd(k,d)
                plus=a//b+floor3((41*a)**3*u*u//((16*b)**3*d))
                z=(0,0,0,0,plus,plus+2)
                if d==D:
                    x=a*gamma16(D,h,g)//(16*b)
                    assert x<=plus+2
                    z=(x,x+1,plus,plus+2,plus,plus+2)
                    C[q,'top']+=1
                C[q,'all']+=1
                Q=vals[q];Q[r]=add(Q[r],z) if r in Q else z
                r=d
            assert d==D and P==1
    assert len(seen)==61570
    total=(0,)*6
    print('q top including smaller-top terms cells, norms x1e18 lower and upper (true Gamma, larger Gamma, all terms)')
    for i,q in enumerate(PS):
        B=zeta(vals[q],PS[:i])
        w=[0]*6
        for d,v in B.items():
            t=price(d)
            for j,x in enumerate(v):w[j]+=x*x*t
        total=add(total,w)
        print(q,C[q,'top'],C[q,'all'],len(B),*(sqrtout(x,j%2) for j,x in enumerate(w)))
    print('all',len(seen),sum(C[q,'all'] for q in PS),*(sqrtout(x,j%2) for j,x in enumerate(total)))
if __name__=='__main__':
    compare()
    panel()
