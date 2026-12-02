# Exact CRT separator contraction through a genuine native dependence

The frozen primes **839 and 45307 give a genuine failure of the independence shortcut**. The order of the \(45307\)-adic Pell step is \(839\), so its determinant-root addresses depend on the first valuation digit used by the \(839\)-adic test. Their exact joint passing density is
\[
\boxed{\frac{1660459213783}{1672400060940}}.
\]
It exceeds the product of their individual passing densities by exactly \(45307/3344800121880\). I verified that these two primes form a complete connected component of the active inert-prime panel through \(45307\). [Frozen plane and Pell evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Finite CRT factor graph

For a finite panel, let \(T_p\) be each active prime’s Pell order, and write \(L=\operatorname{lcm}_p T_p=\prod_\ell\ell^{a_\ell}\). Use one variable \(x_\ell=k\bmod\ell^{a_\ell}\) per prime dividing \(L\). These variables are independent and uniform under natural density, by CRT.

The factor for \(p\) reads \(k\bmod T_p\) and, if \(a_p>0\), also \(x_p\). An inactive address has factor \(1\). On a transverse root address, write its determinant law as
\[
v_p(W(Z_k))=h+v_p(k-\sigma)
\]
with \(\sigma\in\mathbb Z_p\) the root’s absolute index coordinate at \(p\). If the known \(p\)-digits differ from \(\sigma\) first at position \(r<a_p\), the factor is \(1\) or \(0\) according as \(h+r\) is even or odd. If all known digits agree, the remaining tail gives the exact factor
\[
\begin{cases}
p/(p+1),&h+a_p\text{ even},\\
1/(p+1),&h+a_p\text{ odd}.
\end{cases}
\]
This also covers \(a_p=0\). A root address on which the valuation is constant simply has factor \(0\) or \(1\).

The joint density is the finite expectation of the product of these factors. To justify the tail integration, first truncate each \(p\)-adic test. The tails above the digits fixed by \(L\) are independent across distinct primes by CRT. For a finite panel, the upper density of unresolved addresses goes to zero as the truncation deepens.

If two factor families share only a set of variables \(C\), sum each family over its private variables to produce messages \(m_1(x_C),m_2(x_C)\). Their contribution is exactly \(\mathbb E_C[m_1m_2]\). Repeating this elimination avoids enumerating every residue modulo \(L\). In a dense implementation, the work at an elimination step is proportional to the product of the domain sizes in the union of the factor scopes being combined. Large separators or large prime-power domains can still make exact evaluation expensive.

## Native one-variable separator

The frozen orbit and first-carry data are:

| Prime | Actual order | Root addresses modulo the order | First lift \(k\bmod p\), in address order |
|---:|---:|---|---|
| 839 | 419 | \(36,55\) | \(428,418\) |
| 45307 | 839 | \(408,438\) | \(27569,27626\) |

Put \(p=839,\ q=45307,\ T=419\). The sole shared variable is \(t=k\bmod p\). Conditional on \(t\), the two passing messages are
\[
m_p(t)=1-\frac2T+\frac{p}{T(p+1)}\,\mathbf1_{\{418,428\}}(t),
\qquad
m_q(t)=1-\frac{q}{q+1}\,\mathbf1_{\{408,438\}}(t).
\]
For example, at \(t=408\), the \(q\)-test is active, and either root address of the \(p\)-test has valuation exactly one. The two exceptional sets in the messages are disjoint. Averaging their product gives the stated rational and shows that an empty separator fails. For this scalar contraction the separator can be compressed to **two states**, according as \(t\in\{408,438\}\) or not, because \(m_q\) is constant within each state. One state would give the incorrect product of marginals.

This is an exact finite-component calculation. Passing both tests leaves the integer square-direction question open.

## Pinned replay

I ran the orbit, carry, and component checks below. The component check only inspects primes that could share a factor with \(419\cdot839\cdot45307\), using \(T_r\mid r-1\) or \(T_r\mid r+1\) for the norm-one Pell step. Run from the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


Run `python3 -I -B verify.py` in this directory. The second printed number is the exact error of treating the two active primes as independent.
