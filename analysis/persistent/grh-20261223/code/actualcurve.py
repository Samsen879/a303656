"""Here: bash code/actualcurve.sh && python3 -I -B -S code/actualcurve.py | cmp - code/receipts/actualcurve.txt"""
from pathlib import Path
from array import array
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product
from collections import defaultdict,Counter
from math import gcd,lcm,prod
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,fk,logbounds,divisors
from overlap import common,gamma16
from zerocells import direction

def numerical():
    _,t=logbounds(2)
    assert F(2*208,100)*F(4,7)<3 and 2*30<64
    assert F(77,100)**100>F(1,3**24)
    assert 48/F(23,100)**6<2**24
    assert 1+F(1<<48,1)*F(3,2)<1<<51
    assert 48*2**6<=4096 and 32*4096**2==2**29
    assert F(1,3)-F(1,8)==F(5,24)
    assert 2048+80+45+2<2300 and 64*t<45
    assert 65536-128-2300>100 and 99000-60-65536*t>50000
    assert 2**29*(F(1,10**22)+F(20,2**64))<1
    assert 3888*4*2*5**5<10**9
    tests=0
    for a in (F(101,100),F(9,8),F(17,16)):
        for b in (F(1),F(401,400),a):
            for j in range(1,13):
                G=1+sum(a**(-i)+b**(-i) for i in range(1,j+1))
                assert (j+1)**3*G<=2*(j+1)**4
                for k in range(j+1):
                    assert sum(a**i*(a*b)**(-max(0,i-k)) for i in range(j+1))<=a**k*G
                    tests+=1
    print('local weights',tests,'constants PASS')

def project(x,r):
    ans={r:x}
    for d in sorted(divisors(r),reverse=True)[1:]:
        t=d*min(fac(r//d))
        y=ans[t]
        a=[0]*(d*d)
        for i in range(t):
            b=i%d*d;k=i*t
            for j in range(t):a[b+j%d]+=y[k+j]
        ans[d]=array('Q',a)
    return ans

def paired(a,r,b,s):
    R=lcm(r,s)
    return project(array('Q',(a[(x%r)*r+y%r]*b[(x%s)*s+y%s]
                              for x in range(R) for y in range(R))),R)

def test_projections():
    rows=defaultdict(list)
    count=dcount=arms=0
    for row in Path('.work/actualcurve.counts').read_text().splitlines():
        p,h,g,r,q,z,n,*L=map(int,row.split())
        assert fk.is_inert(p) and fk.periods(p)==(h,g) and fk.top_prime(p)==q
        D=q*r
        assert 300001<D==lcm(h,g) and gamma16(D,h,g)==16
        assert z in (4,8)
        a,b=h//q,g//q
        assert len(L)==a*b and n==sum(L)
        # tau conditioned on the r by r table is count / q^2.
        v=array('Q',(L[(i%a)*b+j%b] for i in range(r) for j in range(r)))
        V=project(v,r)
        assert V[1][0]*a*b==r*r*n
        for d,x in V.items():
            assert max(x)*d<=r*q
            assert sum(t*t for t in x)*d<=r*r*q*q
            dcount+=1
        # Restrict to an arbitrary set of low cells to check the product
        # bound when the condition changes away from the tested d.
        mask=sorted(v)[len(v)//2]
        small=array('Q',(a if a<=mask else 0 for a in v))
        assert 0<sum(small)<sum(v)
        rows[q].append((p,r,D//gcd(h,g),V,small))
        count+=n
        arms+=a*b
    print('hits',count,'coset cells',arms,'projections',dcount,flush=True)
    for q,labels in sorted(rows.items()):
        assert len(labels)==4
        ab=[];trials=step=joint=partial=0
        for (p,r,k,V,v),(t,s,K,W,w) in combinations_with_replacement(labels,2):
            e=gcd(r,s);R=lcm(r,s)
            P=paired(V[r],r,W[s],s)
            B=paired(v,r,w,s)
            z=F(P[1][0],q*q*R)
            assert z==F(e*sum(a*b for a,b in zip(V[e],W[e])),r*s*q*q)
            c=len(direction(p,e)&direction(t,e))
            assert e%c==0 and 0<z<=1 and z**8*e**2<=4**8*(k*K)**3*c**2
            for d,A in P.items():
                assert max(A)*d<=q*q*R and max(B[d])*d<=q*q*R
                assert sum(A)==P[1][0] and sum(B[d])==B[1][0]<P[1][0]
                trials+=1
            ab.append((R,z,P,B))
        for (R,z,P,B),(S,u,L,K) in product(ab,repeat=2):
            for cut in sorted(set(fac(lcm(R,S)))|{q}):
                g=prod(p**a for p,a in fac(gcd(R,S)).items() if p<cut)
                # Average the two independently projected past tables.
                # Each has entries sum * g^2/(denominator^2 * q^4).
                for v,w in ((P,L),(B,K)):
                    assert g*sum(a*b for a,b in zip(v[g],w[g]))<=min(z,u)*q**4*R*S
                    joint+=1
                    partial+=int(g>1 and g<gcd(R,S))
                step+=1
        print('q',q,'pairs',len(ab),'pair projections',trials,
              'cuts',step,'four-label',joint,'proper nontrivial',partial,flush=True)

def realPairs():
    src=Path('.work/selplus_4096_3_13.rows.csv')
    assert sha256(src.read_bytes()).hexdigest()==Path('code/receipts/selplus_4096.txt').read_text().splitlines()[0].split()[-1]
    tab=defaultdict(list)
    for line in src.open():
        p,q,h,g=map(int,line.split(','))
        tab[lcm(h,g)].append((p,q,h,g))
    hist=defaultdict(Counter);n=0
    for D,arr in tab.items():
        for (p,q,h,g),(t,Q,H,G) in combinations(arr,2):
            assert p!=t and q==Q and D>300001
            r=D
            while r%q==0:r//=q
            b,m=common(p,t,D,r)
            K2=(D//gcd(h,g))*(D//gcd(H,G))
            A2=F(K2*256**2,(gamma16(D,h,g)*gamma16(D,H,G))**2)
            assert 1<=A2<=K2
            Xi2=max(A2*A2,A2**4/K2)
            assert 1<=Xi2<=A2**3
            for key in ('all','late' if min(p,t)>2**41 else 'early' if max(p,t)<=2**41 else 'cross'):
                for label,c in (('b',F(b)**8),('theta0',b**8*Xi2**4),
                                ('theta1/4',b**8*Xi2**5),('theta1',b**8*Xi2**8)):
                    hist[key][label,sum(min(c,r**8)>=D**i for i in range(8))]+=1
            n+=1
    assert n==1782
    for k in ('all','late','early','cross'):
        for label in ('b','theta0','theta1/4','theta1'):
            print(k,label,*[hist[k][label,i] for i in range(1,9)])

if __name__=='__main__':
    numerical();test_projections();realPairs();print('PASS')
