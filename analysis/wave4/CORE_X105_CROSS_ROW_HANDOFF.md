# CORE-X105 — Exact cross-row transfer and the 7-to-127 handoff

A303656 remains unresolved. The result applies to the same targets as [X100](https://github.com/Samsen879/a303656/pull/3928), with no further restriction on its phase or depth. It also holds on the arithmetic progression $n\equiv177580453\pmod{180193188}$.

Write $R=n-3^c-5^d$. X100 gives $n\equiv1\pmod{84}$, $n\equiv3+5^{-5}\equiv43\pmod{49}$, $n\equiv3+5^{-5}\equiv163\pmod{127^2}$, and $n\equiv3+5^{-4}\equiv12\pmod{19}$. The last three congruences use the copied digit at 7, the new tower root at 127, and the copied digit at 19, respectively. Their simultaneous CRT with the first congruence is the displayed progression. Parity excludes zero.

## A branch in every odd row

For each odd $c$, there is exactly one $d_0(c)\bmod42$ with $5^{d_0(c)}\equiv43-3^c\pmod{49}$. The right side is a unit because the odd powers of 3 modulo 7 are 3, 6, 5, while $43\equiv1\pmod7$. The order of 5 modulo 49 is 42. The projected branch and its exact valuation are
$
\begin{array}{c|ccc}
c\bmod6&1&3&5\\
d_0(c)\bmod6&1&4&5
\end{array}
\qquad
v_7(R)=1\quad\text{if }d\equiv d_0(c)\pmod6,\quad d\not\equiv d_0(c)\pmod{42}.
$
Thus six classes modulo 42 per odd row have an exact odd witness. The projection follows from the respective odd powers of 3 modulo 7 and the six successive powers of 5, starting with 1.

## Where the inherited handoff works

On the exceptional class $d\equiv d_0(c)\pmod{42}$, the prime 127 divides $R$ exactly when $c\equiv1\pmod{126}$. The order of 3 modulo 127 is 126 and that of 5 is 42. Here is a reproducible finite certificate for this claim. Use all odd $j$ in $[1,125]$, compute the unique $k$ in $[0,41]$ such that $5^k+3^j\equiv43\pmod{49}$, and retain the pair if $5^k+3^j\equiv163\pmod{127}$. The output is $(1,37)$. An independent reverse calculation iterates $k$ modulo 42, looks up $163-5^k$ in the 126 powers of 3 modulo 127, and applies the oddness and mod-49 constraints. It gives the same pair. On the successful row phase the order of 5 modulo $127^2$ is $42\cdot127$, so exactly 126 of the 127 lifts of $d_0(c)$ have $v_{127}(R)=1$.

## Exact even valuations in physical rows

Suppose $c\equiv5\pmod6$. In the branch $d\equiv d_0(c)\pmod{42}$ one has $v_{127}(R)=0$. Moreover $v_{19}(R)=0$ there. Indeed, for $c=5,11,17\bmod18$, the equation $5^d\equiv12-3^c\pmod{19}$ requires $d\equiv7\pmod9$ in the first case and has no solution in the other two. The first case is incompatible with $d\equiv5\pmod6$. Also $v_3(R)=0$ since $d$ is odd and $n\equiv1\pmod3$.

The order of 5 modulo 343 is 294, so exactly one of seven lifts of the exceptional $d$ class to modulus 294 makes $343\mid R$. The other six have $v_7(R)=2$. This last assertion requires no extra digit on $n$. The exceptional lift itself can vary with $n$. Both lifted orders can be checked by orbit length, or by using the orders at 7 and 127 and checking the first nonzero higher digit.

For any fixed $0<\eta<1$, restrict to $3^c\le\eta n/2$ and $5^d\le\eta n/2$. Every resulting cell has $R\ge(1-\eta)n>0$, and both side lengths tend to infinity on the X100 sequence and on the displayed progression. Each row $c\equiv5\pmod6$ in that rectangle has six classes per 294 consecutive columns with exact valuations $(v_3,v_7,v_{19},v_{127})=(0,2,0,0)$. In particular the failure of the prescribed 7-to-127 handoff occurs throughout a growing physical part of the odd-c interior. With $\eta$ chosen small enough this is above the P42 residual cutoff. The subsequent tower primes and other inert primes remain possible witnesses. The exact valuations here neither imply a norm nor close the full menu.
