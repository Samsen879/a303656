"""Here: bash code/center_tables.sh"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,isqrt,prod,gcd
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import fk,loglo,ehi,sqrt_hi

def load(name):
    with open(name) as f:
        head=list(map(int,next(f).split()[1:]))
        next(f)
        rows=[list(map(int,r.split(','))) for r in f]
    assert [r[0] for r in rows]==list(range(head[2]+1))
    return head,[r[1:] for r in rows]
def small():
    A,B=load('.work/independent_small.csv')
    C,D=load('.work/concentrated_small.csv')
    assert A[:4]==C[:4]==[61,9,17,17]
    R=2**56
    def bound(p,k):
        return 1+isqrt(isqrt(R**4//p**k))
    def geom(arr,r,b):
        G=[ceil(r*arr[0]/(1-r))]
        for i in range(1,len(arr)):
            j=max(0,i-b)
            G.append(ceil(r*(arr[j]+G[j])))
        assert all(x>=y for x,y in zip(G,G[1:]))
        return G
    for i,(a,b,c) in enumerate(((0,0,0),(6,6,4),(6,5,5),(5,5,6),(4,4,4))):
        N=9 if i==0 else 18
        t=[A[4] if i==0 else C[2*i+2]]+[0]*(17*N)
        tot=[0]*18
        for p in fk.primes_upto(61):
            if p==2:continue
            l=(p**9).bit_length()
            if i==0:
                x=geom(t,F(1,p),l);w=x
                top=[k*k for k in x]
            else:
                x=geom(t,F(bound(p,a),R),l);y=geom(t,F(bound(p,b),R),l)
                h=geom([sum(s) for s in zip(t,x,y)],F(bound(p,c),R),2*l)
                w=[sum(s) for s in zip(x,y,h)]
                top=geom(x,F(bound(p,b),R),l)
            for j in range(18):
                tot[j]+=(4 if p<=31 else 3)*top[j*N]
            t=[v+ceil((F(4,3) if p<=31 else 2)*m) for v,m in zip(t,w)]
        assert t[0]==(A[5] if i==0 else C[2*i+3])
        assert tot==[r[0] if i==0 else z[i-1] for r,z in zip(B,D)]
    print('small tables: all 90 cells and 5 untruncated products PASS')
def direct():
    A,B=load('.work/independent_small.csv')
    C,D=load('.work/concentrated_small.csv')
    v=[[F(0)]*5 for _ in range(18)]
    lows=[]
    cnt=0
    for p in (3,5,7,11,13):
        vals=[]
        for exps in product(range(3),repeat=len(lows)):
            s=prod(x**k for x,k in zip(lows,exps))
            for k in (p,p*p):
                u=s*k
                vals.append((u,s,sum(1<<j for j,x in enumerate(exps) if x)))
        for a,r,h in vals:
            for b,s,t in vals:
                d=gcd(r,s)
                coeff=F(4,3)**(1+bin(h|t).count('1'))
                w=min(17,min(a,b).bit_length()-1)
                v[w][0]+=coeff/(a*b)
                w=min(17,((a*b).bit_length()-1)//2)
                for j,(alpha,beta,lam) in enumerate(((6,6,8),(6,5,6),(5,5,4),(4,4,4)),1):
                    # Take the fourth root of a lower fixed-point bound.
                    z=isqrt(isqrt(10**60*d**lam//(a**alpha*b**beta)))
                    v[w][j]+=coeff*z/10**15
                cnt+=1
        lows.append(p)
    for l in range(17,-1,-1):
        if l<17:v[l]=[i+j for i,j in zip(v[l],v[l+1])]
        assert v[l][0]<=F(B[l][0],3*A[4]**2)
        assert all(x<=F(y,3*z) for x,y,z in zip(v[l][1:],D[l],C[4::2]))
    print('explicit ordered pairs',cnt)
def root4lo(q):return F(isqrt(isqrt(q*10**48)),10**12)
def tail(x,Q,k,nu,l):
    r=nu-1;m=max(k-1,0);L=loglo(Q)
    assert Q>=10**6 and F(m)<L*nu
    z=F(311,100)*k/L+F(18,Q)+l
    pref=x*ehi(z)/(1-F(1,Q))**2/root4lo(Q)**int(4*r)/L
    return pref*(1+F(8,5)/r*sum(prod(range(m-i+1,m+1))/(r*L)**i for i in range(m+1)))
def tables():
    A,B=load('code/receipts/independent30.csv')
    C,D=load('code/receipts/concentrated.csv')
    q=2000000
    assert A[:5]==[30000000,64,80,1857858,2**52]
    assert C[:4]==[q,32,80,148932]
    assert C[4::2]==[2**50,2**52,2**52,2**36]
    r=root4lo(q)
    tailc=[tail(F(A[5],A[4])**2,A[0],4,F(2),0),
        tail(F(C[5],C[4]),q,2,F(3),8/r**2),
        tail(F(C[7],C[6]),q,0,F(11,4),4/r**2+16/r),
        tail(F(C[9],C[8]),q,0,F(5,2),4/r**2+16/r),
        tail(F(C[11],C[10]),q,6,F(2),0)]
    assert all(x<F(y) for x,y in zip(tailc,('.000118118','1.290e-11','5.936e-11','2.329e-9','.094738')))
    print('tails',*[float(t) for t in tailc])
    tab=[]
    for j in range(81):
        vals=[F(B[j][0],3*A[4]**2)]+[F(v,3*s) for v,s in zip(D[j],C[4::2])]
        tab.append([a+b for a,b in zip(vals,tailc)])
        if j in (32,33,34,35,36,37,38,42,48,60,70,80):print(j,*[float(t) for t in tab[-1]])
    assert all(x<F(y) for x,y in zip(tab[37],('.005509','.000005381','.000000522','.000000321','.946')))
    return tab
def bound(tab,j,k,cs):
    def point(c):
        r=c.bit_length()-(c==1)
        n=j-r
        b=F(1,2*c)+k*sqrt_hi(F(2*c+1,2**n))
        return (n,b,sqrt_hi(b*k),sqrt_hi(sqrt_hi((2*c+1)*k**3)))
    m=v=0
    for c in cs:
        n,b,x,y=point(c)
        for h in cs:
            d,g,u,w=point(h)
            a=tab[(n+d)//2]
            m+=b*g*sqrt_hi(tab[n][0]*tab[d][0])
            v+=a[1]*x*u+a[2]*(x*w+u*y)+a[3]*y*w
    return [m,v,sqrt_hi(m+v)]
if __name__=='__main__':
    small();direct()
    t=tables()
    caps=((37,32,1,405),(37,16,3,566),(37,8,5,660),(37,5,7,723),(42,10,9,573),(48,32,9,404),(60,100,15,333))
    for n,k,cs,c in caps:
        m,v,r=bound(t,n,k,range(1,cs+1,2))
        assert r<F(c,10000)
        if n==37 and cs==1:assert m<F('.001377851') and v<F('.000260447')
        print('case',n,k,cs,*map(float,(m,v,r)))
