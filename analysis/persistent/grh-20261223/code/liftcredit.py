"""Here: python3 -I -B -S code/liftcredit.py"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shortlift import L,primes,rebate,pw,loglo,top,up,dn
from charged import S,Edge,exp2,G,mass,out,inv
stem=Path(__file__).resolve().parent/'receipts'
length=200
# Lower bound for v above the elected least prime; logs in eighths of a bit.
@lru_cache(None)
def groups():
    g=[0]*513
    for p in primes():
        k=(p**8).bit_length()
        g[k]+=L//(p-1)
    h=loglo(2)/8
    a=F('.193')/h**2+F('3.1')/h
    for j in range(146,513):
        k=j-1
        r=(1-a*pw(-k,16))*F(9999,10000*k)
        assert r>0
        g[j]=dn(r)
    return g
def rough(b):
    g=groups()
    n=length*8
    d=[L]+[0]*n
    prev=d
    def export(w):
        acc=[];v=-L
        for i,t in enumerate(w):
            v+=t
            acc.append(v)
        left=[acc[min(n,j*8*49//48)] for j in range(length+1)]
        assert acc[0]==0 and len(acc)==n+1
        return acc[::8],left
    a=[export(d)]*(8*b+1)
    for k in range(8*b+1,513):
        # Small groups are disjoint. Beyond 18 bits never use adjacent hats.
        u=d if k<=146 else prev
        z=g[k]
        nxt=d[:k]+[x+(y*z)//L for x,y in zip(d[k:],u)]
        prev,d=d,nxt
        a.append(export(d))
    return a

@lru_cache(None)
def allrough():
    return tuple(rough(b) for b in range(6,17))

@lru_cache(None)
def always(b,sign):
    # Positive increments. At most 5 steps per band for the lower bound.
    e=rebate(b,sign)
    if not e:return []
    step=(len(e)+4)//5
    ans=[]
    for i in range(0,len(e),step):
        v=e[i:i+step]
        ans.append((v[-1][0],sum(q for j,q in v)))
    assert all(m>8 for m,r in ans)
    return ans

@lru_cache(260000)
def rebategrid(h,u,t):
    # Decline to use fine support above 64 bits and long tails.
    h=min(512,h)
    if u>length or t+8>u:return (0,0)
    val=[0,0]
    for b,table in enumerate(allrough(),6):
        if b*8>=h:break
        # Require n>floor(8*(t-b+1)*49/48), including fractional bits.
        low=max(0,t-b+1)
        v,left=table[h]
        for i in range(2):
            for m,z in always(b,i):
                r=u-b-m
                if r<=low or v[r]<=left[low]:break
                val[i]+=z*(v[r]-left[low])
    return tuple(q*S//(L*L) for q in val)

@lru_cache(50000)
def price(h0,h1,u,B):
    # One price valid before taking minima in (1236).
    h=8*(B or u)
    t=(u-B if B and u>B else 0)
    p,q=rebategrid(h,u,0)
    r,s=rebategrid(h,u,t)
    if t>=14:p,q=r,s  # (1214) may be the smaller price.
    a=2*(p+r);b=2*(q+s)
    i=2
    while True:
        v=top(8*(h1-2*u*G),G*(i-1))
        if v<=46:break
        k=min(h,v)
        w=max(0,u-top(k,8))
        p,q=rebategrid(k,u,w)
        a+=p<<i;b+=q<<i
        i+=1
    return a,b
class Reduced(Edge):
    def __init__(self):
        super().__init__(True)
    def row(self,j,l,h,B):
        a,b=mass(l,h)
        if not a:return 0
        p,r=self.bounds(j,l,h,B)
        u=(exp2(j)-3*h)//G
        c,d=price(j*G-h,j*G-l,u,B)
        assert p>=c and r>=d
        x=r-d
        y=max(p-c,x)
        f=a*x+b*(y-x)
        if j<288:
            w=515*inv(l)
            assert w<1000*S
            f=top(f*(1000*S-w)+w*a*p,1000*S)
        return top(f*1845500*out,j*693147*S*S)
if __name__=='__main__':
    for b in range(6,17):
        print('charges',b,[(m,g*10**6//L) for m,g in always(b,1)])
    U=Reduced()
    for j,l,k in ((256,7,36),(256,9,44),(256,11,56),(256,12,0),(300,8,34),(350,9,34)):
        lo=l*G-G//4;hi=l*G
        w=(exp2(j)-3*hi)//G
        p,r=U.bounds(j,lo,hi,k)
        c,d=price(j*G-hi,j*G-lo,w,k)
        print('sample',j,l,k,'x1e6',*(v*10**6//S for v in (p,r,c,d)))
