# Frozen inputs and public analytic references

Repository: https://github.com/Samsen879/a303656

| Project input | Immutable commit |
|---|---|
| #1529 main score certificate | dde725a74d7c85258f0a086ea28888298dd135af |
| #1629 original finite gate | f1834f55f37f11fee90d809ce113af5555fb6618 |
| #1592 slice totals | 27496280c675f3af9ed72a1aeb078505c6a8a8a2 |
| #1548 shifted-convolution proof audit | 635fd6d6e473fec8aa9da730e89c61599eefafb4 |
| #1491 selector/projection adapter | 8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c |
| #1488 three-row channel adapter | 52a45c62a70c9ea889cac0c9e3dbee2237d4671d |
| #367 original selector | 71d8af2349acfc9cd77a1e15d98aafa6a711441b |
| #327 continuation variance | 1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b |
| #1177 convex inverse slack | d287b230ec84ce2b5ee4de55316ba8538bb95ec4 |
| #208 Gaussian primitive normalization | 44bbb5b97bad5ff75649cb48895be9ed92d0f390 |
| #212 original integer zero-event bridge | 6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60 |
| #197 actual Gaussian correlation | 9fdecea0dffc32192dba31318407beedea1d32eb |
| #376 whole-modulus reciprocal orders | df3852b31db99d9a601c8759fdbfc0919dbe5885 |

The first two fixed artifacts are accessible at
https://github.com/Samsen879/a303656/tree/dde725a74d7c85258f0a086ea28888298dd135af
and
https://github.com/Samsen879/a303656/tree/f1834f55f37f11fee90d809ce113af5555fb6618 .

Critical numerical input hashes:

```text
frozen 216 slice totals
7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8

independently reconstructed even-phase physical winner counts
4ec7472d1fb1a4a4cb372cbe19f2f136abaf8258840d115275a862baa2823b13

original physical winner histogram serialization
265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0

original pr1491_pair379.py
b6e962a09ca4ade407022366be640a65e44b8389d91897cacb584745e9324382
```

## Public primary sources

1. J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some
   functions of prime numbers*, Illinois Journal of Mathematics6 (1962),64–94.
   DOI: https://doi.org/10.1215/ijm/1255631807 .
   Theorem9: theta(x)<1.01624x; Theorem10 table: theta(x)>.980x forx>=7481;
   Theorem12: psi(x)<1.03883x; Theorem15: the n/phi(n) bound with2.50637
   covers the exceptional n=223092870. The uniform prime-counting bound
   pi(x)<1.25506x/logx is weakened to63/50 in this research.
   Original-paper scan used for independent visual verification:
   https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf .

2. Fernando Chamizo, *The Additive Problem for the Number of Representations
   as a Sum of Two Squares*, Mediterranean Journal of Mathematics19,44 (2022).
   https://link.springer.com/article/10.1007/s00009-021-01959-3 .
   The actual shifted-convolution main term and the Hecke normalization are
   publicly documented there. The enormous explicit remainder constant
   required here is the separate frozen project proof in #1548; it is not
   presented as a numerical constant stated by Chamizo's published theorem.

3. A. Grigor'yan and M. Noguchi, *The Heat Kernel on Hyperbolic Space*,
   author-hosted paper: https://www.math.uni-bielefeld.de/~grigor/nog.pdf .
   This is part of the inherited #1548 heat-kernel audit, not a newly
   asserted finite exception theorem.

The new convex refunds, complete prime-packing tail, whole-period L2
identity, Gaussian split-product argument and profile-weighted lattice
endpoint are proved in this package. They are not attributed to those
papers or represented as already published theorems.
