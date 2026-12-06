# Exclude the first 100 million protected Pell displacement residues

On the exact rephased #1260 progression, use E = 256670809 + 1370627844 j. The independently rebuilt Pell unit makes t modulo each of the 31 primes constant over the entire progression (for the 30 inert primes the fourth-power step is the identity even modulo p²). For inert p, primitiveness excludes E = 0 modulo p. For every p, the exact +4/+9 discriminant requires 4E(t+4) − (1−5E)^2 to be a square, including zero. A four-prime CRT wheel then checks every integer 0 ≤ j < 100,000,000. The final candidate j=79060463 fails at p=4259 with nonsquare discriminant 1386. Thus E ≥ 137062784656670809 on this progression. This is a finite exclusion, not proof of nonexistence at unbounded displacement.

Run without disabling assertions:

```sh
python3 -I -S -B residues.py > residues.tsv
g++ -std=c++17 -O2 -Wall -Wextra -Werror sieve.cpp -o sieve
./sieve < residues.tsv
```

Uses the exact criterion and rephase in #1260 and strengthens the finite lower bound in #1262. The protected 47-row parent is preserved but no additional positive is claimed.
