"""Here: python3 -I -B -S code/thirdprice.py test
Apply: python3 -I -B -S code/thirdprice.py price .work/anchor_0_226_256.txt
"""
import sys
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from time import process_time
from resource import getrusage,RUSAGE_SELF
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import mass,endpoint
from bycount import R,S,G,top
from counttap import parse,real,scale,total,stretch,read
from fineprice import params,table
from fineslack import rec
@lru_cache(12000)
def group(l):
    # 1/24 bit in C gives 1/8 bit in log length.
    assert G==120 and R==32 and l+30<=17*G
    v=[]
    for t in range(6):
        h=l+30-5*t
        a,b=mass(h-5,h)
        v.append((4*t,b,a-b))
    assert mass(l,l+30)==(sum(z+w for _,z,w in v),sum(z for _,z,_ in v))
    return v
def newtables(l,B,u,r,H,E):
    assert H>=101
    v=group(l)
    p,q=table(B,u,r,H-1,E) # signed, free
    x=[];y=[];z=[]
    for k in range(len(p)):
        # The integer weights b and a-b are common to all d.
        s=t=w=0
        for g,c,d in v:
            j=max(0,k-g)
            s+=q[j]*c
            t+=p[j]*d
            w+=min(q[j],2*p[max(0,j-50)])*d
        x.append(s);y.append(t);z.append(w)
    return (y,z),(x,[top(2*f,3) for f in x])
def weighted(j,l,B,pair):
    u,r,H,E=params(j,l,B)
    T=newtables(l,B,u,r,H,E)
    x,y=total(B,u,pair,T)
    a,b=mass(l,l+30)
    assert (x>0)==(b>0) and (y>0)==(a>b)
    return x,y
def rows(filename):
    with Path(filename).open() as f:
        for (L,B,a,h,t),pair in parse(f):
            for j in range(a,h):
                l=real(j,L)
                u,r,H,E=params(j,l,B)
                v=stretch(pair,B,j*G-l,t,u)
                x,y=weighted(j,l,B,v)
                yield (L,B,j),(x,y)
def check():
    from math import gcd
    assert 2**50<3**32
    m=n=0
    # Direct independent totient summation and the overlap with 3.
    for j in (226,236,246,256,287):
        for L in range(20,56,2):
            l=real(j,L)
            for t,b,d in group(l):
                h=l+30-5*(t//4)
                w=z=0
                for c in range(endpoint(h-5)+1,endpoint(h)+1):
                    if c%2==0:continue
                    assert (1<<(h-5))<c**G<=(1<<h)
                    a=c;p=3;u=c
                    while p*p<=u:
                        if u%p==0:
                            a-=a//p
                            while u%p==0:u//=p
                        p+=2
                    if u>1:a-=a//u
                    v=top(S,c*a)
                    w+=v
                    if c%3==0:z+=v
                    m+=1
                assert b==z and b+d==w
                n+=1
    def phi(u):return sum(gcd(u,x)==1 for x in range(1,u+1))
    from functools import cache
    phi=cache(phi)
    t=0
    for c in range(1,48,2):
        for z in range(1,72,2):
            for p in (3,5,7,11):
                assert phi(c*z*p)>=phi(c*z)*(p-1)
                if p==3 and c%3==0:
                    assert 2*phi(c*z*p)>=3*phi(c)*phi(z*p)
                t+=1
    print('C subdivisions',n,'odd C',m,'phi',t,'PASS',flush=True)
    for (j,l,B),_,pair in read(Path(__file__).parent/'receipts/countcover.txt'):
        x,y=weighted(j,l,B,pair)
        a,b=mass(l,l+30)
        q,w=scale(B,*params(j,l,B),pair)
        assert b and a>b
        old=q*b+w*(a-b)
        charge=min(b*q,x)+min((a-b)*w,y)
        print(j,l,B,'old new x1e9',top(old*10**9,S*S),top(charge*10**9,S*S),
              'gain per million',10**6*(old-charge)//old,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='test':check()
    elif sys.argv[1]=='price':
        for name in sys.argv[2:]:
            for k,v in rows(name):print('third',*k,*v,flush=True)
            print('cpu',round(process_time(),2),'RSS',getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)
    else:raise ValueError('mode')
