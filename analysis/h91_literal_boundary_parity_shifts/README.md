# Exact boundary sweep for literal frozen H91 parity

The nearest sign reversal for **literal parity** is at shift **\(-8{,}681{,}702\)**. Every integer shift from \(-8{,}681{,}701\) through \(10{,}000{,}000\) stays strictly below the frozen complete-period comparator. All windows have width \(665{,}920{,}626\), and the exact survivor counts over that certified range lie between **586,413,445 and 586,413,696**, with both bounds attained. [Pinned literal parity inputs](https://github.com/Samsen879/a303656/tree/49b636f4ecf29a4345a6c44a9f54ee54a5df1482/analysis/h91_literal_finite_parity) · [Pinned boundary method](https://github.com/Samsen879/a303656/tree/7726d2e0f7a9b1063236f0d68c1e50fb6ed82fcb/analysis/h91_frozen_signed_boundary_shifts)

The comparator scaled to the window width lies strictly between \(586413696\) and \(586413697\). Separate full-window sparse CRT checks give these exact controls:

| Shift | Inclusive window | Literal survivors | Sign relative to comparator |
|---:|---|---:|:---:|
| \(-8{,}681{,}701\) | \([-341586458,324334167]\) | 586,413,696 | − |
| \(-8{,}681{,}702\) | \([-341586459,324334166]\) | 586,413,697 | + |
| \(3{,}309{,}353\) | \([-329595404,336325221]\) | 586,413,445 | − |
| \(10{,}000{,}000\) | \([-322904757,343015868]\) | 586,413,520 | − |

At the reversal, the added index \(-341586459\) has no panel roots. At the removed index \(324334167\), the sole root is \(823\) at address \(42\bmod103\), and the literal modular value is \(434\cdot823\bmod823^2\). The removed index fails parity, so the count increases by exactly one.

### Higher lifts and the boundary proof

The replay resolves higher lifts throughout the padded envelope \([-342904757,343015868]\), which contains both boundary strips. There are **31 distinct depth-three sites and no depth-four hits**, so the unresolved count is **zero**. Four of those sites lie in the padded strips:

\[
(823,-338825050),\quad(823,328596033),\quad
(839,323792342),\quad(2203,324444950),
\]
where each pair is \((p,k)\). The sweep encountered three before the left reversal and none on the right.

Let \(P(k)\in\{0,1\}\) be literal survival across the panel. Then
\[
S(h+1)-S(h)=P(U+h+1)-P(L+h).
\]
A root class yields one arithmetic progression at each boundary. At tied offsets, merge all active rows before applying the signed update. A root fails if its first lift misses, or if its resolved deeper valuation is odd. Between event offsets both boundary indicators are one, so the count is constant. The right sweep processed 2,253,430 event offsets and the left sweep processed 1,956,287 through the reversal.

For the independent CRT checks, each prime’s exact factor on the envelope was \(1-C_{p,1}+C_{p,2}-C_{p,3}\), with \(C_{p,e}\) the divisibility indicator at depth \(e\). Thus the comparison used full literal counts at the displayed endpoints.

## Replay

Supply the original #1434 source folder and immutable #3074 and #3087 replay files, as linked above or in #3087. Run `python3 -I -B replay.py SOURCE_1434_DIR SOURCE_3074_REPLAY SOURCE_3087_REPLAY`. The checker repeats the full padded sweep and separately obtains the four tabulated controls by the exact optimistic CRT count plus the exhaustive higher-lift correction. It does not extrapolate beyond the certified shifts or the finite prime panel.
