# One shared additional lift parameter for native H91 stock projections

This applies at an odd split prime when p is coprime to the exact order N. Here the literal stock prime digits are smaller than the full-order residue characteristic. The replay checks the first actual linked root control; it does not reproduce an exhaustive true stock census.

### Exact lift law in both literal blocks

Put $N=9d$, $v=G_0=\lambda^{1152}$, and let $u$ be either folded spectral unit or a fixed product of their powers. At the same selected split place, write $e_v=v_p(v^N-1)$. This is the physical signed depth. Indeed, for $z=\lambda^{15gd}$,
$
z^3+1=(z+1)z(z+z^{-1}-1),
$
and the primitive-sixth-root condition and the original multiplier guard identify its valuation with $v_p(v^N-1)$.

For $q\mid d$, let $a_q\in[0,q-1]$ be the actual stock digit of $u$ relative to $v$. For $k\equiv a_q\bmod q$, set $Z_q(k)=(u/v^k)^{N/q}$. The exact identities are
$
Z_q(k)^q=u^N/v^{Nk},\qquad
\frac{Z_q(a_q)^q}{Z_r(a_r)^r}=(v^N)^{a_r-a_q}.
$
Consequently, if $p\nmid(a_q-a_r)$, the second ratio differs from 1 at **exactly depth $e_v$**. If both canonical projections lift to $p^{e_v+1}$, then $a_q=a_r$.

For adjustable representatives there is a converse. If $v_p(u^N-1)\ge e_v$, then $v^N$ generates the principal-unit quotient through $p^{e_v+j}$. Every stock projection has the same extra condition $k\equiv h_j\bmod p^j$, where $(v^N)^{h_j}\equiv u^N\bmod p^{e_v+j}$. CRT combines this with the entire exponent address modulo $N$, preserving all stock digits and the ninth phase. If $v_p(u^N-1)<e_v$, every stock-compatible representative stops at that smaller depth. Thus this lifting mechanism gives no additional equation on the original stock digits. A restriction from the fixed spectral values on the exact literal support remains open.



### Native replay

Run `python3 -I -B increment.py native.py`. The included #2566 antecedent and new control keep exact original depth, both signs of extra lift failure, the literal folded spectral roots at p=8566145281, and unequal canonical digits. The example does not have the raw full literal-block orders. No forced equation on the original stock is claimed.
