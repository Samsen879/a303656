# Sharp joint seven-gate progressions for offsets 8 and 9

**The least index passing all seven named gates is $205$. The least positive step of an arithmetic progression passing all seven throughout is $18\,399\,856\,533\,168\,990\,907$, attained from $205$.** I also verified a separate progression on which all six simple gates have valuation exactly two, including both offset-8 gates. These are candidate families. Neither establishes a new two-square identity.

### Exact joint gates

I independently reconstructed the five offset-9 gates from the frozen recurrence and classified both offsets at the two additional primes named in the review. At each of the seven primes, the opposite offset has **no root on the frozen orbit**. [Prior five-gate result and the two offset-8 primes](https://github.com/Samsen879/a303656/pull/379)

| Prime $p$ | Offset | Tame period $d$ | Root classes $r\bmod d$ |
|---:|---:|---:|---|
| 79 | 9 | 1 | 0 |
| 83 | 9 | 41 | 3, 31 |
| 10374487 | 9 | 76283 | 47 |
| 9887 | 9 | 103 | 28, 91 |
| 352951 | 9 | 181 | 84 |
| 77171 | 8 | $6431=59\cdot109$ | 297, 2558 |
| 128551 | 8 | 857 | 104 |

Completeness of the root lists follows from a finite calculation in the norm-one Pell group. For offset 8, use
$
5(t_H+8)=(50Z^2+9)^2-41.
$
For offset 9, the possible $Z^2$ are $-3/10,-3/50$. In both cases reconstruct the possible states from $H^2=1+250Z^2,\ y^2=(H+1)/2,\ w=Z/(2y)$, then solve for their addresses in $\beta^R\langle\beta^M\rangle\bmod p$.

At $83$, both listed classes have valuation one throughout. At each other prime, the first carry gives a nonzero slope for $(t_H+a)/p$ along $k=r+dj$. Raising the carry to $p^\ell$ preserves its leading coefficient at depth $\ell+1$. This gives one root digit at each depth and the exact valuation rule $1+v_p(j-\kappa)$ in each root class. The fraction passing inside such a class is $1/(p+1)$. The $pd$ supports are pairwise coprime, so CRT on finite truncations, followed by the vanishing root-cylinder tails, gives the exact joint natural density
$
\frac{593957670878125490355481878231838685768505}
     {51301918330590048865622672397883201887666176}.
$

### Sharp progression bound and active shells

For $k=a+Ln$, a tame class $r\bmod d$ is reached exactly when $r\equiv a\bmod\gcd(d,L)$. If a simple root class is reached and $v_p(L)<2$, the progression cannot stay in even valuation shells. The induced progression in $j$ has step of valuation $v_p(L)$, so it either stays at valuation one or reaches the root cylinder and visits both parities.

Consequently $79^2\mid L$ and $41\mid L$. At each remaining gate, if $\gcd(d,L)=1$, uniform passage requires $p^2\mid L$. Otherwise $L$ is divisible by a prime factor of $d$. Since the supports are disjoint, the least possible step is
$
L=79^2\cdot41\cdot76283\cdot103\cdot181\cdot59\cdot857
 =18399856533168990907.
$
At $77171$, fixing $k\equiv205\bmod59$ avoids both projections $2,21\bmod59$. At the other optional gates, $205$ avoids the tame roots. At $79$ it has exact valuation two, fixed by this step. Any smaller index would have to be $47$ or $126$. Those fail at $10374487$ and $83$, respectively.

For a second, active progression, the replay chooses one tame root at every simple gate and fixes an exact valuation-two digit. It joins these with $k\equiv0\bmod41$. On that progression the certified square removals for offset 9 are
$
g_A=79\cdot9887\cdot352951=275680496423,\qquad
g_B=10374487.
$
They give real ray residues $17\bmod1110$ and $37\bmod42$, and residual norm residues $289\bmod2220$ and $25\bmod84$. Both offset-8 primes have valuation two on the same progression. These are exact square and congruence data. The remaining orientations and norm coordinates are open.


Run `python3 -B replay.py` to reproduce the finite cycles, first carries, sharp least step and separate active-shell CRT progression. These are necessary gate conditions and not normhood.
