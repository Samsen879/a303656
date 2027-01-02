"""After bash code/radialrows.sh 1024 1025 3 1 and radiallevels.py:
python3 -I -B -S code/radialpowerreal.py | cmp - code/receipts/radialpowerreal.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import ceil,gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialpower import vals,mu,N,bg,J,weight,fk
from radiallevels import sample,read,fac,psi,DEN,full
from radialsubsetreal import expand
@cache
def ratio(u):
    return prod((mu(l,b)/(mu(l,0)*weight(l,b))for l,b in fac(u).items()),start=F(1))
@cache
def local(l,b,c,z,w):
    m=min(b,c);one=N(l,b,c)/(weight(l,b)*weight(l,c))
    a=F();t=F()
    C=mu(l,b)*mu(l,c)/(vals(l)[2]*weight(l,b)*weight(l,c))
    for j in range(1,m+1):
        v=l**j;r=gcd(z,v)
        p=F(psi(r),psi(v)) if w%r==0 else F()
        t+=bg(l,j)[1]*(p-F(1,psi(v)))
        a+=bg(l,j)[0]
    assert one==1+a and (t+one,one)==full(l**m,z,w)
    return one.as_integer_ratio(),(t/one).as_integer_ratio(),(t/C).as_integer_ratio()
def solve():
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    s=Counter();state=defaultdict(Counter);n=Counter()
    for q in (101,127,211,241):
        base=prod(mu(l,0)**2/vals(l)[2] for l in fk.primes_upto(q-1)[1:])
        large=0;maxpower=0
        for p,h,g,c in rows[q]:
            M=p//2
            for l,j in fac(M).items():
                if l==q:continue
                maxpower=max(maxpower,l**j)
                if l**j>2**28:large+=1
        for diag,par,u,v,m,z,w,W in sample(q,rows[q],s,False):
            if m==1:continue
            x=y=1;pa=[];pr=[]
            for l,h in fac(m).items():
                (a,d),g,g0=local(l,fac(u)[l],fac(v)[l],gcd(l**h,z),gcd(l**h,w))
                x*=a;y*=d;pa.append(g);pr.append(g0)
            if all(not b for b,c in pa):continue
            for idx,r,f in [(0,W*F(x,y),pa),(1,W*ratio(u)*ratio(v)*base,pr)]:
                c,d=expand(f)
                assert c[0]==d
                for j,a in enumerate(c[1:],1):
                    b=a*r.numerator//(d*r.denominator)
                    for i in par:
                        state[i,idx,j][diag]+=b
                        n[i,idx,j,diag]+=1
        print('q maxpower large',q,maxpower,large,flush=True)
        assert large==0
    print('work',sorted(s.items()))
    old=[r.split()for r in Path('code/receipts/radiallevels.txt').read_text().splitlines()]
    print('s degree full, no E terms except empty, off-diagonal full, each floor and ceiling x1e27')
    for i in [1,2,3]:
        last=max(j for z,ix,j in state if z==i)
        def bounds(t,j,h=(False,True)):
            x=sum(state[i,t,j][v]for v in h);y=x+sum(n[i,t,j,v]for v in h)
            return x*10**27//DEN,-(-y*10**27//DEN)
        for j in range(1,last+1):
            x=bounds(0,j);y=bounds(1,j);z=bounds(0,j,(False,))
            print(i,j,*x,*y,*z)
            assert x[1]>=y[0]>=0
        ref,=[r for r in old if r[:2]==[str(i),'-2']]
        for k,part in enumerate([(False,True),(True,),(False,)]):
            a,b=map(sum,zip(*(bounds(0,j,part)for j in range(1,last+1))))
            lo,hi=map(int,ref[2+2*k:4+2*k])
            assert lo<=b and hi>=a
    print('PASS')
if __name__=='__main__':solve()
