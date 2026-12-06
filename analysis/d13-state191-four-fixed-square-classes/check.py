from pathlib import Path
from runpy import run_path
globals().update({k:v for k,v in run_path(str(Path(__file__).with_name("base_controls.py"))).items() if not k.startswith("__")})
a, b = g*Q, 13*H*E
assert gcd(a,b) == 1
for ell, ratio, residues, signs in [
    (37, 17, (6,6), (-1,-1)),
    (292021, 202116, (110050,166475), (1,-1)),
]:
    assert a*pow(b,-1,ell)%ell == ratio
    assert ratio not in (0,1,ell-1)
    assert tuple(x%ell for x in delta) == residues
    assert tuple(leg(x,ell) for x in delta) == signs

for p,q,lp,lq,r in [
    (296767052641,2077478551297,3615583,545483,20),
    (296798538529,2077937115841,6026611,4219333,17),
]:
    u = p*q
    assert 616035366399731492266849 <= u <= 629284043240904691815553
    assert u%279072 == 131329 and E*u%32 == 1
    assert (q+1)%(2*lp) and (p+1)%(2*lq)
    odd_minus = (u-1)//((u-1) & (1-u))
    assert all(test(x,D) == 1 for D in ((u+1)//2,odd_minus) for x in delta)
    assert u%37 == r and (a-b*u)*(a+b*u)%37 == 0
print("PASS: both original nonreuse orientations pass older Jacobi gates but violate distinct mod-37 classes")
