from math import isqrt
from runpy import run_path
from sys import argv
f=run_path(argv[1])
pell,E,S,BASE=(f[x] for x in ('pell','E','S','BASE'))
assert E>0 and S>0
assert BASE[0]==39480499 and BASE[1]==2496966
assert 356*550**2==107690000
assert 86250*550**2==26090625000
assert 16292340*550**2==4928432850000
c=178
assert 3*c*c-2-8800==86250
assert -(6*c-4*c**3+17600*c+2*c*8800)==16292340
assert 4*c**2==126736
def T(k):
    assert k>=0
    return 2*pell(2*k)[0] if k else 1
Q=10**500
for n,ell in ((1,1),(2,2),(2,3),(3,4),(4,5),(4,6),(5,7),(6,9)):
    a,b=pell(n)[0]**2+44,pell(n+ell)[0]**2+44
    u,v=a*a+1100,b*b+1100
    g0=1100**2*250*pell(2*ell)[1]**2-b*b*u-a*a*v
    i=107690000*(T(2*ell-n)-T(ell-n))-26090625000*T(2*ell-2*n)
    if 2*ell==3*n:
        i+=4928432850000
    w=isqrt(u*v*Q*Q)
    lo=(g0-i)*Q+2*a*b*w
    hi=lo+2*a*b
    assert 0<lo<hi<Q
    print(n,ell,'strict unit gap')
