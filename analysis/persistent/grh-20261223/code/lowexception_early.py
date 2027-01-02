# Replay here: python3 -I -B -S code/lowexception_early.py
# Check the first rough prime separately above 2^46.
from math import isqrt,lcm
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_low import R,S,A,parse,weight,gamma16,ceil,fact
def main():
    counts={};s=0
    for line in (R/"lowexception_earlycounts.txt").read_text().splitlines():
        p,n,x,_,_=map(int,line.split())
        s+=n
        assert x==s and p not in counts
        counts[p]=n
    assert sorted(counts)==[t for t in range(251,max(counts)+1,2) if all(t%d for d in range(3,isqrt(t)+1,2))]
    first=251
    z=set();tot=0;large=0;peak=0;row=[0]*7
    for path in sorted(R.glob("lowexception_early_[0-9]*.txt")):
        (a,b,l,h),points,N=parse(path)
        assert (l,h)==(46,52) and a==first and b<=max(counts)
        assert N[2]==sum(v for p,v in counts.items() if a<=p<=b)
        assert N[2]>=N[3]>=N[4]>=N[5]>=N[6]
        first=b+1
        row=[x+y for x,y in zip(row,N)]
        amount=0
        for p,(t,s,q,h,g,w) in points.items():
            M=(p-1)//2
            assert p not in z and p%4==3 and (1<<46)<M<(1<<52)
            z.add(p)
            assert a<=t<=b and t in counts and M%t==0 and 37<=q<=s<=241
            n=M//t;f=fact(n)
            assert max(f)==s
            if w>0:
                assert pow(w,p-1,p)==1 and all(pow(w,(p-1)//d,p)!=1 for d in [2,t,*f])
            else:
                assert w==-1 and all(p%d for d in range(3,isqrt(p)+1,2))
            for x,d in [(9,h),(25,g)]:
                assert n%d==0 and pow(x,d,p)==1 and all(pow(x,d//r,p)!=1 for r in fact(d))
            D=lcm(h,g)
            c=fact(D);assert max(c)==q;del c[q]
            gam=gamma16(h,g)
            large+=gam>16;peak=max(peak,gam)
            amount+=ceil(F(S*gam,16*D)*weight(c))
        print("batch",a,b,*N,amount)
        tot+=amount
    assert row[-1]==len(z)>0
    print("early",first-1,large,peak,tot,ceil(F(5*A*tot,S)))
    print("total",*row)
if __name__=="__main__":
    assert __debug__
    main()
