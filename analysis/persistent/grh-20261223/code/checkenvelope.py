"""Here: python3 -I -B -S code/checkenvelope.py | cmp - code/receipts/checkenvelope.txt"""
# Independent crosscheck of Euler products and the printed digits. The proof
# uses the integer enclosures in envelope.py, not this Decimal comparison.
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

getcontext().prec=65
doc=Path('ENVELOPE.md').read_text()
tab=[tuple(map(int,l[1:-1].split('|'))) for l in doc.splitlines()
     if l.startswith('|') and l[1].isdigit() and l.count('|')==9]
d=Path('code/receipts/envelope.txt').read_text().splitlines()
assert len(tab)==30
assert tab==[tuple(map(int,t.split())) for t in d[3:33]]
ps=[p for p in range(3,5001,2)
    if all(p%i for i in range(3,int(p**.5)+1,2))]
assert len(ps)==668
a=D(2).ln()

@lru_cache(None)
def values(u):
    # Form the full Dirichlet polynomial before removing known prime factors.
    s=D(u)/128
    def f(n):
        x=D(n)
        # Exact rational exponent represented using successive square roots.
        for _ in range(7):
            x=x.sqrt()
        return 1/x**u
    nums={k:f(k)/k for k in range(1,5001,2)}
    z=sum(nums[k] for k in range(1,4096,2))+nums[4095]*4095/(2*s)
    for p in ps:z*=1-nums[p]
    return z,nums

@lru_cache(None)
def omega(w,u):
    z,nums=values(u)
    big=z**(2**w-1)
    for p in ps:
        w0=(D(4)/3 if p<=31 else D(2))**w-1
        big*=1+w0*nums[p]
    return (D(18)**w+big/2**w).ln()/a


cost=0
peak_error=0
for J,w,u,k,b,E,y,br in tab:
    K=D(k)/4096
    assert K>omega(w,u)
    s=D(u)/128
    t=1-(1+s)/w
    A=(1-1/D(w))/3-5*s/(6*w)
    y0=A-(D(128*J*(J-1)*(J+16)).ln()/a+K/w)/J
    b0=(y0+t/6)/(1+t)
    assert 0<=y0*10**6-y<D('1.0001') and 0<=b0*10**6-br<D('1.0001')
    if b==0:
        assert E==0
        continue
    b=D(b)/100000
    d=D('.5')-2*b-(D('.5')-b+(1-b)*s)/w
    m=D('5.5')*((K/w-J*d)*a).exp()/(1-(-d*a).exp())
    assert 0<m<D(E)/10**12
    cost+=m
    peak_error=max(peak_error,1-m*10**12/E)
assert cost<F('.000037002502')
print('Euler rows',len(tab),'distinct factors',omega.cache_info().currsize,
      'steps x1e12 floor',int(cost*10**12))
# Recompute both new allowances entirely in rational arithmetic.
t=F('.101267939787')+F('.000192225784')-F('.000057489457350')-F('.000061484')
t-=F('.000037002502')
u=t-F('.000018382353')
assert F('.101304189611')<t and F('.101285807258')<u
assert F('.101267939787')+F('.000065835227')*F(7,8)-F('.000037002502')-F('.000018382353')>F('.101270159787')
print('step, joint lower x1e12',int(t*10**12),int(u*10**12))
print('PASS')
