"""Independent all-residue and direct CRT count at the literal Pell origin."""
from fractions import Fraction as F
from runpy import run_path
c=run_path('h91_joint_5_11_adic_pruning.py')
s=run_path('h91_first_joint_odd_veto.py')
E,S=s['E'],s['S']
for q,n in ((11,1),(121,2),(1331,3),(14641,4)):
    Z=s['pell'](E+2*S,q)[1]
    vals={(11*r*r+4*(50*Z*Z+9)*r-16)%q for r in range(q)}
    assert len(vals)==q
for t in (0,2,43494):
    z=s['pell'](E+S*t,5**10*11**10)[1]
    for j0 in (0,201,1928):
        for N in (1,11,25,121,125,626,1500):
            ok11=ok=0
            for j in range(j0,j0+N):
                v=11*(2+8*j)**2+4*(50*z*z+9)*(2+8*j)-16
                a,b=v,v
                e=f=0
                while a%5==0:
                    a//=5
                    e+=1
                while b%11==0:
                    b//=11
                    f+=1
                assert max(e,f)<10
                K=(f%2==0 and b%11 in (1,3,4,5,9))
                ok11+=K
                ok+=K and e%2==0 and a%5 in (1,4)
            l,u,error=c['count_joint'](z,j0,j0+N-1)
            assert l<=ok<=u and u-l<=3
            assert abs(ok-F(1397*N,3600))<=error
            depth,_=c['depth_limit'](11,1,N)
            assert abs(ok11-F(11*N,24))<=5*(1+depth//2)+1
            if (t,j0,N)==(0,201,1500):
                assert l==u==ok==579
print('PASS: exhaustive 11^1 through 11^4 bijections and 63 literal-orbit two-prime windows')
