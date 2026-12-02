from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import gcd,isqrt,prod

N=25000
A,B=3**270,5**135
m=441*39929
c,rem=divmod(A*A+B*B-5**200-3**113+7986363,m)
assert rem==0 and c.bit_length()==832
assert sha256(str(c).encode()).hexdigest() == '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2'
u0,v0=N*A//3,(8*5**140-4*5**70-1)//3
n=N*N*(m//9)*c
L=u0*u0+v0*v0
r=L-n
assert r.bit_length()==206 and gcd(r,n)==gcd(r,c)==1

def prime_trial(p):
    if p in (2,3): return True
    if p<2 or p%2==0 or p%3==0: return False
    for t in range(5,isqrt(p)+1,6):
        if p%t==0 or p%(t+2)==0:
            return False
    return True

small=[3,37,41,1627,67362697]
s,t=10027833173,37227880075679
mid=426470542843260637225950707197
P=114399845016951322909879911366867541743002035181
certified=set(small+[s,t,17])
assert all(prime_trial(p) for p in certified)
for p,ff in ((mid,(s,t)),(P,(mid,))):
    assert set(ff)<=certified and prod(ff)>isqrt(p)
    assert (p-1)%prod(ff)==0 and pow(2,p-1,p)==1
    assert all(gcd(pow(2,(p-1)//f,p)-1,p)==1 for f in ff)
    certified.add(p)
factors=small+[P]
assert prod(factors)==r and len(set(factors))==6
assert set(factors)<=certified
print('Residual (206 bits) factored and certified; distinct literal C has 832 bits')

D=[prod(fs) for j in range(7) for fs in combinations(factors,j)]
halves=[(d,r//d) for d in D if d<r//d]
assert len(halves)==32 and sum(d*d%16==9 for d,e in halves)==16
assert n%128==64 and n//64%8==r%8==1
assert n%49==0 and n//49%7==2 and r%7==3
assert all(pow(x,3,7)==1 for x in (17*r%7, (17*(n//49)-4)%7))
assert (17*r)%8==(17*(n//64))%8==1
H=4*L

def powers(p,limit):
    vals=[]
    x=p
    while x<=limit:
        vals.append(x)
        x*=p
    return vals

def admissible(k):
    return k%8==1 and pow(k%7,3,7)==6

def assign_and_test(k,d,e,pp):
    km=k%112
    x,y=1,1
    for p,block in pp:
        if d%p==0:
            x*=block
        else:
            y*=block
    if (d*(x%112)-e*(y%112))%112:
        return False
    # Check the whole numerator of 4V^2 directly.
    v4=4*n*k-(d*x-e*y)**2
    if v4<0:
        return False
    u=isqrt(v4)
    assert u*u!=v4
    return True

one={}
for p in [17,*factors]:
    tally=0
    for pp in powers(p,H):
        if not admissible(pp):
            continue
        for d,e in halves:
            if r%p:
                # A prime off r can be assigned to either member.
                for x,y in ((d*pp,e),(d,e*pp)):
                    if (y-x)%112==0 and (v4:=4*n*pp-(y-x)**2)>=0:
                        assert isqrt(v4)**2!=v4
                        tally+=1
            else:
                tally+=assign_and_test(pp,d,e,((p,pp),))
    one[p]=tally
assert one=={17:886,3:0,37:0,41:502,1627:0,67362697:70,P:0}
print('Prime-power radicands:',[one[p] for p in (17,41,67362697)])

counts=[]
split=[p for p in factors if p%4==1]
assert split==[37,41,67362697,P] and P>37**2
for p,q in combinations(split,2):
    qpow=[(qj,qj%112) for qj in powers(q,H*H)]
    count=0
    for pi in powers(p,H*H):
        pm=pi%112
        for qj,qm in qpow:
            if not admissible(pm*qm):
                continue
            for d,e in halves:
                pm1,pm2=(pm,1) if d%p==0 else (1,pm)
                qm1,qm2=(qm,1) if d%q==0 else (1,qm)
                if (d*pm1*qm1-e*pm2*qm2)%112:
                    continue
                count+=assign_and_test(pi*qj,d,e,((p,pi),(q,qj)))
    counts.append(count)
assert counts==[51107,10487,1720,20216,1184,304] and sum(counts)==85018
print('Two-prime nonnegative radicands:',counts,'total',sum(counts))
