"""Here: python3 -I -B -S code/againcheck.py .work/rare0_1.pack .work/again0_1_32_4096_32.csv
Here: python3 -I -B -S code/againcheck.py .work/rare0_256.pack code/receipts/again0_256_32_4096_32.csv
"""
import sys
from math import isqrt,gcd,lcm
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rarecheck import packed
from rarejoins import label,fk,prices
def parse(path):
    s=Path(path).read_text().splitlines()
    def fields(line,tag):
        assert line.startswith(tag+',')
        return tuple(map(int,line.split(',')[1:]))
    return fields(s[0],'range'),[fields(x,'check') for x in s[1:-1]],fields(s[-1],'sum')
def verify(path,files):
    full=Path(path).name=='rare0_256.pack'
    data=[parse(p) for p in files]
    end=256 if full else 1
    b0=data[0][0][-2];top=end<<31
    last=data[0][0][2]
    assert all(t[:2]==(0,end) and t[-2]==b0 for t,h,s in data)
    orders=set()
    target={d for t,h,s in data for d,c,p in h}
    old=[]
    for p,a,b,q in packed(path):
        z=gcd(a,b);d=p//2//z
        if z<=b0:continue
        orders.add(d)
        if d in target:
            x=label(p,d,z)
            assert x.q==q
            old.append(x)
    assert target<=orders
    largest=max((p for t,h,s in data for d,c,p in h),default=100)
    trial=fk.primes_upto(isqrt(largest))
    def primal(p):
        for l in trial:
            if l*l>p:break
            if p%l==0:return False
        return True
    def independent(lo,hi):
        primes=fk.primes_upto(113)[1:]
        n0=n1=n2=0
        yes=[]
        for d in sorted(orders):
            seq=bytearray(hi//2)
            for t in primes:
                if d%t==0:continue
                h=(-(2*d+1)*pow(4*d,-1,t))%t
                seq[h::t]=bytes([1])*len(seq[h::t])
            for c in range(lo+1,hi,2):
                p=2*d*c+1
                if p<=top:continue
                n0+=1
                if seq[c//2]:continue
                n1+=1
                if pow(9,d,p)!=1:continue
                n2+=1
                if pow(25,d,p)==1:yes.append((d,c,p))
        return yes,(n0,n1,n2,len(yes))
    fresh=[]
    for (_,_,lo,hi,cut,N),hits,summary in data:
        assert cut==b0 and len(orders)==N and lo==last
        last=hi
        n=sum(max(0,hi//2-max(lo//2,(top//(2*d)+1)//2)) for d in orders)
        assert n==summary[0] and len(hits)==summary[-1] and hits==sorted(set(hits))
        if not full:
            assert independent(lo,hi)==(hits,summary)
            print('independent sieve and pow check PASS')
        ok=match=0
        for d,c,p in hits:
            assert d in orders and lo<c<hi and c%2==1 and p==2*d*c+1>top
            assert pow(9,d,p)==pow(25,d,p)==1
            if not primal(p):continue
            ok+=1
            a,b=fk.periods(p)
            if lcm(a,b)!=d:continue
            fresh.append(label(p,d,c));match+=1
        print('range thresholds',lo,hi,cut,'orders',N,'counts',*summary,'prime',ok,'exact D',match)
    assert len(fresh)==len({x.p for x in fresh})
    if not fresh:return
    seen={e.d for e in fresh};link=[x for x in old if x.d in seen]
    print('fresh rows, D, old joined',len(fresh),len(seen),len(link))
    print('multiplicity fresh',sorted(Counter(Counter(e.d for e in fresh).values()).items()))
    print('multiplicity total for these D above old threshold',sorted(Counter(Counter(e.d for e in fresh+link).values()).items()))
    print('bit counts fresh',sorted(Counter(x.c.bit_length()-1 for x in fresh).items()))
    print('max C, min D, min p, max p',max(x.c for x in fresh),min(x.d for x in fresh),
            min(x.p for x in fresh),max(x.p for x in fresh))
    print('q<=97, 97<q<=10000',sum(x.q<=97 for x in fresh),sum(97<x.q<=10000 for x in fresh))
    prices(fresh,link)
if __name__=='__main__':verify(sys.argv[1],sys.argv[2:])
