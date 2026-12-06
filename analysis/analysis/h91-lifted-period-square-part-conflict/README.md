# Exclude a simultaneous square-part pair by lifted H91 period projections

**No fixed square part \(m\) divisible by \(1337571390013=65267\cdot20493839\) can occur anywhere on the frozen H91 orbit.** Each prime separately reaches exact valuation two. Their base divisibility phases also intersect. The obstruction appears at the second digit of \(65267\): whenever both primes divide the original \(W\), \(v_{65267}(W)=1\). Thus the four joint divisibility classes are also excluded from the \(+25\) two-square target, independently of the choice of \(m\).

### Where the incompatibility enters

Put \(p=65267\), \(q=20493839\). Exact discrete logarithms in the original doubled Pell orbit give the complete base root sets:

| Condition | Period in \(t\) | All residues |
|---|---:|---|
| \(p\mid W\) | \(32633\) | \(8118,\ 24010\) |
| \(q\mid W\) | \(10246919=157p\) | \(2925984,\ 4478217\) |

The periods are coprime, so all four base pairs are compatible by CRT. But within either base \(p\)-root, the divided carry modulo \(p^2\) is affine in the step count and has nonzero slope. Solving it gives the **complete** set of \(p^2\)-root projections modulo \(p\):
\[
 p^2\mid W\ \Longrightarrow\ t\bmod p\in\{43679,50618\}.
\]
Because the base \(q\)-period is divisible by \(p\), its roots already impose
\[
 q\mid W\ \Longrightarrow\ t\bmod p\in\{40061,54236\}.
\]
These sets are disjoint. The reusable test is to project each prime's required valuation phases to the gcd of their periods **after the relevant lifts**. Here the shared factor is absent at the base level and appears only after lifting \(p\).

Both primes have genuine local even-valuation controls. At \(t=1485919140\), \(W\equiv48059p^2\bmod p^3\). At \(t=146563283902348\), \(W\equiv13841146q^2\bmod q^3\). Neither control asserts simultaneous compatibility or a two-square positive.


### Replay

Run `python3 -I -B replay.py protected.py`. Complete native root lists and exact second-digit projections exclude a square part divisible by both 65267 and 20493839, although separate exact valuation-two controls exist. All four base joint classes have odd 65267 valuation. Protected 9/47/e73 replayed; no tenth.
