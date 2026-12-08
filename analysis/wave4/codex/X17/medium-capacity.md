# CORE-X17 · Medium-prime capacity on the full physical menu

Public input: [#3846](https://github.com/Samsen879/a303656/pull/3846), merged into wave4/integration.

Fix an integer n>2 and a real P>2. Let S be the set of distinct legal shifts
3^c+5^d<n. An inert prime p witnesses s if v_p(n-s) is odd, and d_p counts all
its witnesses in S at this same n. A zero residual would already represent n
and may be checked separately.

Let A be any subset of S strictly below 2+2P. Choose one actual witness
p_s>=P per s in A, with p_s congruent to 3 mod 4. Write e=1 for odd n and e=2
for even n. Define

    B = S intersect [2+2P, n-eP],
    R_t = odd part of n-t,
    C = sum over t in B of floor(log(R_t)/log(P)).

Then

    sum over s in A of (d_(p_s)-1) log(p_s) <= sum over t in B of log(R_t),
    sum over s in A of (d_(p_s)-1) <= C.

In particular, for any integer r>=2, at least |A|-floor(C/(r-1)) distinct
chosen primes have degree <r. The prime product of all chosen witnesses is
at least P^|A|.

Proof. Distinct s in A have even nonzero difference strictly below 2P. If
they shared a p>=P, their difference would be a nonzero multiple of 2p.
For the same reason every other witness shift t for p_s is at least 2+2P.
Since p_s divides n-t and n-t has the parity of n, n-t>=eP. Thus every
partner lies in B. At each t, the product of the distinct assigned anchor
primes that actually witness t divides R_t, giving both sums on counting
the incidences. The count of primes of degree >=r follows immediately.
Actual odd valuation is used to define both anchor and partner incidence.

## Mixed-cover exclusion

Fix 0<alpha<1, P=n^alpha, H=(log n)^2/(log 3 log 5), and K=ceil(1/alpha)-1.
Suppose a full cover uses only 3, 7, 11 and inert p>=P. Take A to consist of
the shifts below 2+2P whose residuals are coprime to 3*7*11. Uniformly in n,

    |A| >= (11/30) alpha^2 H - O_alpha(log n log log n),
    C <= K(1-alpha^2) H + O_alpha(log n).

For the first bound, use 3^c<P/2 and 5^d<P/2. Discard rows with
c<=1+log_3(log_5 n). If two remaining labels collide, with c<c' and d>d',
then c=v_3(5^(d-d')-1). It is zero for odd d-d'. For even d-d'=2m it
equals 1+v_3(m) by the geometric-sum factorization for exponents prime to
3 and the binomial expansion for cubing. This contradicts the row cutoff.
For c>=1, divisibility by 3, 7 and 11 is periodic in (c,d) modulo 30;
the orders needed for 7 divide 6, and those for 11 divide 5. The exhaustive
finite calculation below checks every n mod (3*7*11) and gives a minimum of
330 surviving labels per full 30-by-30 tile. The tile boundaries lose
O(log n) labels and the discarded rows O(log n log log n).

For the second bound, R_t<n and P=n^alpha give capacity at most K per
partner. The full exponent rectangle 3^c<n, 5^d<n has H+O(log n)
labels, of which alpha^2 H+O(log n) lie in the inner rectangle
3^c<P/2, 5^d<P/2 and cannot give partners. Counting labels bounds
the number of distinct partners from above.

Consequently every such cover has at least

    [(11/30) alpha^2 - K(1-alpha^2)/(r-1)] H
        - O_(alpha,r)(log n log log n)

distinct medium-or-larger witnesses of degree <r. At alpha=49/100 and
r=19 the coefficient is 1081/300000 > 0. In particular any fixed
allowance eta H with eta below that coefficient is impossible for all
sufficiently large n. This threshold uses the full physical degree,
including any partners outside the low rectangle. Independently the
logarithm of the product of the distinct medium-or-larger witnesses in
the cover is at least
(11/30) alpha^3 H log n - O_alpha((log n)^2 log log n).

## Replay and control

Run the JavaScript below. It checks the residue tile and one actual overlap:
at n=109 the distinct anchors 4 and 10 share partner 32 via primes 7 and 11.
Both primes have degree exactly two. This target is represented by
109=1^2+10^2+3^1+5^1.

```javascript
const check = (condition) => { if (!condition) throw Error("check failed"); };
function power(a, k, p) {
  let x = 1;
  while (k--) x = x * a % p;
  return x;
}
const rows = [];
for (let c = 0; c < 30; c++) {
  for (let d = 0; d < 30; d++) {
    rows.push([power(5, d, 3),
      (power(3, c, 7) + power(5, d, 7)) % 7,
      (power(3, c, 11) + power(5, d, 11)) % 11]);
  }
}
let least = 900;
for (let a = 0; a < 3; a++) {
  for (let b = 0; b < 7; b++) {
    for (let c = 0; c < 11; c++) {
      least = Math.min(least, rows.filter(([x, y, z]) =>
        x !== a && y !== b && z !== c).length);
    }
  }
}
check(least === 330);

const n = 109;
const shifts = new Set();
for (let a = 1; a < n; a *= 3) {
  for (let b = 1; a + b < n; b *= 5) shifts.add(a + b);
}
function oddValuation(m, p) {
  let odd = false;
  while (m % p === 0) {
    m /= p;
    odd = !odd;
  }
  return odd;
}
for (const [p, anchor] of [[7, 4], [11, 10]]) {
  const hits = [...shifts].filter(s => oddValuation(n - s, p));
  check(hits.length === 2 && hits.includes(anchor) && hits.includes(32));
}
check(n === 1 + 100 + 3 + 5);
```

The result constrains this class of full-menu covers. Arbitrary small-prime
witnesses and unrestricted low-degree medium witnesses remain possible under
these bounds. A303656 remains open.
