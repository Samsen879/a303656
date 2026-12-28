"""Here: python3 -I -B -S code/fourgroups.py"""
from pathlib import Path
import sys
from fractions import Fraction as F
from math import gcd,lcm,ceil
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from allowance import rational_mask
from moments import fk,divisors

def gaps():
    rows={}
    for L in range(15,128):
        s,e=rational_mask(L)
        h=(F('.5')-F('1.5')*e)/(F('2.5')+F('1.5')*s)
        u=(F('.75')+F('1.5')*e)/(4-F('1.5')*s)
        if L<29:
            assert h<=u
            continue
        z=h*(1-s)-e
        r=min(L-12,100)
        loss=3*(F('2.5')*h-F('.25'))/r+F(3*(r-1).bit_length(),2**(L+1-r))
        gain=F('.35')-F('1.7')*z
        rows[L]=gain-loss
        assert rows[L]>F('.002')
        if L in (29,30,32,40,51,64,80,112,127):
            print(L,r,ceil(h*10**12),ceil(z*10**12),ceil(loss*10**12),int(rows[L]*10**12))
    print('early minimum x1e12',min(rows,key=rows.get),int(min(rows.values())*10**12))
    L=128;s,e=rational_mask(L)
    h=F('.202');z=F('.201')
    assert (F('.20005')+e+F(2,1<<L))/(1-s)<h
    rho=F('.5')+F('.20005')+h/2
    assert (2*rho-1+F(1,1<<L))/3<z
    r=114
    loss=3*(F('2.5')*h-F('.25'))/r+F(3*(r-1).bit_length(),2**(L+1-r))
    assert F('.35')-F('1.7')*z-loss>F('.0009')
    print('late loss/gap x1e12',ceil(loss*10**12),int((F('.35')-F('1.7')*z-loss)*10**12))
    assert 2*h+F(1,11)<F('.496') and F('.496')+F(6+L+1,1<<L)<F('.5')
    assert 9*(F('.5')-2*h)>rho
    assert F('2.5')*(F('.5')-h)+F('.06')>rho
    assert (1-F('5')*(F('.2')-F(2**14*(L+1),1<<L))-F(1,1<<L))/8>F(2**13*(L+1),1<<L)
    assert 2**29>2**18*(29+1) and F(1,2**18)<F('.0009')/100

def partitions(N):
    # Independent enumeration by sorted log-grid subproducts.
    beta=202*N//1000
    assert 1000*beta==202*N
    left=N//2-beta
    cap=80105*N//100000
    # Work only with the factors bigger than the gap. Enumerate them
    # recursively, keeping all feasible pair sums. Check all other subproducts.
    types=Counter();back=0
    def visit(fs,total):
        nonlocal back
        if total>=N//2:
            b=1
            for f in fs:b|=b<<f
            if not ((b>>beta)&((1<<(left-beta+1))-1)):
                n=len(fs)
                # Match the two smallest while their sum fits. Every unpaired
                # factor gets its own block. Test all admissible small cofactors.
                blocks=[];i=0
                while i<n and i+1<n and fs[i]+fs[i+1]<beta:
                    blocks.append(fs[i]+fs[i+1]);i+=2
                blocks.extend(fs[i:])
                if len(blocks)>=5:
                    assert len(blocks)==len(fs)==5 and fs[0]+fs[1]>left
                    types['five']+=1
                else:
                    types['four or fewer']+=1
                    top=min(beta-1,cap-total,beta-1-max(blocks))
                    assert top>=0 and max(blocks)+top<beta
                back+=1
        for f in range(fs[-1] if fs else left-beta+1,min(beta-1,cap-total)+1):
            if any(beta<=f+t<=left for t in fs):continue
            visit(fs+(f,),total+f)
    visit((),0)
    assert min(types.values())>1 and len(types)==2
    print('partition grid',N,'states',back,sorted(types.items()))

def rows():
    c=Counter();samples=0
    for j in range(8,19):
        X=1<<j
        by=defaultdict(list)
        for p in fk.inert_primes(X+1,2*X):
            M=p//2;h,g=fk.periods(p)
            q=fk.top_prime(p);D=lcm(h,g);n=gcd(h,g);C=M//D;k=D//n
            if k==1:continue
            r=D
            while not r%q:r//=q
            ell=max(fk.factorize(k))
            if ell**50<X**7:continue
            delta=int(k%q!=0)
            assert q>=ell and (q==ell)==(not delta)
            assert (M//h)*(M//g)==k*C*C
            by[q,delta].append((p,r,n,ell,M//h,M//g))
            c['primes',delta]+=1
        for (q,z),w in by.items():
            freq=Counter();cells=Counter();inc=Counter()
            for p,r,n,ell,a,b in w:
                for d in divisors(r):
                    v=gcd(n,d)
                    assert n%(v*(q**z))==0
                    m=q*lcm(d,ell) if z else q*d
                    assert (p//2)%m==0 and (a%ell==0 or b%ell==0)
                    freq[d]+=1;cells[d,ell]+=1
                    if z:c['overlap',int(d%ell==0)]+=1
            for d,f in freq.items():
                assert d*q*f<=X
                assert sum(n for (u,_),n in cells.items() if u==d)==f
                c['keys',z]+=1
            assert sum(cells.values())==sum(freq.values())
            # Möbius-free descending subtraction gives the number of pairs
            # whose actual gcd is d. Compare a sample to direct enumeration.
            for d in sorted(freq,reverse=True):
                y=freq[d]**2-inc[d]
                assert y>=0
                c['ordered',z]+=y
                for t in divisors(d):
                    if t<d:inc[t]+=y
            if len(w)<100:
                exact=Counter(gcd(a[1],b[1]) for a in w for b in w)
                for d in freq:assert exact[d]==freq[d]**2-inc[d]
                samples+=len(w)**2
    assert all(c['ordered',i]>c['primes',i] and c['overlap',i]>0 for i in range(2))
    print('rows',sorted(c.items()),'direct pairs',samples)

def projections():
    total=hard=0
    for p in fk.inert_primes(7,256)+[271,547,1171,1783,1871]:
        h,g=fk.periods(p);M=p//2;n=gcd(h,g);D=lcm(h,g)
        k=D//n;q=fk.top_prime(p);r=D;C=M//D
        while not r%q:r//=q
        y3=F(((M//h)*(M//g))**2,M)
        if y3<C**3:continue
        for i,t in fk.CLASSES:
            rows=defaultdict(list)
            for a in range(h):
                for b in range(g):
                    z=(pow(3,2*a+i,p)+pow(5,2*b+t,p))%p
                    if z:rows[z].append((a,b))
            for pts in rows.values():
                for d in divisors(r):
                    s=Counter((a%gcd(h,d),b%gcd(g,d)) for a,b in pts)
                    v=gcd(n,d)
                    W=F(v*sum(a*a for a in s.values()),n*n)
                    # Compare to 16 times the larger of CZ and Z^2/sqrt(d/v).
                    a=C*C*W/16
                    assert a**3<=C**3*y3 or a**6*(d//v)**3<=y3**4
                    total+=1;hard+=v<d
    assert hard
    print('projections',total,'with d/v>1',hard)
if __name__=='__main__':
    gaps();partitions(500);rows();projections()
