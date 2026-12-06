# Wave 3 N1a: the same-coset bound

**Status:** proved, sharp in general, and already known. This is a report for the frozen [same-coset question](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L91-L102), not a claim of a new cyclotomic bound or of global noncovering.

Let \(M\) be an odd prime, \(p\) a prime with \(M\mid p-1\), \(H\) the subgroup of order \(M\) of \(\mathbb F_p^\times\), and \(u,z\in\mathbb F_p^\times\). Then
\[
N=\#\{(x,y)\in (uH)^2:x+y=z\}\le (M+1)/2 .
\]
Pairs are ordered. This includes every stipulated \(p\equiv3\bmod4\) and \((p-1)/M\equiv2\bmod4\). The proof also works for odd composite \(M>1\) dividing \(p-1\).

## Self-contained proof

Scale the variables by \(u^{-1}\), and write \(w=z/u\). Put \(F=T^M-1\), \(Q=(w-T)^M-1\), and let \(G\) be their monic gcd. Both \(F\) and \(Q\) split with simple roots. A common root is exactly the first coordinate of one ordered pair, so \(N=\deg G\). If \(N=0\) there is nothing to prove. Otherwise, write \(A=F/G,\ B=Q/G,\ d=M-N\). Both \(A,B\) have degree \(d\), and \(AQ=BF\) gives
\[
 A(w-T)^M-BT^M=A-B .
\]
After \(d+1\) formal derivatives the two terms on the left give the same polynomial \(D\), since \(\deg(A-B)\le d\). Each product has exact degree \(M+d\le 2M-1<p\): the even integer \(p-1\) is a positive multiple of odd \(M\), hence is at least \(2M\). The leading coefficient survives differentiation, because each integer factor from \(M\) to \(M+d\) is nonzero mod \(p\). Thus \(\deg D=M-1\). The first product has a root of multiplicity at least \(M\) at \(w\), and the second at \(0\). Differentiating \(d+1\) times leaves multiplicities at least \(N-1\) at these distinct points. Therefore \(2(N-1)\le M-1\).

## Attribution and exact scope

This is a special case of Betsumiya, Hirasaka, Komatsu and Munemasa, [Upper bounds on cyclotomic numbers, Theorem 1.1(i)](https://arxiv.org/pdf/1109.6539). In the normalized problem set \(r=x/y\). Then \(r\in H\) and \(1+r\in wH\); the inverse is \(y=w/(1+r),\ x=ry\), so the count equals the cyclotomic number \((0,j)\) for the coset \(wH=C_j\). Their characteristic condition \(p>3M/2-1\) holds here. No novelty is claimed.

On an \(M\times M\) first-level fibre, fixing all other coordinates, this bounds the occupancy of one nonzero target by \((M+1)/(2M^2)\) **if each trace coordinate separately parametrizes the same coset bijectively**. It does not apply just because the fibre has that cardinality. It neither proves that admissible parity classes cannot be covered by choosing one fixed target per inert prime, nor controls agreement of that target across distinct lower fibres. It does not establish almost-all or every-\(n\) assertions.

## Adverse controls and replay

For \(p=11,M=5,u=1,z=10\), the three ordered pairs are \((1,9),(5,5),(9,1)\). The distinct-coset \((M-1)/2\) bound cannot replace this same-coset bound. The zero-target case is separate: \(H+H\) has no ordered representation of zero since \(-1\notin H\); \(H+(-H)\) has \(M\).

```python
H = {x*x % 11 for x in range(1, 11)}
pairs = sorted((x, (10-x) % 11) for x in H if (10-x) % 11 in H)
assert pairs == [(1, 9), (5, 5), (9, 1)]
assert not any(-x % 11 in H for x in H)
```

N1a finished by early stop after proof, attribution, and result card (rounds 1–3). The recorded UI wall-clock intervals for rounds 1–2 totaled about 11 minutes, not 90 minutes of verifiable research. A separate dedicated referee review is pending.
