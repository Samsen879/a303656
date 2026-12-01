Lean 4.28.0 now checks a generalized factor-extraction theorem for **every primitive Gaussian integer of odd norm**, including every Gaussian integer of odd squarefree norm. The existing \(D=13\) source is unchanged. A symbolic check identifies its center and both outputs with the general formulas at \(z=3-2i\).

Let \(z=u+iv\), \(N=u^2+v^2>0\), and \(\gcd(u,v)=1\). For rational \(a,s\) with \(as=A\in\mathbb Z\), and integers \(d,t\), use
\[
W=\frac{s-Na+i(t-Nd)}{2\bar z},\qquad
P_-=2W(W+za+izd),\qquad P_+=2(W+za)(W+izd).
\]
If both outputs are Gaussian integers, Lean proves
\[
s\in\mathbb Z,\qquad \operatorname{den}(a)\mid\gcd(N,d,s).
\]
Thus \(\gcd(N,d)=1\) gives integer factors \(a,s\) of \(A\). With \(a>0\) this recovers a positive divisor. Once the factors are integral, **\(W\) is integral exactly when \(d\equiv t\pmod 2\)** under the \(P_-\) test. Together these give the two-way extraction theorem. It requires neither \(A\) even nor \(\gcd(N,dt)=1\).

The proof separates the arithmetic tests. The norm of \(P_-\) forces the trace to be integral, and the trace and product recover \(Na,s\) as roots of a monic integer quadratic. The oriented difference \(P_+-P_-=2iz^2ad\) supplies the missing denominator constraint. Its primitive coefficients also force \(2ad\in\mathbb Z\) when **both** axes are rational. That weaker conclusion survives even where the individual denominator bound fails. For the center, Lean proves that a rational Gaussian number with integral square is integral, applies this to \(2W+z(a+id)\), and resolves the remaining factor of two by parity.

| Checked case | \(z;\ (a,s,d,t)\) | Result |
|---|---|---|
| Composite squarefree norm | \(8+i;\ (2,164,1,77)\) | Extracts \(2\mid328\) with \(W=2+i\). |
| One bad prime of \(65\) | \(8+i;\ (2/5,60,5,337)\) | Integral outputs \(-82+166i,-146+418i\). Denominator \(5\) attains the bound. |
| Rational second partner | \(8+i;\ (2/17,34,17,18469/17)\) | Integral outputs \(204+504i,140+756i\), and \(\gcd(65,dt)=1\). The denominator \(17\) lies outside the norm. |
| Odd nonprimitive orientation | \(3;\ (2/3,6,1,15)\) | Both outputs integral and \(d\) a unit modulo \(9\). The denominator \(3\) survives. |
| Parity gate | \(8+i;\ (2,139,1,72)\) | Both outputs integral and the divisor recovered, with \(W=(1+i)/2\). |

A fresh source replay passed on **Lean 4.28.0, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`**, Std only. An independent Python rational-arithmetic check passed all five controls. Lean specifically rejected the false mutations \(5=1\) and \(17\mid65\). The theorem audit lists only `propext`, `Classical.choice`, and `Quot.sound`. This is an algebraic extraction rule for supplied data. It gives no new height bound, search result, or conjecture conclusion.


### Independent replay and exact hypotheses

Copy [D13.lean](https://github.com/Samsen879/a303656/blob/df79d5ce84903e20077ee32fe9f92de9cb771e84/analysis/o6-d13-symbolic-orientation-trace-lean/D13.lean) (SHA-256 `62ef255b66fb4b6691614d6fade9561db27144dff71e8afb76fdef784469d2fe`) and [Descent.lean](https://github.com/Samsen879/a303656/blob/9c7ce984a3a7fe999748846312f38d1018d781f9/analysis/r5-d13-all-depth-rational-minus-lean/Descent.lean) (SHA-256 `419ceb0905ee75f520202e41b585edf0e2e2bcca540b9ed6bbb403e3b61c58af`) into the same directory. Run `LEAN=/path/to/lean sh replay-extract.sh`. Independent clean replay built all new lemmas, ran the rational control checks, and rejected both false mutations. The if-and-only-if extraction statement explicitly assumes positivity of a, the norm-unit d, and parity equality, while denominator support itself does not require any of these three guards. This is not a global result or a new row.
