# A finite certificate for infinite dyadic Gaussian-orbit STOP

Let m>1 be odd and alpha a Gaussian integer with gcd(m,N(alpha))=1. Write alpha^(2^j)=A_j+i B_j modulo m and J=bit_length(m). If gcd(m,B_J)=1 then for every j>=0 both gcd(m,A_j) and gcd(m,B_j) are one. Thus a test at the single exact cutoff certifies all steps, not just an unsuccessful finite search.

For each prime p|m, alpha and its conjugate are invertible in the quadratic F_p-algebra. The ratio u=alpha/conjugate(alpha) has norm one, in a group of size p−1 if split and p+1 if inert. Vanishing of B_j modulo p means u^(2^j)=1; vanishing of A_j means u^(2^j)=-1. Either makes its order a power of two, with size at most p+1<=m+1<=2^J. Therefore B_J would already vanish modulo that p. No factorization of m is needed to certify the endpoint gcd. The corresponding projective Newton division is safe at every step in these certified cases, because the two coordinates and 2 remain units.

## Exact fixed trials on the original rank-seven number

The source builds the original number C=(3^540+5^270+7986363−3^113−5^200)/(441*39929), reconstructs the first verified primitive three-square witness and a fixed denominator-5 neighbor, and also reconstructs the two denominator-3 reflected witnesses. In the fixed axis rule alpha=-v1+i*v3, all four end at gcd(C,B_832)=1. Canonical endpoint hashes (least nonnegative coordinates, comma delimiter, no newline):
```
541094daf37e7e48448d00a0c46ea07434b807d661e3a36bfd188af993d89928
30b109a76d3f6cda184136c826fd7820e7dd1a25cf0227c51cfef79841faabc0
b11a2703b25e977393d34e4c9207f5976bc708f99cfa0e9a3a5d5ac16e2feb85
e695b4370fd2c94a5df8c5b5c50da062e3a4c85ba738e901d1f44ab8da0b89ed
```
This does not close all choices of phase axis or choice of neighbor. On m=209 the same rule on (-3,14,2) is certified STOP, while on the reflected (7,4,12) it gives the nontrivial inert factor 19. The underlying target norm status remains different from an orbit-specific STOP. For original C no two-square witness or strict negative factor is obtained, so rank seven remains UNKNOWN.

Run `python3 verify.py` with assertions enabled.
