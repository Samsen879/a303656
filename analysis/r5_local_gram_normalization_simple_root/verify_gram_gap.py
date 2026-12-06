#!/usr/bin/env python3
"""An entire old-IV 11^4 ball fails the Q_11 Gram norm gate.

At t=2/11, all four A-alpha_i have valuation -7. The same ball contains
the separately verified determinant solution modulo 11^10. This script
checks the low-layer arithmetic; the norm/Taylor proof is in GRAM_GAP.md.
Standard library only, no imported arithmetic or certificate data.
"""
p=11
b=[1,4483,2658,13896,12771,3025,1608,2420,9716,10783,4906,5687,
   13956,11561,5374,6443,13244,14278,851,2778,1,863,561,242]
k=[1740,1722,1688,1362]
Y=[k[i]*p**6+sum(b[6*i+j-1]*2**j*p**(6-j) for j in range(1,7))
   for i in range(4)]
assert all(y%p**2==0 and y%p**3 for y in Y)
# Directly from the actual label rows 0,1,3:
# 1512 A = 30 y0^2 - 31 y1^2 + y3^2 - 78840.
for alpha in (1,5,25,125):
    P=30*Y[0]**2-31*Y[1]**2+Y[3]**2-(78840+1512*alpha)*p**12
    assert P%p**6==3*p**5
assert pow(p-1,(p-1)//2,p)==p-1
print('PASS: every point in the displayed 11^4 ball has')
print('v_11(A(2/11)-alpha_i)=-7 for all four i; no Q_11(t) Gram frame.')
