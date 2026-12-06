# Joint ternary phase uniqueness and a height-only exclusion

The statement fixes *both* positive 3-free cores, unlike #2419. If each separate necessary height band contains two adjacent phases, the joint ordinary height rejects the entire core pair. Otherwise at most one candidate survives the original orientation. The trace identity supplies a second independent uniqueness argument at the original dyadic head. This release certifies the theorem and shown controls; it does not assert un-replayed inventory census counts or a new seven-row witness.



For fixed positive 3-free cores, write $b=b_*3^{-k}$ and $t=t_*3^{-\ell}$, with the missing powers included in $b_*,t_*$. The original mod-13 orientation equation $3b+2t=0$ fixes $\ell-k\bmod3$. The height ratio below $7/2$ forces each exponent difference into $\{-1,0,1\}$. Two different orientation-compatible assignments must therefore differ by the same step on both axes.

Write $X=169(a^2+d^2)$ and $Y=b^2+t^2$. The upward diagonal step gives $26U=X+Y$ and $26U'=9X+Y/9$, hence
$
26(9U'-U)=80\cdot169(a^2+d^2).
$
The original integrality forces $a,b$ even, and $S$ odd forces $d,t$ odd. The right side is $16\bmod64$. Two heads equal to $27\bmod32$ would give $48\bmod64$ on the left. More specifically, $9U'-U\equiv8\bmod32$, so a head of 27 forces its diagonal neighbor to have head 11 modulo 32.

I independently reconstructed both #2339 axes and their available integer diagonal neighbors. All four reconstructions satisfy both signed Gaussian identities.

| Axis or neighbor | $U\bmod 2^{32}$ | $U\bmod64$ | $U\bmod3$ | $\lfloor 10^{12}U/B\rfloor$ |
|---|---:|---:|---:|---:|
| First #2339 axis | 1694572635 | 27 | 2 | 1405405786256 |
| First axis, diagonal $+1$ | 3908287115 | 11 | 0 | 9203426114018 |
| Second #2339 axis | 337744603 | 27 | 2 | 1400874000356 |
| Second axis, diagonal $-1$ | 2097386507 | 11 | 0 | 8559399312320 |

### Height-only pruning and coverage

For an axis of product $D\in\{A,S\}$, put $s=13z^2/D$. The other axis contributes at least $B-D$ to $U$, so the separate necessary band is
$
\frac{s+s^{-1}}2\le \frac{V-(B-D)}D<\frac{53}{28},
\qquad V=\left\lfloor\sqrt{2B^2+25}\right\rfloor.
$
The last bound follows from $V<10B/7$ and $B>25C$. Thus $2/7<s<7/2$. If two adjacent phases fit, their $s$ values differ by a factor of 9. The lower phase has $s<7/18$ and the upper phase has $s>18/7$. Either contributes more than $373D/252$ to $U$. If both axes have two phases, **every** assignment therefore has $U>373B/252>V$. With that case removed, at least one axis is fixed, and orientation selects at most one phase of the other axis.

Run `python3 -I -B replay.py STOCK_DIR`. `STOCK_DIR` is a local copy of `analysis/d13-height-unique-phase-asymmetric-controls` from [the exact #2419 head](https://github.com/Samsen879/a303656/tree/2cc1980add95679100dfc0a3614327819163ec14/analysis/d13-height-unique-phase-asymmetric-controls). The script requires the four original byte hashes. Both #2339 controls and their available diagonal neighbors are reconstructed. A doubled-core rejection and two other native controls are also replayed. Dependencies: #1912, #2339 and #2419.
