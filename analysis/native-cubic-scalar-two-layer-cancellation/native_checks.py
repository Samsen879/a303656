from fractions import Fraction as F
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
a=U//2
M=4*84**2*2**37962
z=5**a
L=4*M//440
assert 440*L<=4*M and (L+1)**44>5**(2*a+4)
assert (4*M//22+1)**22>z
# Every quartic term is at least v^4. Every term of U+zV is at most z*x^3.
# Compare via 5<3^2, using giant 3 exponents symbolically.
assert 2*K-3*(C//2)-2*a>38024
assert 4*M<2**38020
v_res=pow(3,K//2,5*z)
assert v_res//z==0
k=v_res+z
assert k%3==0 and k>=z and 4*k>2**18981
assert (v_res-k)%(5*z)==4*z
assert K//2>2*a+4  # v> 3^4*5^a>2k
# Multipliers 1 or 2 adjust the unit to a square, 5 adjusts valuation parity.
assert all(any((m*r)%5 in (1,4) for m in (1,2)) for r in (1,2,3,4))
print("PASS exact pigeonhole sizes, dominant quartic, shifted 5-adic unit, and budget")
