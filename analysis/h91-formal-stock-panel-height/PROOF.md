# Exact formal coverage and near-sharp height obstruction for H91 stock words

The six completed H91 words cover exactly a fraction **below $2^{-748}$** of the formal primitive stock. Even if every single-prime deletion were available for all six words, their coverage would remain **below $2^{-735}$**. An explicit mixed-radix countermodel also puts the minimum height for universal formal coverage within **one integer** of the pigeonhole upper bound.

### Exact coverage of the six words

Write $Q=\{q:q\mid d\}$, $P=\prod_{q\in Q}(q-2)$, and $N=\prod_{q\in Q}(q-1)^2$. The six words are the four faces $A\pm B=\pm1$, the row $-2A+4B=1$ with deletion 29, and the row $-8A+4B=1$ with deletion 37.

Over each $(\mathbb F_q^\times)^2$, every row has $q-2$ points. Two old rows have empty intersection, as do the two new rows. Each old–new pair has exactly one common point. Thus the completed tests cover exactly
$
K=4P+\frac{28^2P}{27}+\frac{36^2P}{35}-4(27+35).
$
The subtraction comes from the four intersections of size 27 and the four of size 35. There are no triple intersections. The simple primitive record $A=B=1$ misses every row at every stock prime.

For the hypothetical closure allowing every single deletion, put
$
T=P+\sum_{q\in Q}\frac{P}{q-2}\big((q-1)^2-(q-2)\big),\qquad
I=1+2\sum_q(q-3)+\sum_q(q^2-4q+6)+\sum_{q\ne r}(q-3)(r-3).
$
A single word then covers $T$ records, and a crossed pair covers $I$. The other pairs remain disjoint because their two omission budgets cannot absorb all 89 disagreements. The exact union is $6T-8I$. The extra deletions here are formal allowances.

For an arbitrary finite panel, the corresponding exact test uses local affine ranks to count intersections, then Möbius inversion to obtain exact local hit masks. Across primes, cap each word’s miss counter at two. The final all-two state counts the primitive records missed by every word when every single deletion is allowed. The accompanying replay checks the exact closed-form six-word counts and the local intersection table. The recurrence is a general extension.

### Explicit countermodel for all words up to a common height

Set $D=d/17923$ and
$
B_0=\lfloor D^{1/3}\rfloor
=191000933993150650579927834110314511253760426637629936980908869110498102416.
$
The literal stock has $\gcd(B_0,d)=263$ and $\gcd(B_0-1,d)=1$. Set $b=B_0-1$ and use the primitive record
$
A=b/2,\qquad B=b^2/2\pmod d.
$
For every nonzero word $(r,t,k)$ with $\max(|r|,|t|,|k|)\le b-1$, its ordinary relation value $rb+tb^2-k$ is nonzero. Reducing a putative zero modulo $b$ first forces $k=0$, then $r=0$, then $t=0$. Its absolute value is at most $b^3-1<D$, so no retained modulus $d/q\ge D$ divides it.

Conversely, for every stock record, the $(B_0+1)^3$ triples in $[0,B_0]^3$ give a collision modulo $D$. Their difference is a nonzero word of height at most $B_0$ allowing deletion 17923. The minimum universal **formal** height is therefore either $B_0-1$ or $B_0$. The upper bound permits one-axis words and supplies an eligible relation only.

The completed arithmetic exclusions still apply to both literal blocks at their original common precision. The countermodels, coverage fractions, and height bracket concern the formal stock. I replayed the same-target native depth-one controls, nine positives, 47 negative gates, and literal $e=73$. $H_B$ remains unknown.



Replay: `python3 -I -B native.py --emit | python3 -I -B stock.py`. Antecedent #2566.
