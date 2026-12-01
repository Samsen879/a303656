# Exact primitive conductor bookkeeping for a native posterior coupling

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is an exact identity and an overlap diagnostic, not a new whole-window cap. All laws referred to here are pushforwards of the same original finite and eventual label laws. This calculation is for the positive comparison after removing the specified survival masks, not a signed-mask substitution.

### Exact allocation by primitive conductor

Fix the native phase and use the positive comparison after dropping the two old survival masks. Write $\Delta=\mu_X-\mu_\infty$ for the genuine finite-prefix label law minus the periodic law, and let
$
B_d=\sum_{\substack{a\bmod d\$a,d)=1}}
       |\widehat\Delta(a/d)|^2.
$
Let $R$ be the product of the retained panel primes through $2^{24}$. The formal selection weight $w(S)$ selects each panel prime with probability $1/(q-1)$, with $m_S=\prod_{q\in S}q$. For nonnegative anchor weights $\xi_p$, the coupling discrepancy is exactly
$
\mathcal D=
\sum_{p>2^{50}}\frac{\xi_p p}{(p-1)^2}
\sum_Sw(S)\|\Delta_{p m_S}\|_2^2.
$

Finite Parseval gives $\|\Delta_d\|_2^2=d^{-1}\sum_{e\mid d}B_e$. For a fixed $k\mid R$, collecting selections with $k\mid m_S$ uses the local sum
$
\frac{q-2}{q-1}+\frac1{q(q-1)}=\frac{q-1}{q}
$
at each unforced column. Consequently, with $D_R=\prod_{q\mid R}(q-1)/q$,
$
\boxed{\displaystyle
\mathcal D=D_R\sum_{k\mid R}\frac1{\prod_{q\mid k}(q-1)^2}
   \sum_{p>2^{50}}\frac{\xi_p}{(p-1)^2}\bigl(B_{pk}+B_k\bigr).}
$

This gives an exact disjoint allocation:

- $B_{pk}$ belongs to the unique terminal anchor $p=P^+(pk)$.
- $B_k$ belongs to the panel alone. Sum its coefficients over anchors before charging its row.

The panel-only part is the $p$-constant projection of the coupling. Subtracting $\|\Delta_{m_S}\|_2^2/p$ removes it exactly. The centred kernel has entries of both signs, so this does not justify dropping survival masks **after** centring.

The overlap on the terminal rows is substantial at the coefficient level. Define their primitive energy in the original odd-conductor normalization by
$
\mathcal B=\sum_{p>2^{50}}\sum_{k\mid R}\frac{\xi_p B_{pk}}{(pk)^2}.
$
Then
$
0.769\,\mathcal B\ \le\ \mathcal D_{\rm terminal}\ <\ 1.31\,\mathcal B
$
when $\mathcal B>0$. Indeed, the exact multiplier of a row is $D_R(p/(p-1))^2\prod_{q\mid k}(q/(q-1))^2$. The panel mass bound $\sum_{q\mid R}1/(q-1)<0.231$ gives both constants. A small coupling charge therefore requires a small **actual restricted energy**. Coefficient bookkeeping alone cannot supply it.

### The panel-only projection is real

For each selected panel modulus $m_S$ and terminal prime $p$, the $p$-constant projection has squared norm $\|\Delta_{m_S}\|_2^2/p$. After applying the outer factor $p/(p-1)^2$, its charge is exactly
$$
\sum_p\frac{\xi_p}{(p-1)^2}\sum_S w(S)\|\Delta_{m_S}\|_2^2.
$$
In particular there is **no** additional $1/m_S$ outside the norm. If every norm squared is bounded by $E_\ast$, this is at most $E_\ast\sup\xi_p/(2^{50}-1)$ using the elementary reciprocal-square tail, independently of any existing signed ledger. But the true native panel-only term is not zero: at actual panel prime 205031, in phase (0,4) at the original $s=62$ threshold, the two native exponent orders are both 505. The exact finite residue-one count differs from its periodic value, at the scaled integer level, by -407808462429136635904. Therefore its primitive energy is positive and needs separate accounting.

The raw identity is valid before any transfer back to a physical window. Any eventual cap still needs both literal endpoints, true integer window denominator, and a nonduplicated budget on the terminal rows. This PR does not claim any of those improvements.

Run python3 -I -B replay.py. It verifies the literal residue-one discrepancy and an exact independent finite Parseval reconstruction on a small panel, including the panel-only projection.

Dependencies: #2398, #2418, #2421, #2429.
