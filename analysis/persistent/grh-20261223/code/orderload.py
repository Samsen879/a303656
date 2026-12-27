"""Here: python3 -I -B -S code/orderload.py | cmp - code/receipts/orderload.txt"""
from fractions import Fraction as F
from itertools import permutations,combinations
from pathlib import Path
from collections import Counter,defaultdict
from math import isqrt,gcd,lcm,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from align import I,J,fac,divisors,logbounds,fk
from rarejoins import label,angle,common

def constants():
    old=F('1.415')/(2*2047**2)+8*F(2)**-27+7*F(2)**-80+F(2)**-167
    fee=F('0.00000000654')
    assert 4*F('2.4')*F(2,5)**2/2047**5<fee**2
    assert old+fee<F(2)**-22
    assert 1+logbounds(2048)[1]+2048*logbounds(2)[1]<2048
    def lg(n):return logbounds(n)[1]/logbounds(2)[0]
    print("old + fee < 2^-22 by x1e15",int((F(2)**-22-old-fee)*10**15))
    for L in (40,64,80,96,128,224,256,512,1024,2048):
        a=lg(4+4*L**2)/(2*L**2)
        b=lg(6)/(L-2*lg(L))
        width=F(12+13*L,2**L)
        z=F('.1739')
        out=[]
        assert 0<b<1
        for c in map(F,('.26','.296329','.326')):
            bound=z+F(1,2)-2*c-a-(1-c-z)*b-width
            out.append((bound*10**6)//1)
        print('L,bounds x1e6',L,*out)
    ct=0
    for r in range(1,30000,2):
        d=divisors(r)
        assert sum(J(e) for e in d)==r/I(r)
        assert I(r)**2*sum(1/I(e) for e in d)<=prod(2*(a+2) for a in fac(r).values())
        assert all(0<J(e)<=e/I(e) for e in d)
        ct+=1
    print('local factors',ct)

def cell(j,items,stop=None):
    # Pairs (r/e,x), in deletion order, possibly leaving an arbitrary suffix.
    if stop is None:stop=len(items)
    t=Counter();n=Counter()
    for k,x in items:
        assert 0<k<2**j and x>0
        t[k]+=x;n[k]+=1
    h=h0=sum(F(1,k) for k in t);assert h0<=j
    S=sum(t.values());y=z=p=q=F(0);last={};cc=Counter()
    for k,x in items[:stop]:
        term=min(h0,j*h)*k*t[k]
        if S<=term:
            y+=x;p+=x*S;cc['all']+=1
        else:
            z+=x;q+=x*term;cc['order']+=1
            cc['shrunk']+=int(j*h<h0)
            last[k]=min(h0,j*h)
        S-=x;t[k]-=x;n[k]-=1
        if n[k]==0:
            assert not t[k]
            h-=F(1,k)
    assert sum(F(1,k)/v for k,v in last.items())<=2
    assert y*y<=2*p and z*z<=4*q
    assert (y+z)**2<=6*(p+q)
    return (y+z)**2,p+q,cc

def permute():
    rec=Counter();peak=F(0)
    test=[(1,501),(1,111),(3,103),(3,40),(65537,2),(99999,F(1,99999)),(76543,3)]
    for ii,t in enumerate(permutations(test)):
        for k in (ii%6+1,7):
            s,u,c=cell(18,t,k)
            peak=max(peak,s/u)
            rec.update(c);rec['tests']+=1
    assert min(rec[k] for k in ['all','order','shrunk'])>0
    print('permutations',rec,'max ratio x1e6 down',int(peak*10**6))

def vec(row,e):
    return tuple(angle(row,l**a,l) for l,a in fac(e).items())

def amplitudes(row):
    # parity 00, nonzero target 2. Use the exact Haar second moment
    # after fixing the low classes mod e, then round its square root upwards.
    p,h,g=row.p,row.h,row.g;n=gcd(h,g)
    log={pow(9,i,p):i for i in range(h)}
    hits=[(log[x],y) for y in range(g) if (x:=(2-pow(25,y,p))%p) in log]
    assert hits
    data={}
    for e in divisors(row.r):
        u=gcd(h,e);v=gcd(g,e)
        t=Counter((i%u,k%v) for i,k in hits)
        assert u*v==e*gcd(n,e)
        num=gcd(n,e)*sum(a*a for a in t.values())
        scale=10**6
        z=isqrt(num*scale**2-1)+1
        assert (z-1)**2<num*scale**2<=z**2
        assert F(num,n*n)<=F(row.d,row.H)**2
        data[e]=F(z,n*scale)
    return data

def native():
    zero=defaultdict(list);nz=defaultdict(list);full={};counts=Counter()
    for p in fk.inert_primes(7,2**14):
        D=lcm(*fk.periods(p));c=(p//2)//D
        if fk.top_prime(p)>97:continue
        s=label(p,D,c)
        if s.r>255:continue
        key=(p.bit_length()-1,D//s.r)
        counts['labels']+=1
        if s.mask&4:
            sign=(key,D,vec(s,D))
            counts['active']+=1
            for x,y in [(a,b) for a in range(8) for b in range(8)]+[((D-1)//2,0)]:
                hit=(pow(3,2*x+1,p)+pow(5,2*y,p))%p==0
                pred=all(((d*(2*x+1)-2*y) if flip else (2*x+1-d*2*y))%(l**v)==0
                         for (l,v),(flip,d) in zip(fac(D).items(),sign[2]))
                assert hit==pred
                counts['point checks']+=1
                counts['hits']+=hit
            if sign in full:
                t=full[sign]
                assert common(s,t,D)==D
                for x in range(8):
                    for y in range(8):
                        def hit(u):return (pow(3,2*x+1,u.p)+pow(5,2*y,u.p))%u.p==0
                        assert hit(s)==hit(t)
                counts['equiv']+=1
            else:full[sign]=s;zero[key].append((s,None))
        nz[key].append((s,amplitudes(s)))
    for i,tbl in enumerate((zero,nz)):
        for (j,Q),A in tbl.items():
            C=defaultdict(list)
            for t,B in A:
                for e in divisors(t.r):
                    theta=vec(t,e) if not i else ()
                    x=t.a*(B[e] if i else 1)
                    C[e,theta].append((t.r//e,x))
            def K(e):return e/I(e) if i else J(e)
            y0=0
            for (e,_),v in C.items():
                counts['cells']+=1
                counts['cross D']+=int(len({k for k,x in v})>1)
                counts['multi']+=int(len(v)>1)
                for w in (v,v[::-1],sorted(v,key=lambda h:h[1])):
                    val,fee,z=cell(j,w)
                    counts.update(z)
                y0+=val*K(e)
            check=F(0)
            for t,B in A:
                for v,G in A:
                    counts['pairs']+=1
                    d=gcd(t.r,v.r)
                    if i:
                        c=sum(K(e)*B[e]*G[e] for e in divisors(d))
                        assert c>=d/I(d)*B[d]*G[d]
                    else:
                        m=common(t,v,d)
                        assert all((vec(t,e)==vec(v,e))==(m%e==0) for e in divisors(d))
                        c=m/I(m)
                    check+=c*t.a*v.a
            assert check==y0
    print('real',counts)

def duplicates():
    fn=Path(__file__).resolve().parent/'receipts'/'aligndups.csv'
    du=Counter()
    for s in fn.read_text().splitlines():
        D,*cs=map(int,s.split(','))
        rows=[label(2*c*D+1,D,c) for c in cs]
        for a,b in combinations(rows,2):
            if a.p.bit_length()!=b.p.bit_length():continue
            du['pairs']+=1
            r=a.r;m=common(a,b,r)
            assert m>=1 and r%m==0
            if r>20000:continue
            du['small r']+=1
            j=a.p.bit_length()-1
            for e in divisors(r):
                eq=vec(a,e)==vec(b,e)
                assert eq==(m%e==0)
                du['layers']+=1
                if eq:
                    du['matched']+=1
                    cell(j,[(r//e,a.a),(r//e,b.a)])
    print('duplicate orders',du)
if __name__=='__main__':
    constants();permute();native();duplicates()
