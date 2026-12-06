# A new hidden odd factor and a finite residual sign test

Use the original H91 locked integer cofactor V of the [pinned #3415 branch](https://github.com/Samsen879/a303656/tree/7e481f75259e10c43f73bcfa0ba99e433a489769/analysis/h91-two-quadratic-subfields-signed-norm), with K=Q(√10), L=K(√11), C=10079·1439·90227, and V=W/(1621C²). Its literal positivity, denominator, orientation and bounded original reconstruction are inherited. This note uses the factor 28411 directly, not a complete L/K norm witness.

At the genuine locked address u=1075, p=28411 is prime, p≡3 (mod 4), q=1621C² is a p-unit and V≡p·15040 (mod p²). Both (10/p) and (11/p) equal −1. Thus the original integer two-square test fails at this address. In contrast p=261²−110·19² is itself a K-relative norm of 261+19√110. Removing p changes neither membership nor nonmembership in the relative norm group. This does not decide the status of the entire V.

## Exact conditional residue diagnostic

The locked Pell step is the identity modulo 40 and its initial cofactor is 1 modulo 40, so V≡1 (mod 40) all along that lock. Every prime p of V is prime to 110 and satisfies (−11/p)=1, since V divides W and 25W=A²+44. In particular (11/p)=(−1/p). For any positive remainder R after removing known full prime powers, count odd-depth primes with the respective (10/p),(11/p) characters (−,−),(+,−),(−,+), denoting the resulting parities h,v,b. Multiplying characters over the actual factorization yields (−1/R)=(−1)^(v+h), (10/R)=(−1)^(b+h). No residues from an uncertain factorization are used.

At u=1075, removing the exact p^1 gives R≡11 (mod 40), so both characters are −1. Hence either h is odd, or h is even and v,b are both odd. A complete K-norm witness would force each prime of type (+,−) to have even depth: it splits in K and is inert in L/K at either place. Removing p of type (−,−) cannot affect v. That would force h odd, but this antecedent is not established for this V.

## Native parity control

The alternate genuine index is 1075+(7103·2699·5399)·20424=2113970042289547. Both indices give V≡1 mod 40 and V≡4415948 mod 5399². They share the 7103 phase. On the second index the exact result is V≡p²·11295 mod p³, hence depth 2 rather than 1. These common reads cannot determine the parity of this individual hidden factor. No whole-cofactor assertion about the second index follows.

Run `python3 -I -B verify.py PATH_TO_3415_DIRECTORY`, using the exact two Python files from the pinned #3415 directory. The replay independently computes unit-modulus division, both exact depths, the original nine/47 gates and e73 controls. This is a frozen obstruction and a conditional residual diagnostic, not a new H91 witness.
