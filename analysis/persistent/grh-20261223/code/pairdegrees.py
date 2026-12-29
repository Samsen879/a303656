"""Here: python3 -I -B -S code/pairdegrees.py | cmp - code/receipts/pairdegrees.txt"""
from pathlib import Path
from collections import Counter,defaultdict
from math import gcd,lcm,isqrt
from itertools import product,combinations
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftpower import ds,fk

def constants():
    assert 3*25**2*100>=3*41**2
    assert F(4,3)*F(41,10)+max(9,F(8,3)*F(41,10))<25
    assert 9**2>16*F(41,10) and (F(4,3)*25)**3*4**2<2**24
    for e,x in enumerate((4*25700*4,2*4*1000,4*8*44**4,4*25700,4*2*44**2)):
        assert (1<<9)*x<1<<(28,22,36,26,23)[e]
    assert F('.000001096261885')+F(2,1<<34)+F(1,1<<40)<F('.0000011')
    B=2**2048
    assert 160+16*2050+5*2**1900*2050+F(B+6,1900)<F(B,1000)
    z=F('.001')
    # All slack exceeds 10^(-5) B bits, far more than constant rounding.
    v=F(1,5)
    assert min(F(1,3)-z-v-F('.132'),(F(1,3)-z)/2-F('.16616'),
        F('.034')-(z+2*v-F(1,3))/2,F(4,3)-v/3-2*(z+2*v)-F('.464'),
        F(7,6)-z-v*F(7,3)-F('.698'),F('.801')-(F(2,3)+(z+v*F(4,3))/2),
        F(2,3)-2*z-3*v-F('.064'),F(4,3)-2*z-v*F(14,3)-F('.397'),
        2*F('.064')+F('.397')-2*F('.201')-F('.12'))>F(1,10**6)
    print('constants PASS')

def rat(x,y):
    d=gcd(x,y)
    return x//d,y//d

def triple(z):
    v=defaultdict(set);counts=Counter();cols=defaultdict(set)
    for q,x,y in z:
        v[x,y].add(q);counts[q]+=1;cols[q].add(rat(x,y))
    exact=0
    for U in combinations(v,3):
        if len({rat(*xy) for xy in U})==3:
            exact+=6*len(set.intersection(*(v[xy] for xy in U)))
    assert exact>=sum(counts[q]*(len(c)-1)*(len(c)-2) for q,c in cols.items())
    return exact

def peel(G,R,K,a):
    z=set(G)
    left=right=0
    dl=defaultdict(list);dr=defaultdict(list)
    while z:
        L=defaultdict(set)
        H=Counter((x,y) for q,x,y in z)
        for q,x,y in z:L[q].add(rat(x,y))
        for q,x,y in sorted(z):
            if len(L[q])<=1:
                E={t for t in z if t[0]==q}
                assert not dl[q];dl[q].extend(E);left+=len(E);z-=E;break
            if H[x,y]<=1:
                E={t for t in z if t[1:]==(x,y)}
                assert not dr[x,y];dr[x,y].extend(E);right+=len(E);z-=E;break
        else:break
    for q,E in dl.items():
        assert len({rat(x,y) for _,x,y in E})==1
        assert K*len(set.union(*(G[t] for t in E)))<=2*R
    ns=defaultdict(set)
    for (x,y),E in dr.items():
        assert len(E)<=1
        for q,i,j in E:ns[rat(i,j)].add(q**a*gcd(i,j))
    assert all(K*len(N)<=2*R for N in ns.values())
    if z:assert min(H.values())>1 and min(map(len,L.values()))>1
    return z,left,right

def graphs():
    sets=defaultdict(lambda:defaultdict(set));cases=[]
    for p in fk.primes_upto(180000):
        if p<7 or p%4!=3:continue
        h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g);k=D//n
        q=max(fk.factorize(D));a=0;r=D
        while r%q==0:r//=q;a+=1
        Q=D//r
        if n%Q or Q<r:continue
        assert r%k==0 and gcd(q,r)==1
        t=(D.bit_length()-1,a,r.bit_length()-1,k.bit_length()-1)
        sets[t][q,h//Q,g//Q].add(r)
        if (p//2//D)**3>D and h*g<=2000000:cases.append((p,h,g,n,k,r))
    total=left=right=isolated=nonempty=rows=discount=triples=0
    for (_,a,b,c),G in sets.items():
        R,K=2**b,2**c
        # Test the graph rule only. Retain edges when both degrees exceed 1.
        z,l,u=peel(G,R,K,a)
        left+=l;right+=u;total+=len(G)
        isolated+=len(z);nonempty+=bool(z)
        allq=defaultdict(set)
        for (q,x,y),rs in G.items():
            assert rs=={lcm(x,y)} and len(rs)*K<=2*R
            allq[q].update(rs)
        for q,rs in allq.items():
            N=len(rs)
            for r in rs:
                u=Counter(gcd(r,t) for t in rs)
                assert sum(j*v for j,v in u.items())<=2*R*len(ds(r))
                assert all(j*v*v<=2*R*N for j,v in u.items())
                rows+=1;discount+=N<K
        triples+=triple(z)
    synthetic=triple([(q,x,y) for q in (41,43,47) for x,y in ((5,9),(15,27),(3,7),(9,11),(21,49))])
    assert synthetic==3*6*2*2
    print('ordered triples with common q, synthetic',triples,synthetic)
    assert total==left+right+isolated
    print('graphs, edges, removed on left or right, remaining, nonempty, rows, N<K',
          len(sets),total,left,right,isolated,nonempty,rows,discount,flush=True)
    return cases

def local(cases):
    points=checks=gain=0
    for p,h,g,n,k,r in cases:
        D=n*k
        assert p%(2*D)==1 and D//r==fk.top_prime(p)**fk.factorize(D)[fk.top_prime(p)]
        A=[pow(9,x,p) for x in range(h)];E=[pow(25,y,p) for y in range(g)]
        for c1,c2 in product(range(2),repeat=2):
            a=[x*3**c1%p for x in A];e=[x*5**c2%p for x in E]
            points+=h*g
            vals=[0]*p
            for x in a:
                for y in e:vals[(x+y)%p]+=1
            for d in ds(r):
                h0=gcd(h,d);g0=gcd(g,d);v=gcd(d,n)
                assert h0*g0==d*v and k%(d//v)==0
                second=[0]*p
                for i,j in product(range(h0),range(g0)):
                    b=Counter((x+y)%p for x in a[i::h0] for y in e[j::g0])
                    for index,z in b.items():second[index]+=z*z
                # Sixth powers in (2078), with the representation count of
                # the individual target. All comparisons use integers.
                for z,N in enumerate(vals):
                    if N==0 or z==0:continue
                    m3=k*k
                    # theta^3=min(1,N^3 D/(n^3 k^2)).
                    assert (v*second[z])**6*D**4*d**3*n**3*m3 <= (
                        25**6*m3**4*v**3*n**12*min(n**3*m3,N**3*D))
                    checks+=1;gain+=v<d
    print('actual positions, Haar pairs, local target tests, v<d',len(cases),points,checks,gain)

if __name__=='__main__':
    constants();local(graphs());print('PASS')
