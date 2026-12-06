# Close the entire native catalog index-6 fibre at level three

**Catalog index 6 has exactly $11^3=1{,}331$ roots mod $121$ and zero mod $11^3$ over its pinned field seed.** The weighted-jet contract transfers to its rank-29 unit graph. Two original residual rows give a quadratic obstruction with nonsquare discriminant $2$.

### Literal seed and scope

Using zero-based coordinates, twist $1$, $k=(1740,1722,1688,1362)$, and gauge $x_1=1$, the literal mod-$11$ seed is

```text
(0,1,0,10,0,6,0,3, 0,2,0,6,0,6,0,10,
 0,8,0,0,0,7,0,4, 0,2,0,7,0,0,0,5)
```

The count covers its entire mod-$121$ fibre. The cited reports cover the index-76 plane and an index-1 control, the index-1 rank-zero plane, or the index-1 rank-one stratum. This seed is distinct from those scopes. [#345](https://github.com/Samsen879/a303656/pull/345) · [#365](https://github.com/Samsen879/a303656/pull/365) · [#370](https://github.com/Samsen879/a303656/pull/370) · [#373](https://github.com/Samsen879/a303656/pull/373) · [#377](https://github.com/Samsen879/a303656/pull/377)

### Ten-node jet and two-row obstruction

Set $p=11$. The original Jacobian has rank 29. Its unit minor leaves coordinates $28,29,30$ free and original rows $28,29,30,31$ to test. Let $y\bmod p^2$ be the compatible base and $K$ the kernel frame with identity in the three free coordinates. The replay prints both. The literal parents are precisely $[y+pK(a,b,c)]_{p^2}$ for $(a,b,c)\in\mathbb F_p^3$.

On the unit graph, the residuals are coefficientwise divisible by $p^2$. The constant term has that divisibility because the base lifts mod $p^2$; the $p$-weighted linear term has it because the first graph derivative lies in the original Jacobian kernel mod $p$. Each monomial of degree $d$ has a factor $p^d$. Thus mod $p^3$ the divided residual is a quadratic packet determined by **ten Newton nodes**. I recovered the same coefficients from positive and negative nodes:

$
\begin{aligned}
G_{28}&=8a(1+b),&
G_{29}&=1+8b+4b^2+4a^2,\\
G_{30}&=a(10+4b),&
G_{31}&=7+10b+2b^2+3a^2.
\end{aligned}
$

The constant combination of original rows 29 and 31 eliminates $a^2$:
$
G_{29}-5G_{31}=5b^2+2b+10,\qquad
9(G_{29}-5G_{31})=(10b+2)^2-2.
$
Since $2^5=-1\bmod 11$, no physical residue can satisfy both rows. This is a finite-field obstruction: over the algebraic closure, choose a root of $5b^2+2b+10$ and then choose $a$ to satisfy $G_{31}=0$. This algebraic-closure observation is about the two-row subsystem only. That distinction matters when choosing a certificate for a lifting problem over a specified residue field.

The two rows are individually necessary among the four remaining original tests. Keeping rows 28 and 30 forces $a=0$. If row 29 is dropped, row 31 then forces $b=3$; if row 31 is dropped, row 29 permits $b=2,7$. The free $c$ and the three higher free digits give respectively $p^4=14{,}641$ and $2p^4=29{,}282$ original mod-$p^3$ points with the named row omitted.

### Direct original controls

Both vectors below reduce to genuine mod-$121$ roots. At precision $11^3$ they satisfy the other 32 equations. Direct forward differences at their mod-$121$ reductions give inconsistent full original lifting systems. The verifier prints an original left-null vector for each obstruction.

```text
Only row 29 fails, with F29 = 6·121 mod 1331
(0,1,0,692,0,72,0,949,0,354,0,1249,0,226,0,1022,
 0,811,0,671,0,1118,0,1313,0,233,0,1085,0,33,0,1050)

Only row 31 fails, with F31 = 2·121 mod 1331
(0,1,0,1110,0,358,0,278,0,728,0,270,0,1084,0,714,
 0,140,0,33,0,821,0,1236,0,739,0,1107,0,22,0,1171)
```


Use the pinned evaluator in the linked catalog checkout; then run `PYTHONPATH="$base" python -B index6_third.py "$base/frozen"`. The claim covers only the pinned field seed and its entire mod-121 fibre.
