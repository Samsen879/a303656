# H91: top scalar closure on the recovered divisor lattice

On the literal frozen H91 input, set m=44,359,425 = 3²·5²·11·17,923. The exact scalar 10,000 lies in J_m, hence H_m=1. By the native divisor transport this closes the 36 divisors of m, including 1. It does not certify the entire B or produce the tenth frozen integer.

The original E and S give gcd 600836544 and the inverse residue c=800287. The already certified sector factors are carried from [#2366](https://github.com/Samsen879/a303656/pull/2366), [#2371](https://github.com/Samsen879/a303656/pull/2371), and [#2375](https://github.com/Samsen879/a303656/pull/2375). The four remaining sectors 225, 2475, 4032675, 44359425 are evaluated using Ψ_d(T)=Ψ_(d/15)(D_15(T)). The top has content C=266156551, with N(f2) congruent to 122274037 modulo C and 35041484*C−76275559*122274037=1. After content removal the cyclic primitive quotient has modulus 167629590 bits, and the second-trace residue is coprime to that modulus. Thus all four new sectors supply scalar 1 by exact unit certificates.

The sector identities multiply to give 25 in (L_m,f2). Its square with the first-trace norm 50000 gives M=31250000 in J_m. Exactly N(f2)=19140000+QM, and −373*M+609*19140000=10000. Consequently 10000=(-373−609Q)M+609*conj(f2)*f2. The previously replayed nine positive, 47 negative, and e=73 controls are unchanged.

Independent root replay of the four new sectors:
```sh
g++ -std=c++17 -O3 verify.cpp -lgmpxx -lgmp -o verify
./verify
```
The largest exact extended-gcd may take several minutes. The preceding PRs replay the inherited sectors and native controls.
