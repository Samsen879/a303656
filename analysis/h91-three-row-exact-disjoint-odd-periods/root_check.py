"""Independent exact joint count by conditioning on the shared P digit."""
from fractions import Fraction as F
from runpy import run_path
s=run_path('h91_disjoint_odd_t_periods.py')
P,Q,L=10079,161263,1523
for h in (1,2,3):
    odd_after_first=sum((1-F(1,P))*F(1,P**(e-2)) for e in range(3,2*h,2))
    odd_Q=sum((1-F(1,Q))*F(1,Q**(e-1)) for e in range(1,2*h,2))
    odd_L=F(2,761)*sum((1-F(1,L))*F(1,L**(e-1)) for e in range(1,2*h,2))
    survive=F(0)
    for a in range(P):
        from_P=F(2,5039)
        if a in (7390,1279):
            from_P=F(1,5039)*(1+odd_after_first)
        from_Q=odd_Q if a in (3013,5656) else F(0)
        survive+=(1-from_P)*(1-from_Q)*(1-odd_L)
    exact=1-survive/P
    assert exact==sum(s['shares'](h))
    M=5039*761*(P*Q*L)**(2*h-1)
    assert (exact*M).denominator==1
    if h==2:
        assert exact*M==187304374479063790724300380057722243364408
print('PASS: exact shared-digit conditional count at caps 1, 3 and 5')
