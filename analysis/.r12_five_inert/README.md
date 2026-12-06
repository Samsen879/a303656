# Reject the literal Pell index and add two inert gates

### Two independent prime certificates rule out offset 9 at the literal shifted-ray index

The literal index $k=14{,}809{,}874{,}775{,}616$ in #352 and #372 passes the three earlier inert-prime conditions. Direct powering in the original frozen Pell progression gives odd valuations at two additional primes. Both obstructions are on $A=1+30u^2$, where $u=2yw/3$, $B=1+150u^2$ and $t_k+9=9AB$. In each row $B=-4\bmod p$.

| $p$ | $p^2$ | Pell coefficients $(y,w)\bmod p^2$ | $A\bmod p^2$ | $(t_k+9)\bmod p^2$ |
| ---: | ---: | --- | --- | --- |
| 9,887 | 97,752,769 | (17,318,199, 9,997,214) | $4{,}421p$ | $8{,}923p$ |
| 352,951 | 124,574,408,401 | (34,216,142,626, 103,529,136,811) | $66{,}384p$ | $80{,}833p$ |

Both primes are 3 mod 4, and either valuation-one witness rules out the norm and hence this literal $A$ ray. I replayed the unreduced $R+Mk$ using both quadratic-pair and matrix powering. The matrix also reproduced $2t_k+73\equiv4259\cdot4017\bmod4259^2$. The same index independently fails offset 8 at $77{,}171$ and $128{,}551$, with residues $64{,}494p$ and $75{,}131p$ modulo their squares. [Frozen recurrence](https://github.com/Samsen879/a303656/pull/352) [Literal ray](https://github.com/Samsen879/a303656/pull/372)

### The two primes give exact whole-progression gates

The least period $d$ of $g=\beta^M$ modulo $p$ and the first carry $g^d=(1,bp)\bmod p^2$ were computed from the original Pell multiplication and complete mod-$p$ orbit. No $B$ root appears in these orbits. For $k=r+dj$ the table gives $(3A)/p\equiv c+s j\bmod p$. The last column gives the only first digit $j$ that can have valuation at least two.

| $p$ | $d$ | $bp$ | $r$ | $c$ | $s$ | matching $j\bmod p$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9,887 | 103 | 74,597,415 | 28 | 1,891 | 5,795 | 1,873 |
| 9,887 | 103 | 74,597,415 | 91 | 7,961 | 4,092 | 4,799 |
| 352,951 | 181 | 19,840,434,563 | 84 | 17,302 | 37,228 | 280,650 |

The first-carry coefficient persists under each higher single-digit lift by expanding $(g^d)^{p^\ell}$. It is nonzero in every listed class. Hence the even-valuation fraction in each root class is $1/(p+1)$, while other classes all pass. The exact factors in the density of indices passing these two gates are $998690/1018464$ and $63531361/63884312$. Their tame and $p$-adic CRT supports are jointly coprime to each other and to the older three-gate supports. The exact five-gate density for offset 9 is
$
65275612620661538585378889 / 5629721752267586907689500672
=0.0115948204002\ldots.
$
These are necessary conditions on the original integer offset. [Basis for the digit-lifting argument](https://github.com/Samsen879/a303656/pull/352)


Replay with `python3 -B replay.py`. For the three old factors take the pinned result in #352. The new gates were checked by complete mod-p orbits. If the first carry is (1,bp), successive powers p^j have first carry (1,b p^(j+1)) modulo p^(j+2); on each simple root branch this makes every next base-p digit unique. Thus the relative mass of valuation v>=1 in that branch is (1-1/p)/p^(v-1); summing v=2,4,... gives 1/(p+1). Infinitely divisible single classes have density zero. Finite truncations and CRT justify the product natural density. The gate density is only a necessary survival fraction for offset 9.
