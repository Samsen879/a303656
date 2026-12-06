# Exact two-head liftability and eighth-layer veto on one live native parent

The transfer works on a **genuine mod-\(11^3\) parent of frozen catalog index 1**. I assembled two original-coordinate seventh roots in that parent, one on each branch of the second head. The exact rooted counts are
\[
N_6=11^{15}=4\,177\,248\,169\,415\,651,\qquad
N_7=22\cdot11^{17}=11\,119\,834\,626\,984\,462\,962,\qquad
N_8=0.
\]
These counts concern this one literal parent in twist \(1\), gauge \(x_2=1\). Its coordinates modulo 1331 are
```text
(1320,1155,1,198,1124,380,913,880,932,1159,1046,29,712,662,869,253,
 1030,543,775,831,408,707,1001,440,510,62,519,114,242,404,1001,770)
```
[Frozen evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)

### Two heads on a genuine root fibre

Let \(p=11\). The rank-27 regular graph uses original free coordinates \(27,\ldots,31\), with residual rows \(14,15,28,29,30,31\), all zero-based. Write the free coordinates as \(h_3+p^3u\), where \(u=(x,y,r,s,t)\). Set
\[
X=x-2r-7s-t,\qquad Y=y-7r-4s-t.
\]
Using the original evaluator modulo \(p^8\), I checked that \(H=R_{14}/p^6\) and \(B=R_{15}/p^6\) are integral on the entire parent and reduce to
\[
\bar H=4+2X+2Y+X^2+7XY+10Y^2+6r+9t,\qquad
\bar B=8\bigl((X+5Y)^2-1\bigr).
\]
The four remaining rows are divisible by \(p^7\), with divided packet \((4,0,0,0)\bmod p\). These are coefficient checks on 21 quadratic nodes. The free increments have weight three, so terms of degree at least three vanish at the working precision \(p^8\).

The replay exhibits two **genuine sixth roots** with the same lifted head \(H=0\bmod121\). One has \(B=0\bmod121\) and reaches layer seven. The other has \(B=69\bmod121\) and fails at layer seven. Thus the single-head collision changes actual liftability, even when the higher digit of that head agrees.

For the full count at layer seven, \(X+5Y=\pm1\) gives 22 pairs \((X,Y)\). For each pair, \(\bar H=0\) uniquely fixes \(r\) for the \(p^2\) choices of \(s,t\). The 15 higher free digits contribute \(p^{15}\), giving \(22p^{17}\). At layer eight the replay solves **both lifted heads** to zero modulo 121 on both signs. Original row 28 still has carry \(4\). The constant coefficient certificate excludes the entire seventh-root fibre.

### Pinned inline replay

Run `python3 -B verify.py FROZEN_DIRECTORY` with `ramified.py` and `final_cpp_canonical.json` from the linked commit. It verifies the literal parent, checks the coefficient formulas, and prints the three full original-coordinate controls.
