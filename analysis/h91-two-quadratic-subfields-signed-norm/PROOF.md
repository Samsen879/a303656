# H91 two-subfield norm check

Run `sha256sum -c SHA256SUMS` and `python3 -I -B h91_two_subfield_norm_check.py` after extraction. Both Python files are exact copies of the previously checked sources. The included fixture supplies literal E,S and replays nine positive identities, 47 negative gates, and e=73. No third-party Python packages are needed.

## Scope and conditional equivalence

Use K=Q(sqrt(10)), L=K(sqrt(11)), n=E+S(T0+STEP*u), and Z the sqrt(250) coordinate of gamma^n, with the exact constants in the verifier, u>=0. Put A=50Z^2+9, W=(A^2+44)/25, C=10079*1439*90227, and V=W/(1621*C^2). The locked branch has exact W depths 2,2,2,1 at the four indicated factors, Z=8 mod 25, and V=9 mod 88. In particular V is a positive integer prime to 110. The 25 check is `pell(E+S*T0,25)[1]==8` and `pell(S*STEP,25)==(1,0)` in the included fixture's Pell arithmetic.

Assume an exact witness xi in L^* for N_(L/K)(xi)=V. Write xi=a+b sqrt(10)+c sqrt(11)+d sqrt(110), with rational coordinates. Rationality of its norm gives ab=11cd. If (a,c) is nonzero, write (b,d)=r(11c,a) and obtain xi=(a+c sqrt(11))(1+r sqrt(110)). Otherwise use sqrt(10)=sqrt(110)/sqrt(11) to split xi. Thus xi=alpha beta in the two rational quadratic subfields Q(sqrt(11)) and Q(sqrt(110)). Write B=N_(Q(sqrt(110))/Q)(beta), which may have a sign and denominator.

For p outside {2,5,11} inert in Q(sqrt(11)), the alpha norm has even p-depth, so v_p(V)=v_p(B) mod 2. If p splits in Q(sqrt(10)), it is inert in Q(sqrt(110)) and the beta norm also has even p-depth. At p dividing V, A^2=-44 mod p gives (11/p)=(-1/p). Therefore W is an integer sum of two squares iff v_p(B) is even at every odd p outside {5,11} with (10/p)=(11/p)=-1. This follows by the two-square theorem, since C^2 contributes only even depths and 1621 is prime and 1 mod 4. The test includes negative valuations of B. It does not require factoring V if B and its factorization are already supplied.

The exceptional primes contribute no hidden depth to this equivalence. V is a unit at 2,5,11; it is a local square at 2 and 11, and sqrt(11) belongs to Q_5. The two-square theorem itself imposes no 2-depth constraint. For the signed, bounded H91 conclusion the final arrow is the previously verified frozen Gaussian descent and six-allocation reconstruction. In precisely this branch it links the two-square condition to the totally positive cofactor x+y sqrt(11) with x*(-1)^y=3 mod 11 and to the original pair R,D. The pair has R>0, R=2 mod 8, D^2=11R^2+4AR-16, and (11R+2A)^2<=10000W. The orientation and positive-unit height reduction are part of that inherited arrow. Solubility of a rational conic or existence of xi alone supplies neither the sign nor the bounded integral pair. The norm split and parity equivalence above are elementary; the original signed/bounded iff is conditional on that reconstruction and on the specified locked branch.

Inherited source pins (not bundled):

- h91_oriented_relative_norm.py: 92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975
- h91_ideal_lattice_reconstruction.py: a97ba608ade071c9f18e520d83deeca0b00caa119b0f22335534a029d4c378b0
- h91_two_prime_unit_orbits.py: 589aa5ff370471057e96f5aadb6c5937a4f61aeaa69cbd8161cff5e49373cdc1

## Two exact controls

At original locked u=1191, V=10531*2608 mod 10531^2 and both characters at 10531 are -1. Hence the original signed integer norm fails. But 10531=321^2-110*29^2 is itself an L/K norm. This prime is invisible to L/K norm membership. Membership of this **entire frozen V** in N_(L/K)(L^*) remains undetermined.

For the same cofactor function G(T)/(10000*1621*C^2*T^4), where G=T^8+356T^6+49286T^4+356T^2+1, the Pell specialization T=gamma at index n=1 is a norm. An exact element is

```
(4464583862+655023809*sqrt(11)) * (295+17*sqrt(110)) * (179+9*sqrt(110))
/ (C*(4+sqrt(11))*(64+15*sqrt(11)))
```

Here 10000*T^4*W=G(T) by substituting Z=(T-1/T)/(10*sqrt(10)). The three numerator norms are 15212890966905281753, 5*11047 and 23131. Their product equals 5*W(Z_1), and the denominator norm is 5*1621*C^2. This is a specialization of the established nonnorm function. Index 1 is strictly outside E+S*t for t>=0 and W(Z_1)=1250 mod 1621. The value is a rational cofactor, outside the frozen signed integer domain, with no tenth witness asserted.

The included frozen fixture matches [#3208 at commit 4cc514239eb6b380e43dfa6002b7a944dd4e380d](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py) byte for byte (Git blob 62db55876adee42d0aeea6c4d6c241c918a733d0).
