"""Here: python3 -I -B -S code/twoindices.py code/receipts/twoindices0_256.csv .work/rare0_256.pack"""
from pathlib import Path
from collections import Counter,defaultdict
from math import gcd,lcm,factorial,comb
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors,fac
from energy import inflation
def coeff(n):
    return F(n,1)/inflation(n)-sum(J[d] for d in divisors(n) if d<n)
J={}
def constants():
    L=F(693,1000);U=F(694,1000);V=1419
    assert L*2048>V
    assert F(726,1000)*F(136,100)*(F(1,V)+F(1,5))<F(28,100)
    assert F(9,2)*(F(4,5)+F(5,V))<F(362,100)
    assert F(836,100)+F(48,V)<10
    assert F(9,2)*(3+F(5,V))<14
    assert F(726,1000)+14*U/32<F(104,100)
    assert F(104,100)*(F(136,100)*(F(1,V)+F(1,2)))**3*U**2<F(1,5)
    assert 2**204>2*32*2048 and 2*32*2048>F(9,2)*(5+U*2048*F(2,5))
    assert 2*2047**4>2**44
    z=48*2**108*(F(136,100)*(F(19,2048)+U/10))**19/(L*factorial(19))
    assert z<F(68,1000)
    print("550 upper in units j^-6",float(z))
    for m in range(1,20001,2):
        J[m]=coeff(m)
        assert 0<J[m]<=m
        ti=sum(J[d]/d for d in divisors(m))
        f=1
        for a in fac(m).values():f*=comb(a+5,5)
        assert inflation(m)**2*ti<=f
    print('positive J and tau6 bound',len(J))
def actual():
    groups=defaultdict(list)
    total=nt=nt0=pairs=nonself=0
    for p in fk.inert_primes(7,500):
        j=p.bit_length()-1;X=1<<j
        h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g)
        q=fk.top_prime(p);Q=q**fac(D)[q];r=D//Q
        groups[j,q,Q].append((r,p,n))
        for c,d in fk.CLASSES:
            A=[pow(3,c+2*i,p) for i in range(h)]
            B=[pow(5,d+2*i,p) for i in range(g)]
            hits=defaultdict(list)
            for i,x in enumerate(A):
                for k,y in enumerate(B):hits[(x+y)%p].append((i,k))
            R=max(len(v) for z,v in hits.items() if z)
            for e in divisors(r):
                u,v=gcd(h,e),gcd(g,e)
                assert u*v==e*gcd(n,e)
                for z,w in hits.items():
                    cells=Counter((i%u,k%v) for i,k in w)
                    # Sum of squares in a uniform cell, divided by
                    # (hg)^2, then multiply by D^2/e.
                    lhs=sum(t*t for t in cells.values())*u*v
                    if z:
                        assert max(cells.values())<=R and lhs<=e*gcd(n,r)*R*R
                        nt+=1
                    else:
                        assert lhs==e*n*n
                        nt0+=1
            total+=1
    for (j,q,Q),rows in groups.items():
        for r,p,n in rows:
            z=F(0)
            for r1,p1,n1 in rows:
                e=gcd(r,r1);z+=e/inflation(e)
                assert inflation(lcm(r,r1))*inflation(e)==inflation(r)*inflation(r1)
                pairs+=1;nonself+=int(p!=p1)
            assert z<=sum(J[d]/d for d in divisors(r))*F(1<<j,Q)
    print('actual parity panels, nonzero cells, zero cells, pairs, nonself',total,nt,nt0,pairs,nonself)
def files(path):
    counts=Counter()
    root=Path(path).parent
    for s in (root/'rare0_256.csv').read_text().splitlines():
        if s.startswith('group,'):
            tag,j,i,n,t=s.split(',');counts[int(j)]+=int(n)
    shapes=Counter();wid=Counter()
    for s in Path(path).read_text().splitlines():
        tag,*fields=s.split(',');j,*lst=map(int,fields);X=1<<j
        if tag=='shape':
            p,l,t,u,v,c,n=lst;h,g=fk.periods(p)
            assert X<p<=2*X and fk.is_prime(p) and p%4==3
            assert p//2==l*t*c*n*(u//c)*(v//c)==h*l*u==g*t*v
            assert gcd(u,v)==c and gcd(h,g)==n and fk.top_prime(p)==max(l,t)
            assert all(k**5>X**2 and fk.is_prime(k) for k in (l,t)) and l!=t and max(u,v)**10<X
            shapes[j]+=1
        else:
            assert tag=='window' and j==23+len(wid)
            total,low,high,both,big,middle,rest=lst
            assert low**10<=X<(low+1)**10 and high**5<=X**2<(high+1)**5
            assert total==counts[j] and 0<=both==big+middle+rest<=total
            assert shapes[j]==rest and (big+middle)**10<=10**10*X**9
            wid[j]=(total,both,big,middle,rest)
    assert len(wid)==16 and sum(counts.values())==10575634156
    print('total, both, large C, medium, shape',*[sum(t) for t in zip(*wid.values())])
    for i in range(23,39,5):print(i,wid[i])
if __name__=='__main__':
    constants();actual()
    if len(sys.argv)>1:files(sys.argv[1])
    if len(sys.argv)>2:
        from rarecheck import packed
        stats=Counter()
        for p,a,b,q in packed(sys.argv[2]):
            j=p.bit_length()-1
            if gcd(a,b)**5<=1<<(2*j):continue
            h,g=fk.periods(p)
            assert p//2==a*h==b*g and fk.top_prime(p)==q
            print('high C',j,p,a,b,gcd(a,b),q)
            stats[j]+=1
        assert stats==Counter({int(s.split(',')[1]):int(s.split(',')[6]) for s in Path(sys.argv[1]).read_text().splitlines() if s.startswith('window,')})
        print('high C pass',sum(stats.values()))
