"""Here: python3 -I -B -S code/radial.py check | cmp - code/receipts/radial_check.txt
After bash code/radialsieve.sh 1, 2 and 3: python3 -I -B -S code/radial.py price | cmp - code/receipts/radial.txt"""
from fractions import Fraction as F
from math import prod,gcd,lcm,ceil,comb
from functools import cache
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
import io,contextlib,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fac,invI,ds,psi,fk,tables,sqrt_hi
from center_tables import tail
def active(s,m):
    u=m%3==0;v=m%5 in (1,3)
    return (False,v,u,u!=v)[s]
@cache
def bg(l,k):
    t=invI(l)
    if k>1:return F(l-1,l+1)*t,l**(k-1)*(l-1)*t
    if l<=31:return 2*l*t/(l+1)-1,(l-1)*t
    return F(0),F((l-2)*(l+1),2*l)
@cache
def both(d):return tuple(prod((bg(l,k)[a] for l,k in fac(d).items()),start=F(1)) for a in (0,1))
def rho(d):return both(d)[0]/(d*invI(d))**2
def vec(a,b,m,l):
    if a%l:return (1,b*pow(a,-1,m)%m)
    return (a*pow(b,-1,m)%m,1)
def logs(p,D):
    gen=next(x for x in range(2,p) if pow(x,D,p)==1 and all(pow(x,D//l,p)!=1 for l in fac(D)))
    u={};z=1
    for i in range(D):
        if z in (9%p,25%p):u[z]=i
        z=z*gen%p
    a,b=u[9%p],u[25%p]
    assert gcd(gcd(a,b),D)==1
    return a,b
def check():
    loc=0
    for l in fk.primes_upto(307)[1:]:
        for h in range(1,10):
            for c in range(h+1):
                k=F(1)
                for j in range(1,h+1):
                    a,b=bg(l,j)
                    assert a>=0 and b>0
                    k+=a+b*(int(j<=c)-F(1,psi(l**j)))
                assert k==(l**c*invI(l)+(F(1,l) if l>31 and c==0 else 0))
                loc+=1
    print("local exponents and contacts",loc)
    g=defaultdict(list);labels=0;multi=0
    for p in fk.inert_primes(7,6800):
        M=(p-1)//2;h,k=fk.periods(p);D=lcm(h,k);q=fk.top_prime(p)
        r=D
        while r%q==0:r//=q
        a,b=logs(p,D)
        assert D//gcd(D,a)==h and D//gcd(D,b)==k
        for s in range(4):
            assert active(s,M)==(pow(3**(s//2)*5**(s%2),D,p)==p-1)
        g[q].append((r,a,b,F(1,M)/invI(r)))
        labels+=1;multi+=M!=D
    print("genuine labels, C>1, parity tests",labels,multi,4*labels)
    count=Counter()
    for q,panel in g.items():
        z=defaultdict(Counter)
        for r,a,b,w in panel:
            for n in ds(r):
                for d in ds(n):
                    f=n//d
                    if gcd(d,f)>1:continue
                    v=tuple(vec(a,b,l**j,l) for l,j in fac(f).items())
                    z[d,f][v]+=w
        area=F();delta=F()
        for (d,f),row in z.items():
            if not both(d)[0]:continue
            if f==1:
                area+=both(d)[0]*sum(row.values())**2
                continue
            powers=[l**k for l,k in fac(f).items()]
            amt=F()
            for mask in product((0,1),repeat=len(powers)):
                marg=Counter()
                for key,w in row.items():
                    marg[tuple(a for a,b in zip(key,mask) if b)]+=w
                amt+=sum(w*w for w in marg.values())*prod(F(-1,psi(u)) for u,b in zip(powers,mask) if not b)
            assert amt>=0
            if f<=55:
                dense=[]
                for l,j in fac(f).items():
                    m=l**j
                    dense.append([(1,i) for i in range(m)]+[(i,1) for i in range(0,m,l)])
                assert len(list(product(*dense)))==psi(f)
                test=sum(sum(w*prod(int(v==x)-F(1,psi(m)) for v,x,m in zip(t,k,powers))
                           for k,w in row.items())**2 for t in product(*dense))
                assert test==amt
                count['dense']+=1
            delta+=both(d)[0]*both(f)[1]*amt
            count['cells']+=1;count['mixed cells']+=len(fac(f))>1
        total=F()
        for (r,a,b,w),(t,c,d,v) in product(panel,repeat=2):
            m=gcd(r,t);e=gcd(a*d-b*c,m)
            k=e*invI(m)*prod(1+F(2,l) for l in fac(m) if l>31 and e%l)
            assert e*invI(m)<=k<=e*invI(e)
            if 1<m<=150:
                assert sum((a*x+b*y)%m==0 and (c*x+d*y)%m==0
                           for x in range(m) for y in range(m))==e
                count['lines']+=1
            total+=k*w*v
            count['ordered']+=1;count['strict']+=k<e*invI(e)
        assert total==area+delta
    print("Kronecker versus direct lines",sorted(count.items()),"PASS")
def read(s,small):
    path=Path('.work' if small else 'code/receipts')/('radialsieve_'+str(s)+('.small' if small else '.csv'))
    with path.open() as f:
        h=list(map(int,next(f).split()[1:]))
        assert h[0]==s and h[7]==2**52
        if small:assert h[1:7]==[137,3,9,15015,32,8] and h[9:]==[13,17,23,31]
        else:assert h[1:7]==[30000000,20,40,15015,1857858,1857834] and h[9:]==[2500,50000,1300000,7000000]
        assert next(f).strip()=='d,i,numerator,terminal'
        T=[tuple(map(int,x.split(','))) for x in f]
    assert len(T)==28
    for d,(e,i,v,t) in zip(range(1,56,2),T):
        assert d==e and i==h[2]*h[3]-(d**h[2]).bit_length()+1 and min(v,t)>=0
    return T,h[8]
def smalltest():
    # Positive lower sums. Genuinely generate all the small smooth M/d,
    # irrespective of the discretization at the upper end.
    Ps=fk.primes_upto(137)[1:]
    low=[[[0]*8 for d in range(28)] for s in range(4)]
    nums=cells=0
    for v in range(1,65536,2):
        q=max(fac(v),default=1)
        if q<=97 or q>137:continue
        r=v
        while r%q==0:r//=q
        i=Ps.index(q)-24
        assert 0<=i<8
        num=int(2**52/(invI(r)*F(v)))
        nums+=1
        for j,d in enumerate(range(1,56,2)):
            if v*d<512 or gcd(2*v*d+1,15015)!=1:continue
            for s in range(1,4):
                if active(s,v*d):
                    low[s][j][i]+=num;cells+=1
    for s in range(1,4):
        T,_=read(s,True)
        for j,(_,_,v,_) in enumerate(T):
            assert 0<sum(x*x for x in low[s][j])<=v or (not any(low[s][j]) and v>=0)
    print("smooth M/d, contributions, small columns",nums,cells,84,"PASS")
def price():
    smalltest()
    with contextlib.redirect_stdout(io.StringIO()):
        G=[t[0] for t in tables()]
    S=1<<90
    # Rankin tail, subtract only downward-rounded entries.
    B=prod(1+rho(l)*l+F(1,invI(l)*l*(l+1)) for l in fk.primes_upto(31)[1:])/(1-F(2,37))
    W=Counter()
    for d in range(1,65536,2):
        a=rho(d)
        assert a<=F(len(ds(d)),d*d)
        B-=F(int(d*a*S),S)
        if d>55:W[d.bit_length()]+=ceil(a*S)
    assert 0<B<F('.106')
    med=sum(F(w,S)*G[40-b] for b,w in W.items())
    rem=B*max(G[max(0,40-b)]/2**(b-1) for b in range(17,42))
    print("Rankin residual x1e9, d>55 to 65535 and remainder x1e18",
        ceil(B*10**9),ceil(med*10**18),ceil(rem*10**18))
    for s in range(1,4):
        T,ops=read(s,False)
        x=y=F()
        for d,i,v,t in T:
            x+=rho(d)*F(v,2**104)
            y+=rho(d)*tail(F(t,2**52)**2,30000000,4,F(2),0)
        a=x+y+med+rem
        print("s ops, sieve terminal full x1e18, norm x1e15 incl Delta per mille 0,10,20,40,60,80",s,ops,
              *(ceil(t*10**18) for t in (x,y,a)),
              *(ceil(sqrt_hi(a+F(i,1000)**2)*10**15) for i in (0,10,20,40,60,80)))
    print("outward bounds PASS")
if __name__=='__main__':
    {'check':check,'small':smalltest,'price':price}[sys.argv[1]]()
