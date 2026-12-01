#!/usr/bin/env python3
"""Exact constants and actual near-boundary controls for the strengthened family."""
from math import isqrt

assert 1100**2 == 1210000 < 2**21
assert 100**2 < 2**14
assert 251*11**2+200**2+2*200+1 == 70772 < 2**17
assert 152//2 <= 152-21
assert 2**10 > 10**3
E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
assert 4*10**229 < E-21
x,z=1,0
plus=minus=new_range=0
for n in range(1,177):
    x,z=39480499*x+624241500*z,2496966*x+39480499*z
    if n<152 or n%2: continue
    assert x*x-250*z*z==1
    W=100*z**4+36*z*z+5
    m=isqrt(isqrt(1<<(n-21)))
    assert m**4<=1<<(n-21)<(m+1)**4
    pairs=[(1,0),(0,m),(m,m),(m,-m),(m,m-1),(m,-isqrt(m*m//10))]
    values=set()
    for a,b in pairs:
        M=max(abs(a),abs(b));r=a*a+10*b*b;w=100*a*b
        assert M**4<=1<<(n-21)
        assert 1210000*M**4<1<<n
        assert 250*r*r-w*w==250*(a*a-10*b*b)**2>0
        if M**8>1<<n: new_range+=1
        R=r*x+w*z+2-a*a
        assert 0<R<z*z and R%10==2
        assert 9*R*R<=50*W-16 and R not in values
        values.add(R)
        F=11*R*R+(200*z*z+36)*R-16
        assert F>0 and F%100==0
        q=isqrt(F); assert q*q<F<(q+1)*(q+1)
        plus+=1
        if n%12==0:
            assert z%11==0
            Rm=200*z*z//11+r*x+w*z+8-a*a
            assert 200*z*z<11*Rm and Rm<19*z*z and Rm%10==8
            assert 9*Rm*Rm<=50*W-16
            Fm=11*Rm*Rm-(200*z*z+36)*Rm-16
            assert Fm>0 and Fm%100==0
            q=isqrt(Fm); assert q*q<Fm<(q+1)*(q+1)
            minus+=1
assert new_range>0 and plus==78 and minus==12
print('PASS strengthened range:',plus,'actual plus;',minus,'actual minus;',new_range,'outside old M^8 range')
