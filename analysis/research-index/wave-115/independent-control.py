from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

# Rational margins only. The proof supplies the analytic inequalities behind them.
theta,eps=F(7,64),F(1,256)
assert F(1)-F(1,16)+eps == F(241,256) < F(31,32)
assert F(1,2)+theta+eps+F(3,16) == F(205,256) < F(31,32)
assert 625*3**10*9 < 10**9
assert 5*(96+576+360+24)*16 < 10**6
assert 3*10**9+F(4,3)*12*10**15 < 2*10**16
assert 2*200*3*2*10*(2*10**16) < 10**24
assert 144+32*10**24 < 10**26
assert 8*10**26 < 10**28
assert 64*10**28 < 10**30
assert 16*24==384 and 16*24*12==4608
assert 45*24==1080 and 16*24*2*13==9984
assert 2*9984==19968
# N/M <= (1+5/(2C))^2; expand the fourth power with C>=9.
assert 9*((1+F(5,18))**4-1)<45 and (1+F(5,18))**2<4
print("exponent budgets and all widened rational constants pass")

def sigma(n):
    return sum(d for d in range(1,n+1) if n%d==0)

for u in (1,3,5,9,15):
    for k in range(1,10):
        m=(2**k)*u
        a=48*sum((-1)**j*sigma(m//(2**(j+2))) for j in range(k-1))
        a+=8*(-1)**(k-1)*sigma(u)
        assert a==8*(2**(k+1)-3)*sigma(u)
        weight=sum(F(4 if d%2 else 24,d) for d in range(1,m+1)
                   if m%d==0 and (d%2 or d%4==0))
        assert weight == F(a,m)

N=512
by_parity=[Counter() for _ in range(4)]
for a,b in product(range(-isqrt(N),isqrt(N)+1),repeat=2):
    n=a*a+b*b
    if n<=N:
        by_parity[((a%2)<<1)+(b%2)][n]+=1
r=sum(by_parity,Counter())

def corr(x,m):
    return sum(r[n]*r[n+m] for n in range(x+1))

def matched(x,m):
    return sum(tab[n]*tab[n+m] for tab in by_parity for n in range(x+1))

count=0
for x in (0,1,2,3,4,7,10,15,22,31,63,80,127,128):
    for m in range(2,129,2):
        tail=corr(x//2,m//2)
        assert corr(x,m)==(tail if m%4 else 2*matched(x,m)-tail)
        count+=1

# Left Hermite reductions modulo 2. Each odd-d congruence class has exactly
# one even representative modulo 2d. Such Hermite matrices are identity mod 2.
for m in (1,3,5,9,15,21,45,105):
    reps=[(m//d,b,d) for d in range(1,m+1) if m%d==0
          for b in range(0,2*d,2)]
    assert len(reps)==sigma(m)
    for d in range(1,m+1):
        if m%d==0:
            assert sorted(b%d for a,b,dd in reps if dd==d)==list(range(d))
print("exact dyadic recurrence controls",count,"and theta Hermite representatives pass")
