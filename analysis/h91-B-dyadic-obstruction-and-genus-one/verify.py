"""Independent dyadic obstruction and surviving rational-quartic identities."""
from itertools import product

one=(1,0)
def mul(x,y):
    a,b=x; c,d=y
    return a*c-3*b*d,a*d+b*c+b*d
def scale(n,x): return (n*x[0],n*x[1])
def sub(x,y): return x[0]-y[0],x[1]-y[1]
def mod(x,m): return x[0]%m,x[1]%m
def inv(x,m):
    a,b=x
    return mod(scale(pow(a*a+a*b+3*b*b,-1,m),(a+b,-b)),m)
def units(m): return ((a,b) for a,b in product(range(m),repeat=2) if a%2 or b%2)
def square_units(m): return {mod(mul(w,w),m) for w in units(m)}
ABar=(-27,10)
BBar=(-55,20)
T=(-109,40)
assert scale(8,ABar)==(-216,80) and scale(4,BBar)==(-220,80)
assert scale(4,T)==(-436,160)
sq8=square_units(8)
rational_times_square={mod(scale(a,w),8) for w in sq8 for a in (1,3,5,7)}
assert mod(ABar,8) not in rational_times_square
assert mod(BBar,8) not in rational_times_square

for d,klist in ((110,(-3,-1,1)),(11,(-2,0,2))):
    surviving={}
    for k in klist:
        a=3+k; b=2-k; d0=d//(2 if d%2==0 else 1)
        mn=min(a,b,2)
        found=set()
        for v in square_units(32):
            th=mod(scale(d0,v),32)
            r=mod(sub(sub(scale(2**(2-mn),T),scale(2**(a-mn),mul(ABar,th))),
                      scale(2**(b-mn),mul(BBar,inv(th,32)))),32)
            if r[1]%8==0: found.add(r[0])
        surviving[k]=found
    if d==110: assert not any(surviving.values())
    else:
        assert surviving[-2]==surviving[2]==set()
        assert {u%8 for u in surviving[0]}=={2,6}
        assert all(u%4==2 for u in surviving[0])
    print(d,surviving)

# For the unique unit quadratic root, test all even c residue classes mod 8.
for c in (0,2,4,6):
    roots=[t for t in units(8) if mod(sub(sub(scale(2,mul(ABar,mul(t,t))),
                    mul(sub(T,(c,0)),t)),scale(-1,BBar)),8)==(0,0)]
    assert len(roots)==1
    assert (mod(scale(pow(11,-1,8),roots[0]),8) in sq8)==(c in (2,6))
print("unique lifted unit obeys the required squareclass exactly at c=2 mod 4")
for M in (0,1,2,7,11):
    A=10*(M*M+1); B=45-44*M*M
    assert 11*A*A+B*B-4400*M*M==3036*M**4-6160*M*M+3125
print("quartic line/ellipse resultant coefficient check passed")
