"""Here: python3 -I -B -S code/corridor.py test
Full: python3 -I -B -S code/corridor.py full
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from math import gcd,lcm,prod,ceil,factorial
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from needle import D0,gamma16,read as needle_read
from moments import fk

root=Path('code/receipts')
def orders(a,b,q,r):
    ps=tuple(fk.primes_upto(r)[1:])
    # Fix the largest prime; the remaining exponents are enumerated in decreasing order.
    def rec(x,i):
        if i<0:
            if x>=1<<a:yield x
            return
        while x<1<<b:
            yield from rec(x,i-1)
            x*=ps[i]
    for i,t in enumerate(ps):
        if t>=q:
            for d in rec(t,i):yield t,d
def span(d,b,J):
    lo=(2**37-1)//d+1
    lo+=1-lo%2
    hi=max((2**(J-1)-1)//d,2**b-1)
    if d<2**96 and d%D0==0 and hi<2**20 and pow(105,96,d)==0:return None
    return range(lo,hi+1,2)
def accept(p,d,ps):
    if pow(9,d,p)!=1 or pow(25,d,p)!=1:return False
    for t in ps:
        if d%t==0 and gcd(p,pow(9,d//t,p)-1,pow(25,d//t,p)-1)!=1:return False
    m=2*d+1
    while m*m<=p:
        if p%m==0:return False
        m+=2*d
    return True
def check(path,direct=False):
    a,u,q,r,b,J=map(int,Path(path).stem.split('_')[1:])
    assert 20<=a<u<=160 and 3<=q<=r<=97 and 0<=b<=20 and 38<=J<=min(a+30,54)
    ps=tuple(fk.primes_upto(r)[1:])
    data={};prev=(0,0)
    for line in csv.DictReader(open(path)):
        d,c,p,h,g=map(int,line.values())
        assert prev<(d,c)
        prev=d,c
        assert c in span(d,b,J) and p==2*c*d+1 and p>2**38 and (c<2**b or p<=2**J)
        assert p not in data and accept(p,d,ps)
        assert 2**a<d<2**u and lcm(h,g)==d
        z=d
        for t in ps:
            while z%t==0:z//=t
        assert z==1 and any(d%t==0 and t>=q for t in ps)
        for v,e in ((9,h),(25,g)):
            assert pow(v,e,p)==1 and all(pow(v,e//t,p)!=1 for t in ps if e%t==0)
        if p<=2**47:assert fk.is_inert(p) and fk.periods(p)==(h,g)
        data[p]=(d,c,h,g)
    n=s=v=m=t=0
    for top,d in orders(a,u,q,r):
        n+=1
        z=span(d,b,J)
        if z is None:
            assert top==7 and d%D0==0
            s+=1;continue
        v+=len(z);m=max(m,len(z))
        if direct:
            for c in z:
                p=2*c*d+1
                if accept(p,d,ps):
                    assert data[p][:2]==(d,c);t+=1
    if direct:
        assert t==len(data)
        print('direct exhaustive PASS')
    print(Path(path).stem,'orders',n,'reused',s,'positions',v,'peak',m,'hits',len(data))
    return data
def price(data):
    out=Counter();pairs=Counter()
    for p,(d,c,h,g) in data.items():
        ps=[t for t in (3,5,7,11,13) if d%t==0]
        assert ps
        q=ps[-1]
        G=gamma16(d,h,g)
        out[q]+=F(G,16*d)*F(4,3)**len(ps)
        pairs[q]+=1
    print('by q',sorted(pairs.items()),'over one',sum(gamma16(x,z,w)>16 for x,y,z,w in data.values()),
          'max C',max((y for x,y,z,w in data.values()),default=0))
    print('linear 5 d w up x1e18',[(q,ceil(x*5*10**18)) for q,x in sorted(out.items())])
    return sum(out.values(),F())*5
def tails():
    # At each bit length there is at most one top exponent after fixing the lower exponents.
    out=[]
    for m,b in ((2,20),(4,12)):
        for p,v in zip((3,5,7,11),(15,23,28,34)):assert p**10>2**v
        x=96
        count=prod(1+F(10*(x+1),v) for v in (15,23,28,34)[:m])
        u=F(21,8)*F(4,3)**(m+1)*5*2**(b-1)*count/2**64
        # successive ratio < 2/3 including the polynomial
        assert (F(98,97)**m/F(2,3))**3<4
        r=3*u
        print('tail',m,ceil(r*10**18))
        out.append(r)
    return out

def expanded():
    # Bound all C < 2^(b + floor((beta-96)/2)), larger for unit mass.
    out=F()
    for m,b,w in ((2,23,57),(4,16,50)):
        for p,v in zip((3,5,7,11),(15,23,28,34)):assert p**10>2**v
        a=[F(v,10) for v in (15,23,28,34)[:m]]
        count=(97+sum(a))**m/(factorial(m)*prod(a))
        st=5*F(4,3)**(m+1)*count
        assert (F(98,97)**m/F(93,100))**6<2 and (F(98,97)**m/F(88,100))**4<2
        z=st*F(21,8)*2**(b-1)/2**64/F(7,100)
        u=st*2**(w-1)/2**96/F(12,100)
        out+=z+u
        print('expanded tail m',m,b,w,'up x1e18',ceil(z*10**18),ceil(u*10**18))
    return out

def full():
    data={}
    for lo,hi,b,J in ((3,7,20,52),(11,13,12,48)):
        for i,j,t in ((24,56,J),(56,80,38),(80,96,38)):
            x=check(root/f'corridor_{i}_{j}_{lo}_{hi}_{b}_{t}.csv')
            assert data.keys().isdisjoint(x)
            data.update(x)
    part=needle_read(root/'needle_0_96_20.csv')
    # For each D in the reused set the p cutoff gives C < 2^20.
    assert (1<<51)//D0<1<<20
    value={p:v for p,v in part.items() if p>2**38}
    assert data.keys().isdisjoint(value)
    print('reused hits',len(value))
    data.update(value)
    z=price(data)
    t=expanded()
    print('hits',len(data),'linear price up x1e18',ceil(z*10**18),'with tails',ceil((z+t)*10**18))
    assert z+t<F(999999,10**12)
    assert z+t+F('.00164100000010001')<F('.001642')

def pilots():
    check('.work/corridor_24_31_3_7_10_39.csv',True)
    price(check('.work/corridor_39_51_3_13_9_40.csv',True))
    tails()
if __name__=='__main__':
    if sys.argv[1]=='test':pilots()
    elif sys.argv[1]=='tails':tails();expanded()
    elif sys.argv[1]=='full':full()
    else:
        data={}
        for path in sys.argv[1:]:
            x=check(path)
            assert data.keys().isdisjoint(x)
            data.update(x)
        price(data)
