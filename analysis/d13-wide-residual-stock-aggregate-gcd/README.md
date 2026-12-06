# Native D=13: one residual-stock gcd closes four physical spans

Scope: the fixed (K=22610), (B=3^{92378}), (C=3^K) stock in the original D=13 orientations, on the single interval specified below. This is a finite exclusion of indices, not a third witness, a general D=13 exclusion, or a wall-time comparison. Frozen baseline: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. For the original seven-row contract see #1912; for the separate two-interval exact-limb reconstruction see #2444.

With (A=(B-C)/2), (S=(B+C)/2), the frozen limb stock is (Q=169AS). Let (V=⌊√{2B^2+25}⌋), (r_{max}=⌊√{169(V^2-B^2)}⌋), and (m=2·3^{K+1}). The closed interval for the unsigned physical difference is
```text
[a,b]=[⌊5r_{max}/8⌋+173, ⌊5r_{max}/8⌋+173+262144m-1].
```
For a chosen limb (z), a companion limb is (Q/z). The function (z-Q/z) is strictly increasing on the positive reals. For its actual signed interval ([t,u]), the lower and upper real cuts are ((t+√{t^2+4Q})/2) and ((u+√{u^2+4Q})/2). The replay checks the integer floor inequalities explicitly at each endpoint, before enforcing the stride.

The native head constraints put the high-ternary limb on a multiple of (3^{K+1}); both limbs are even. The original D=13 orientation puts (13^3) on (X), so the stride of the selected high-ternary limb is (T=m) on (Y) and (T=2197m) on (X). The resulting sign-specific arithmetic spans are enumerated before any additional parity, prime-power, or seven-row projection mask. In particular the exclusion does not rely on those masks or an approximation to the end rows.

## Reusable residual-stock lemma

Let (Q,W>0) be integers with (W | Q), and consider any collection of normalized index spans ([L_i,U_i]) and strides (T_i | W). Define (R=Q/W), (P=∏ᵢ ∏_{L_i ≤ j ≤ U_i} j), and (G=gcd(R,P)). If an index (j) in span (i) satisfies (T_i j | Q), then (j | P) and (j | (W/T_i)R). For every prime (p),
```text
v_p(j) ≤ min(v_p(P),v_p(W/T_i)+v_p(R))
       ≤ v_p(W/T_i)+min(v_p(P),v_p(R)).
```
Thus (j | (W/T_i)G); the strict size test (L_i>(W/T_i)G) excludes the entire span. The argument does not require pairwise disjoint spans. It does require the candidate strides and the actual integer endpoints.

Choose (W=16·3^{2K}·2197). The single gcd is 882 bits. The exact inequalities checked by both block sizes are:

| Physical sign | High-ternary limb | Span size | Lower endpoint bits | Upper cap bits |
|---|---|---:|---:|---:|
| Negative | Y | 200,540 | 110,581 | 36,731 |
| Negative | X | 28 | 110,568 | 36,720 |
| Positive | Y | 61,604 | 110,579 | 36,731 |
| Positive | X | 92 | 110,570 | 36,720 |

There are 262,264 branch-labelled indices. The exact gcd's lowercase hexadecimal ASCII, with no prefix or newline, has SHA-256 `8812c745369e290c20f91b73a2a681fb8aca2967abd9fd16ddd210fa54dd3f5e`. In the small control (R=15), indices 6 through 10 produce (G=15), although none divides (R); an aggregate gcd alone does not locate a divisor or prove rejection when the size check fails.

## Replay

Run with Python 3.10+, C++17 and GMP development headers:
```sh
c++ -O2 -std=c++17 aggregate.cpp -lgmpxx -lgmp -o ./aggregate
python3 -I -B verify.py ./aggregate 32
python3 -I -B verify.py ./aggregate 16
```
The C++ replay computes the product modulo (R), without materializing (P). For block size (s), the product of the (s) consecutive factors of each block is a degree-(s) integral polynomial in the block index. Seed its forward differences from (s+1) direct evaluations, advance them by additions modulo (R), and handle each short tail directly. No modular inversions or assumptions of a prime modulus are used. The verifier includes direct small product tests, physical-cuts checks, and the four exact strict inequalities.
