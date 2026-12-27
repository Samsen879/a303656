"""Here after bash code/topfactor.sh 15 7 test: python3 -I -B -S code/factverify.py"""
import csv,sys
from pathlib import Path
from math import gcd,lcm,isqrt
from itertools import groupby
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from topverify import init,up,S,N,R,G,K,Q,paint,step,fk
from risecheck import divisors
def check():
    W,T=init()
    reader=iter(csv.reader(open('.work/topfactor_15_7_test.csv')))
    for idx,(b,ps) in enumerate(groupby([p for p in fk.primes_upto(521) if p>251],step)):
        if idx==2:break
        v=paint(W,T,list(ps),b,True)
        def m(r):
            return b+((2*r*r*10**12)**16//84**32).bit_length()-1
        vals=[0]*106
        total=0
        for i,w in enumerate(W):
            def z(a):
                s=T[max(0,m(1)-i)][a]
                for p in (3,5,7):
                    k=G-isqrt(G*G//p)
                    c=up(4*k,3*p) if p==7 or a%p else up(k,p)
                    s+=up(c*T[max(0,m(p)-i-step(p))][(a*p)%R],G)
                return up(s*s,Q)
            y=list(map(z,range(R)))
            cost=sum(t*up(sum(a*y[(j*h)%R] for j,a in enumerate(v)),Q) for h,t in enumerate(w))
            vals[105 if i>=16*52 else (i+7)//8]+=up(cost*S,K*Q)
            total+=cost
        head=next(reader);raw=next(reader)
        assert head[0]=='band' and list(map(int,head[1:]))==[4,b,up(total*S,K*Q)]
        assert raw[0]=='hist' and list(map(int,raw[1:]))==vals
    for i in range(N+1):
        for a in range(R):
            assert next(reader)==['check',*map(str,[i,a,W[i][a],T[i][a]])]
    assert next(reader,None) is None
    print('prices and bins',2,212,'exact cells',2*(N+1)*R,'PASS')
def small():
    ct=Counter()
    for p in fk.inert_primes(7,1<<19):
        M=p//2
        h,g=fk.periods(p)
        D=lcm(h,g)
        if M!=D:continue
        k=M//gcd(h,g)
        q=max(fk.factorize(M))
        if k%q or k//q>31:continue
        ct[k//q]+=1
        for d in divisors(M//q):
            f=M//(q*d)
            assert k*gcd(d,h)*gcd(d,g)*f==M*d*gcd(k//q,f)
            ct[0]+=1
    print('divisor checks',ct[0],'primes by k/q',sorted((i,v) for i,v in ct.items() if i))
if __name__=='__main__':check();small()
