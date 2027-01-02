"""Here: python3 -I -B -S code/powerpartial.py | cmp - code/receipts/powerpartial.txt
Only certificates with completely factored M and 3 mod 4 are accepted.
"""
from math import gcd,lcm,prod
from collections import Counter,defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowlarge import fk,prime,order,single
def run():
    T=Counter();blocks=defaultdict(Counter)
    good=[];match=[]
    for q in fk.primes_upto(200000)[1:]:
        # Visit odd d up to q^(2/5) and a few extra multiples for small q.
        for m in range(1,1+1+(200 if q>2000 else 96),2):
            if q>2000 and m**5>q*q:break
            if m>=q:continue
            M=q*q*m;p=2*M+1
            if p<101:continue
            T['tried']+=1
            # Necessary equality for losing a digit, fast rejection.
            if pow(9,q*m,p)!=1 and pow(25,q*m,p)!=1:continue
            fac={q:2,**fk.factorize(m)}
            if not prime(M,fac):continue
            T['certified']+=1
            h,g=(order(p,x,fac) for x in (9,25))
            H,f=(h,g) if h%(q*q)==0 else (g,h)
            D=lcm(h,g);n=gcd(h,g);C=M//D
            if H%(q*q) or f%q or not f%(q*q):continue
            r=D//(q*q);x=H//(q*q);y=f//q;d=gcd(x,y)
            assert lcm(x,y)==r and n==q*d and D*C==M
            T['square']+=1
            if q*q<r**5:continue
            T['target']+=1
            j=p.bit_length()-1
            R=single(p,h,g)
            assert D==q*q*r and C*D==M and (q*q)**6>=D**5
            ok=(R*y**4)**3*D**10 <= (n*d**2*r**4*j**4)**3*(q*q)**12
            T['smallR']+=ok
            T['many']+=C>1
            # Check the equality test on all actual nonzero sums when small.
            blocks[q,r,H,f][p]=j
            if h*g<=1500000:
                for u in (1,3):
                    for v in (1,5):
                        X=[u*pow(9,i,p)%p for i in range(h)]
                        Y=[v*pow(25,i,p)%p for i in range(g)]
                        cnt=Counter((a+b)%p for a in X for b in Y)
                        cnt.pop(0,None)
                        assert 0<max(cnt.values())<=R
                        T['direct']+=1
            record=(p,q,h,g,C,r,x,y,d,R)
            if len(good)<4:good.append(record)
            if C>1 and len(match)<3:match.append(record)
    print('totals',*sorted(T.items()))
    for (q,r,H,f),data in blocks.items():
        assert sum(data.values())<8*f
        # Every prime in this group divides one of the two terms.
        for p in data:assert pow(9,f,p)==1 or pow(25,f,p)==1
    assert sum(map(len,blocks.values()))==T['target']
    print('distinct groups and largest',len(blocks),max(map(len,blocks.values()),default=0))
    print('examples p q h g C r x y d Rupper',*good,*match)
if __name__=='__main__':run()
