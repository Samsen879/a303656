"""Here: python3 -I -B -S code/jointverify.py | cmp - code/receipts/jointverify.txt"""
import sys
from pathlib import Path
from math import isqrt,ceil,prod
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scalecheck import R,up,grid
def Hlevels():
    # Keep a minimum product for each distinct inflation rather than each size.
    prices={F(1):1}
    primes=[q for q in range(3,1000,2) if all(q%k for k in range(3,isqrt(q)+1,2))]
    assert prod(primes[10:])>1<<512
    for p in primes:
        for a,d in list(prices.items()):
            w=a*(F(4,3) if p<=31 else 2)
            if d*p<min(1<<512,prices.get(w,1<<512)):prices[w]=d*p
    out=[F(1)]*512
    for a,d in prices.items():
        i=d.bit_length()-1
        out[i]=max(out[i],min(a,max(F(4,3)**10,a/2)))
    for i in range(1,512):out[i]=max(out[i],out[i-1])
    return out
def verify():
    lines=(R/'jointscale.txt').read_text().splitlines()
    H=Hlevels()
    b=5*sum(H[z]*isqrt(1<<(z-18))/(1<<z) for z in range(18,512))+F(1,2**179)+F(5,64*511)
    old=5*H[18]/(1<<18)
    new=5*H[27]*(F(1,1<<27)+F(208,100<<18))
    assert [int(lines[0].split()[i]) for i in [3,4,6,9]]==[ceil(x*10**12) for x in (old,new,new-old,b)]
    count=0
    for j,refund,paid in [(226,629674,3350194294),(236,291138,1894665230),
                        (246,134657,1094013991),(256,62309,652790895)]:
        columns=[None]*4
        for c,indices in ((0,(0,2)),(1,(1,)),(2,(3,))):
            data=(R/f'exactcap{c}_check.txt').read_text().splitlines()
            key,=[s for s in data if s.startswith(f'best {j} 3072 ')]
            for col in indices:columns[col]=int(key.split()[3+col*2])+refund
        for G,t in [(8,5),(128,5),(256,5),(512,8)]:
            guess,=[s.split() for s in lines if s.startswith(f'plan {j} {G} {t} ')]
            used=0;total=F(G,1<<34)
            for z in range(18,512):
                x=F(2)**(z-j//2)
                v=G*min(up(F(1<<(4*z)),5),x*x+128*x)/z
                daily=H[z]*5*v/(1<<z)
                if z>=63:
                    a=(max(j,(6*z+4)//5)+4-z*9)*50+23*(z+1)
                    W=F(404,375)*v**8
                    q,r=divmod(a,450)
                    val=80*F(2)**q*up(W*up(F(2**r),50),9)
                    # Check the scaled value directly at power 450.
                    scaled=F(val/80)**9/W
                    assert (scaled.numerator**50<<max(0,-a))>=(scaled.denominator**50<<max(0,a))
                    count+=1
                    mixed=val+daily/(1<<t)
                    if mixed<daily:
                        daily=mixed;used+=1
                total+=daily
            print('verified',j,G,t,used,flush=True)
            assert (used,ceil(total*10**12))==(int(guess[5]),int(guess[7]))
            for shift,idx,offset in [(0,9,12),(new-old,10,17)]:
                due=ceil((b+total+F(paid,10**12)+shift)*10**8)
                assert int(guess[idx])==due
                assert [p-due for p in columns]==list(map(int,guess[offset:offset+4]))
    print('powers checked',count,'budgets 128 PASS')
def samples():
    src=(R/'jointscale.txt').read_text().splitlines()
    bins=Counter()
    for f in ('ordbins_0_32.csv','ordbins_32_256.csv'):
        for line in (R/f).read_text().splitlines()[1:]:
            j,d,w,n,*_=map(int,line.split(','))
            if 3*(d+w)<5*j:bins[min(d,d//2+w-3),j]+=n
    size=0
    for t in [5,8]:
        k,=[i for i,x in enumerate(src) if x.startswith('test '+str(t)+' ')]
        for i in range(16):
            J,g,b,u,v,s,h,e=map(int,src[k+i+2].split())
            assert J==23+i
            total=acc=last=0
            for z in set(x for x,_ in bins.keys()):
                T=max(J,ceil(F(6*z,5)))
                raw=sum(bins.get((z,j),0) for j in range(J,39))
                up1=raw
                for step in range(1,t+1):
                    m=sum(bins.get((z,j),0) for j in range(T+4*step,39))
                    up1+=m<<(step-1)
                if not raw:continue
                size+=1;last+=m
                def passes(bound):
                    e=F(up1*z*10**8,bound)
                    f=F(2)**(2*z-J)
                    return e**5<=1<<(4*z) and max(0,e-f)**2<=128**2*f
                assert passes(g)
                if z==b:assert (raw,up1)==(u,v) and not passes(g-1)
                total+=raw;acc+=up1
            assert (total,acc,last)==(s,h,e)
    print('weighted count comparisons',size,'PASS')
if __name__=='__main__':
    verify();samples()
