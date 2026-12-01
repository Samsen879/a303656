from check import native_u, phi3, aur, quotient
from math import prod
a = 2*3**21088*956353*18445783*prod(map(phi3,(3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,612,646,684,969,1368,1836,2052,2907,3672,7752,8721,23256)))
a *= prod(aur(n,s) for n,s in ((918,1),(1026,-1),(5814,-1),(17442,1)))
d = quotient(23676985187207678801*prod(map(phi3,(272,304,816,2448,2736,8208,139536))),1155979998277555969873265235621575441)
B,C=3**92378,3**22610
b,e=quotient(B-C,2*a),quotient(B+C,2*d)
U=native_u()
R=quotient(b*b+d*d-a*a-e*e,2)
minus,plus=b*e-a*d,b*e+a*d
assert minus<0 and (R%101,minus%101,plus%101)==(77,18,97)
assert (U%64,U%3)==(27,2)
assert U**2==R**2+minus**2+3**184756==R**2+plus**2+3**45220
assert U**2!=R**2+minus**2+3**45220
assert all((pow(U,2,p)-pow(3,j,p))%p for p in (7,11,19,23,31,101399)
           for j in (20748,45220,13260,184756,15708,20020,12540))
print("PASS: literal signed norms, heads and all 42 inert reads")
