"""Standalone exact arithmetic certificate for uniform panel completion.

Conclusion (using the proved Fourier/union bound): for every integer
1<=Q<=2*10^76 coprime to 2*prod(P), and every residue b mod Q, there are
at least 10^45 distinct n
in the original native interval with n=b mod Q, n=N0 mod8, and all 44,460
old inert valuations equal to those of N0.  This is not a norm certificate.
"""
from math import gcd,isqrt,prod
from fractions import Fraction as F

N0=3**540+5**270+7986363
S=sorted(3**(5+18*u)+5**(200+9*v) for u in range(30) for v in range(19))
P=[p for p in range(3,884,4) if all(p%d for d in range(2,isqrt(p)+1))]
L=S[-1]+1;TOP=min(3**545+5**200,3**5+5**371);W=TOP-L
assert len(S)==len(set(S))==570 and len(P)==78 and L<=N0<TOP and N0%8==5
def val(r,p):
    e=0
    while r%p==0:r//=p;e+=1
    return e
T=[[val(N0-s,p) for s in S] for p in P];E=[max(row) for row in T]
M=prod(p**e for p,e in zip(P,E));step=8*M
bad={}
for p,e,row in zip(P,E,T):
    inv=pow(step//p**e,-1,p)
    bad[p]={((s-N0)//p**e*inv)%p for s,z in zip(S,row) if z==e}

core={3,7,11,23,31,43,59,163,199,307,331,379,443,463,503,523,
      547,563,571,587,599,607,647,659,691,719,727,743,751,787,811,823}
assert core<=set(P)

def bound(p,A):
    # All cyclic convolution coefficients stay below 2^bits: total mass
    # at every squaring is at most len(A)^64 < 2^(bits-1).
    a=len(A);k=64;bits=(a**k).bit_length()+1
    per=bits*p;mask=(1<<per)-1;digit=(1<<bits)-1
    z=sum(1<<(bits*j) for j in A);power=1
    while power<k:
        z*=z;z=(z&mask)+(z>>per)
        if z>=mask:z-=mask
        power*=2
    counts=[]
    for _ in range(p):counts.append(z&digit);z>>=bits
    assert z==0 and sum(counts)==a**k
    moment=p*sum(c*c for c in counts)-a**(2*k)
    assert moment>=0 and moment%2==0
    scaled=(moment//2)*1024**(2*k);r=scaled
    for _ in range(7):r=isqrt(r)
    if r**(2*k)<scaled:r+=1
    assert r**(2*k)>=scaled
    return min(F(a),F(p-a),F(r,1024))

C={}
for p in core:
    A=bad[p] if len(bad[p])<=p//2 else set(range(p))-bad[p]
    C[p]=bound(p,A)
rho=prod(F(p-len(bad[p]),p) for p in core)
Z=prod(F(p-len(bad[p]),p)+C[p] for p in core)
# For every core interval of length ell<=H, the geometric-sum integral
# bounds each conductor-d frequency L1 sum by d*(1+ln(H)).
H=17*10**56
# Four positive terms of exp(7/10) already exceed 2, so ln(2)<7/10.
assert F(1)+F(7,10)+F(49,200)+F(343,6000)>2
lam=135
assert H<2**191 and 1+F(7,10)*191<lam
D=lam*(Z-rho)
tail=set(P)-core
B=sum(len(bad[p]) for p in tail)
s=sum((F(len(bad[p]),p) for p in tail),F(0))
assert s<1
threshold=(D*(B+1)+rho*B)/(rho*(1-s))
minimum_H=threshold.numerator//threshold.denominator+1
lower=rho*(1-s)*H-D*(B+1)-rho*B
assert H>=minimum_H and lower>10**45
assert step*H*(2*10**76)<=W
print('PASS: Q<=2*10^76, coprime to the old primes and 2, any specified residue; more than 10^45 targets.')
print('H =',H)
print('minimum H from this bound =',minimum_H)
print('integer lower count =',lower.numerator//lower.denominator)
print('exact certified maximum Q =',W//(step*H))
