#!/usr/bin/env python3
"""Actual small-index injectivity controls and exact universal constants."""
assert 251*11**2+200**2+2*200+1 == 70772 < 2**17
assert 2*(26-6) > 1+34
x,z=1,0
for n in range(1,25):
    x,z=39480499*x+624241500*z,2496966*x+39480499*z
    assert x*x-250*z*z == 1
    m=1
    while (m+1)**8 <= 2**n: m+=1
    assert m**8<=2**n<(m+1)**8
    seen={}
    for a in range(-m,m+1):
        for b in range(-m,m+1):
            if not (a or b): continue
            v=(a*a+10*b*b)*x+100*a*b*z-a*a
            pair=min((a,b),(-a,-b))
            assert v not in seen or seen[v]==pair
            seen[v]=pair
    assert len(seen)==2*m*(m+1)
print('PASS exact coefficient mass and 24 actual-index injectivity controls')
