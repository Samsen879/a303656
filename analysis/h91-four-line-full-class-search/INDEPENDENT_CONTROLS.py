"""Independent brute-force check for varied small whole-class inputs."""
from math import gcd, isqrt
from pathlib import Path
from random import Random
from runpy import run_path
scan=run_path(str(Path(__file__).with_name("check.py")))["full_class"]
gen=Random(8015758)
tested=0
for _ in range(240):
    A=gen.randrange(15,1500)
    J=gen.randrange(1,49)
    a,b=gen.choice([(6,1),(10,3),(46,3),(64,15),(15,4)])
    K=a*a-11*b*b
    if K<=0 or gcd(a,K)!=1 or A*K<33:
        continue
    X0,Y0=gen.randrange(-500,501),gen.randrange(-500,501)
    # Iterate original allowed Y coordinates, and test the full inverse
    # matrix rather than the continued-fraction implementation's slope.
    expected=set()
    ymax=isqrt(9*A*A-4)
    for Y in range(-ymax+(Y0+ymax)%J,ymax+1,J):
        N=A*A+44+11*Y*Y
        X=isqrt(N)
        if X*X!=N or not A<X<=10*A:
            continue
        h,k=X-X0,Y-Y0
        if (a*h-11*b*k)%(J*K)==0 and (-b*h+a*k)%(J*K)==0:
            expected.add((X,Y))
    assert scan(A,J,X0,Y0,a,b)[0]==expected
    tested+=1
assert tested==238
print("PASS: fixed-seed independent direct inverse-matrix comparisons:",tested)
