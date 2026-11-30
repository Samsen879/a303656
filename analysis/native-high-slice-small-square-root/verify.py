from fractions import Fraction as Q

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
X,Yl,Yh,V,Z = Q(4*E,5),Q(9*E,8),Q(7*E,6),Q(19*K,24),Q(7*(U+W),6)
assert 3**12>2**19 and 3**2>2**3 and 3**5<2**8
assert 5**4>2**9 and 5**3<2**7
assert Q(K,2)-2+Yl-2*X-Z > 240122
assert min(4*V-Yh-2*X-Z, Yl+2*V-3*X-Z, 3*V-2*Yh-2*Z,
           Yl-X-2*Z, Yl+V-2*X-2*Z, 2*V-Yh-3*Z,
           Yl-X-3*Z, V-4*Z) > 130004
assert 0<K<K+U<E and (E-U-W)//2>21132 and 5*(U+W)<E

a,b,n = (E-K)//2,U//2,W//2
assert 5**5>3**7 and 5**3<3**5
assert Q(7*n,5)>2*a+4*b+81004 and Q(5*n,3)<3*a-4*b-81004
assert a>5*b and b>81004
print("PASS")

