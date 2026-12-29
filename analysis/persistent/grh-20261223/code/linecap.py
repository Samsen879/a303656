"""Here: python3 -I -B -S code/linecap.py 4096 | cmp - code/receipts/linecap4096.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations,product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from overlap import common,gamma16
from moments import fk,divisors

def ring():
    a=defaultdict(list)
    for line in Path('code/receipts/actualcurve.counts').read_text().splitlines():
        p,h,g,r,q,t,n,*v=map(int,line.split())
        assert fk.periods(p)==(h,g) and fk.top_prime(p)==q
        a[q].append((p,h,g,r,v))
    def project(d,r,h,g,v):
        z=Counter()
        for i in range(r):
            for j in range(r):
                z[i%d,j%d]+=v[(i%h)*g+j%g]
        return z
    tests=unequal=0
    for q,rows in a.items():
        for (p,h,g,r,v),(t,l,m,s,w) in combinations(rows,2):
            D=q*r;D1=q*s
            K2=(D//gcd(h,g))*(D1//gcd(l,m))
            for d in divisors(gcd(r,s)):
                U=gcd(h,l,d);V=gcd(g,m,d)
                H=h*l//U;G=g*m//V
                P2=F(U*V,d*d)
                x=project(d,r,h//q,g//q,v)
                y=project(d,s,l//q,m//q,w)
                W=F(sum(x[k]*y[k] for k in x)*d*d,q*q*r*s)
                N=W*H*G/(D*D1)
                assert N.denominator==1
                assert (W/d)**2/K2==P2*N*N/(H*G)
                tau=min(H//h,G//g)+min(H//l,G//m)-1
                assert d*d*P2*tau**2<=4*H*G
                b=F(1,g)+F(1,m)+F(G,p*t)
                assert b<=F(9,4*V)
                assert d*P2**28*b<=F(9,4)
                rem=max(0,N-tau)
                assert d*(P2*rem**2/(H*G))**28<=2**40
                tests+=1;unequal+=int(U!=d or V!=d)
    print('ring tests, not full depth',tests,unequal)

def moments():
    # (2489) added cutoff. X=ell^s, Y=ell^(theta s) represented by rationals.
    trials=0
    for x,y in product((F(11,10),F(13,12),F(21,20)),(F(51,50),F(101,100))):
        for j in range(1,9):
            for h in range(j+1):
                lhs=sum(x**i*min(F(1),(x*y)**(h-i)) for i in range(j+1))
                assert lhs<=(x*y)**h*sum(y**(-i) for i in range(j+1))
                trials+=1
    assert (2**56)**2<=2**112 and 2**40<2**56
    print('cutoff tests',trials)

def dataset(n):
    f=Path(f'.work/selplus_{n}_3_13.rows.csv')
    sig=Path(f'code/receipts/selplus_{n}.txt').read_text().splitlines()[0].split()[-1]
    assert sha256(f.read_bytes()).hexdigest()==sig
    a=defaultdict(list);stats=Counter()
    for line in f.open():
        p,q,h,g=map(int,line.split(','))
        assert 10**7<p<n*2**31 and q<=31
        D=lcm(h,g)
        if D<=300001:stats['small']+=1;continue
        stats['full']+=h==g; stats['total']+=1
        a[D].append((p,h,g,q))
    print('n',n,'total full small',stats['total'],stats['full'],stats['small'])
    z=defaultdict(Counter)
    for D,L in a.items():
        for (p,h,g,q),(t,u,v,Q) in combinations(L,2):
            assert p!=t and Q==q
            r=D
            while r%q==0:r//=q
            b,_=common(p,t,D,r)
            K2=(D//gcd(h,g))*(D//gcd(u,v))
            A2=F(K2*256**2,(gamma16(D,h,g)*gamma16(D,u,v))**2)
            Xi2=max(A2**2,A2**4/K2)
            E8=min(F(r**8),b**8*Xi2**5)
            # J = A^56. J^(8*(1+1/4)) = (A^2)^280.
            final=min(E8,A2**280)
            for key in ['all','full' if K2==1 else 'other',
                        'new' if max(p,t)>2**43 else 'old']:
                x=z[key]
                x['pairs']+=1;x['overlap']+=b>1;x['reach_before']+=E8>=D**4
                x['drop']+=final<E8;x['one']+=final==1;x['reach']+=final>=D**4
                if K2==1:assert final==1
    print('pairs b>1 oldhalf drop one newhalf')
    for key in sorted(z):
        print(key,*[z[key][s] for s in ('pairs','overlap','reach_before','drop','one','reach')])

if __name__=='__main__':
    ring();moments();dataset(int(sys.argv[1]));print('PASS')
