# Fifth-power projection saves the explicit fixed-order modulus

Write W=3+sqrt(10), E=W², B=E^5. For any good Gaussian-inert prime r whose exact B-order m has v2(m)>=3, the physical torus cannot be split because r=3 mod 4. In the nonsplit torus W^(r+1)=-1, so the 2-part of ord(E) equals that of r+1; fifth powers preserve it. Thus r=-1 mod 8, (2/r)=1 and (5/r)=-1, which imply r is 2 or 3 modulo 5 and 5 does not divide r+1. Hence ord(E)=ord(B). For 5 not dividing m, the centered identity R_m(E^5+E^-5)=R_m(38) R_(5m)(38) then permits using only R_m(38) at those original eligible primes.

At m=1884632 the small modulus is x(E^471158)x(E²)/(x(E^12734)x(E^74)), using the standard primitive axis cancellation with the even physical coordinate factors. Its width is 2,404,940 bits. The original normalized root gcd is one. The separate literal order-6368 control packed with it returns gcd 6367, decoding to (1,6367) and preserving the exact ordinate depth two versus bare depth one. The actual prime 59 with orders 20 and 4 for E and B is a counterexample to unrestricted low-rank use. No statement about all primes, all residual orders or rational w1 is made.

Build and replay: `c++ -O3 -std=c++17 verify.cpp -lgmpxx -lgmp -o verify && ./verify`. It enforces the actual 64 MiB process address-space limit. Original phase arithmetic and frozen base are unchanged.
