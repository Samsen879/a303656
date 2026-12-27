"""Here: bash code/rotmean.sh 2 15 test
Here: python3 -I -B -S code/rotcheck.py .work/rotmean_2_15.csv
"""
from pathlib import Path
from fractions import Fraction as F
from math import prod,ceil,gcd,floor,lcm
from collections import Counter
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstmean import fk,base,fac,invI,A,rows

def sign(c,z):
    return bool((c//2 and z%3==0) ^ (c%2 and z%5 in (1,3)))
def label(c,z):
    p=2*z+1
    if p<=5:return False
    t=pow((3 if c//2 else 1)*(5 if c%2 else 1),z,p)
    assert t in (1,p-1)
    return t==p-1
def direct():
    ctr=Counter()
    for p in fk.inert_primes(7,1<<20):
        h,g=fk.periods(p)
        D=lcm(h,g);k=D//gcd(h,g)
        if 2*D+1!=p:continue
        for c in (1,2,3):assert sign(c,D)==label(c,D)
        ctr['signs']+=3
        if k>31 or max(fac(D))<=97:continue
        t=3**fac(D).get(3,0)
        x=h//gcd(t,h);y=g//gcd(t,g)
        r=D//t
        a,b=r//x,r//y
        assert gcd(a,b)==1 and a*b==k//gcd(k,t)
        assert min(a,b)==1
        m=max(i for i in range(1,32,2) if r%i==0)
        avg=(F(1,a)+F(1,b))/2
        assert F(16,31)<=F(m+1,2*m)<=avg<=1
        ctr['both' if a==b==1 else 'h' if a>1 else 'g']+=1
    print('classes',*sorted(ctr.items()))

def lift(half):
    return F(1,10 if half==97 else 5) if half else F(16,31)
def reduce97(c,R,u,J,H,gap,half=0):
    delta=[0]*((H+1)*R);count=cap=hi=0
    for d in range(1,1<<10,2):
        factors=sorted(fac(d).items())
        if factors and factors[-1][0]>97:continue
        count+=1
        a=base
        for i,(p,b) in enumerate(factors):
            e=prod(q**k for q,k in factors[:i+1])
            x=(F(1,2)+F(84*e*e,10**6))*invI(e)
            y=base*F(866026 if i+1<len(factors) and factors[i+1][0]<=31 else 707107,10**6)
            a=min(a,max(x,y))
        m=max(i for i in range(1,32,2) if i%3 and d%i==0)
        share=F(1+m,2*m)
        if half:
            divs=[t for t in range(1,half+1,2) if t%3 and not d%t]
            share=min((F(1,x)+F(1,y))/2 for x in divs for y in divs if x*y<=half)
            assert share>=lift(half)
        s=sum(b*(p**u).bit_length() for p,b in factors)
        old=s+gap;hi=max(hi,old)
        new=gap+(d**u).bit_length()-1
        far=H
        while 2**((H-far)*6)*d**(6*u+1)<2**(J*(6*u+1)):far-=1
        assert s<=far<=new<=old<=H
        ab,ad,bc,bd=[floor(A*t/invI(d)/d) for t in (base,-base*lift(half),-a,a*share)]
        cap+=sum(map(abs,(ab,ad,bc,bd)))
        for x in range(R):
            if gcd(2*x*d+1,R)>1:continue
            active=sign(c,x*d)
            for i in range(old+1):
                key=i*R+x
                delta[key]+=ab+(ad if active and i<=s else 0)+(bc if i<=new else 0)+(bd if active and i<=far else 0)
    return ['fixed',count,cap,hi],delta

def verify(path):
    half=int(Path(path).stem.split('_')[1]) if Path(path).stem.startswith('halfrot_') else 0
    assert half in (0,31,97)
    name,c,J,R,u,Q,L,H,gap,Z=rec=next(it:=rows(path))
    assert rec==['setup',c,15,105,4,113,10,75,27,A]
    prev=[0]*((H+1)*R)
    for x in range(R):
        if gcd(2*x+1,R)!=1:continue
        for i in range(gap+1):
            prev[i*R+x]=ceil(A*base*(1-lift(half) if i==0 and sign(c,x) else 1))
    expected=[0]*31;checked=slack=0
    for k,p in enumerate(fk.primes_upto(Q)[1:],1):
        change=[0]*len(prev)
        if p==97:
            head,change=reduce97(c,R,u,J,H,gap,half)
            assert next(it)==head
        post=[];step=[]
        for i in range(H+1):
            for x in range(R):
                kind,l,j,y,a,b=next(it)
                assert (kind,l,j,y)==('cell',p,i,x)
                post.append(a);step.append(b)
        width=(p**u).bit_length();cycle=1
        while pow(p,1+cycle,R)!=p%R:cycle+=1
        infl=F(4,3) if p<=31 else F(2)
        # Sum all shifts in a row over their exact periodic orbit,
        # including the initial (possibly non-periodic) thresholds.
        for i in range(H+1):
            first=max(1,ceil(F(i,width)))
            den=p**(first-1)*(p**cycle-1)
            terms=[(R*max(0,i-j*width),pow(p,j,R),
                    den//p**j if j<first else p**(first+cycle-1-j)) for j in range(1,first+cycle)]
            for x in range(R):
                n=i*R+x
                val=sum(prev[t+(v*x)%R]*z for t,v,z in terms)
                diff=step[n]*den-val
                assert 0<=diff<4*den
                slack=max(slack,-(-diff//den))
                assert post[n]==prev[n]+ceil(infl*step[n])-change[n]
                checked+=1
        prev=post
        if p>97:expected[3]+=step[H*R+1]**2
    for i in range(31):
        t,j,x,w=next(it)
        assert (t,j,w)==('slice',i,expected[i])
    label,num,mod,upper=next(it)
    assert [label,num,mod]==['end',k,R] and upper>=max(prev)
    assert next(it,None) is None
    print('tiny',c,Path(path).stat().st_size,sha256(Path(path).read_bytes()).hexdigest())
    print('cells, max slack, fixes, mean',checked,slack,head[1],expected[3],'PASS')
if __name__=='__main__':
    for p in (3,5,7,11,13):assert 2**(4*(p**17).bit_length())<=p**69
    for arg in sys.argv[1:]:verify(arg)
    direct()
