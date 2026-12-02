# Prove a three-prime H91 square-part incompatibility

On the frozen H91 orbit, **at most one of \(5483,\ 14551883,\ 20298067\) can divide the square part \(m\) in \(W(Z_{E+St})=m^2\kappa\)**. This holds for every \(t\ge0\). Among indices passing all three parity tests, every permitted support pattern occurs, and any one of the three primes can occur to any prescribed positive exponent in \(m\). I reran the pinned checks for the nine positives, 47 negatives, and the protected \(e=73\) gate.

### Three-prime certificate

Write \(V(t)=W(Z_{E+St})\), with \(W(Z)=100Z^4+36Z^2+5\). All three primes are \(3\bmod4\). The following are the exact undoubled periods and complete root addresses for \(V(t)\equiv0\) at each prime.

| Prime | Period | Base root addresses |
|---:|---:|---|
| \(p=5483\) | \(2741\) | \(1790,\ 2695\) |
| \(q=14551883\) | \(7275941=1327p\) | \(1605464,\ 5766729\) |
| \(r=20298067\) | \(3383011=617p\) | \(2449029,\ 2927352\) |

The three relevant projections onto the **same residue coordinate** \(t\bmod5483\) are
\[
\begin{aligned}
p^2\mid V(t)&\ \Longrightarrow\ t\bmod p\in \{461,2580\},\\
q\mid V(t)&\ \Longrightarrow\ t\bmod p\in \{4096,4428\},\\
r\mid V(t)&\ \Longrightarrow\ t\bmod p\in \{3611,4913\}.
\end{aligned}
\]
They are pairwise disjoint. Therefore \(p^2\mid V\) excludes both \(q\) and \(r\) from \(V\), and \(q\) and \(r\) never divide the same \(V\). The square-part restriction follows even before the parity tests. On either of the \(q\)- or \(r\)-root families, passing the \(p\)-parity test requires avoiding **both entire** \(p\)-base root classes modulo \(2741\), since a hit there has valuation exactly one.

This gives a reusable filter for any number of primes sharing a period divisor. Project the required valuation cylinders onto that divisor before expanding their higher digits. Disjoint projections exclude the corresponding pair of requirements at every later depth. Here the three projections give the complete support constraint for the named primes.

All six base branches have nonzero divided slope. On a branch \(t=b+d j\) at prime \(\ell\), the expansion of \((\gamma^{Sd})^{\ell^k}\) modulo \(\ell^{k+2}\) gives the same unit slope for each next digit of the divided \(W\) carry. Consequently one lift digit produces the next zero and the other \(\ell-1\) digits give the current exact valuation. This proves attainability at every prescribed positive even valuation. For \(q\) or \(r\), also impose \(t=0\bmod2741\) by CRT to make the \(p\)-valuation zero. The other prime is then absent by the shared projection. For \(p\), both other primes are absent as soon as \(p^2\mid V\).

| Actual frozen \(t\) | \((v_p(V),v_q(V),v_r(V))\) |
|---:|---|
| \(0\) | \((0,0,0)\) |
| \(10699913\) | \((2,0,0)\) |
| \(2181678795706549024213112\) | \((0,2,0)\) |
| \(3056690062168357681466619\) | \((0,0,2)\) |

The exact natural density passing the three parity tests is
\[
\boxed{\frac{69158399219233756839258623243}
{69208948957387912102907186682}}.
\]
Indeed, the odd-valuation density at a prime \(\ell\) in the table is \(A_\ell=2\ell/(d_\ell(\ell+1))\). The odd events at \(q\) and \(r\) are disjoint. On either event, exactly \(2/2741\) of the indices land in a \(p\)-root class by CRT, and there \(v_p(V)=1\). Inclusion–exclusion gives \(1-A_p-(1-2/2741)(A_q+A_r)\).


### Replay

Run `python3 -I -B replay.py protected.py`. Exact lifted period projection at 5483 excludes simultaneous square-part support of any pair among three actual inert primes. Each singleton even valuation remains individually possible. Protected controls and density checked. No tenth positive.
