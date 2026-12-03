# A retained-order obstruction for finite frozen H91 panels

**A finite panel with retained orders in \(\{1,3,5,9,15,25,29\}\) cannot cover the frozen H91 integer clock by odd valuations.** One explicit CRT class makes the actual cofactor a unit at every prime in such a panel, even when the tame periods share factors.

Write the unchanged clock as \(n=A+Bj\), where \(A=E+St_0\), \(B=ST_0\), and \(g=\gcd(A,B)=600836544\). Set \(a=A/g\), \(b=B/g\). For each physical prime \(p\equiv3\bmod4\) outside the fixed denominator, write
\[
\operatorname{ord}_p(\gamma^g)=m_p f_p,
\]
where \(m_p\) contains the full prime powers supported on primes dividing \(b\). For a finite panel, put \(L=\operatorname{lcm}_p f_p\). The single congruence
\[
j\equiv-a b^{-1}\pmod L
\]
makes \(\gamma^{A+Bj}\) have **exact order \(m_p\)** at every panel prime. Indeed, \(a+bj\) is divisible by \(f_p\) and coprime to \(m_p\).

For the actual Pell variable \(T=\gamma^{A+Bj}\), put \(Y=T^2+T^{-2}\). Then
\[
Y^2+356Y+49284=10000W(Z_n).
\]
At order \(1\), \(W\equiv5\). At any other retained order \(m\) in the table, \(T^2\) has the same exact odd order. Thus a hit requires \(p\mid R_m\), where \(R_m\) is the resultant of \(Y^2+356Y+49284\) with the primitive order-\(m\) trace polynomial.

| \(m\) | Certified prime factors of \(R_m\) |
|---:|---|
| 3 | \(113,433\) |
| 5 | \(5^2,96455561\) |
| 9 | \(2341,51133009229\) |
| 15 | \(179,719,2671,2971,5818081\) |
| 25 | \(5^2,33851,197167001,953601422056099,531247007097761249\) |
| 29 | \(8898478957,55636840131017859959776540739198467327049644272487588613\) |

The factors for \(3,5,9,29\) are all \(1\bmod4\). For \(15\) and \(25\), the native order bound supplies the extra exclusion. With \(\chi=(250/p)\), the identity \(\gamma=(3+\sqrt{10})^{10}\) gives
\[
\operatorname{ord}_p(\gamma^g)\mid\frac{p-\chi}{\gcd(p-\chi,5g)}.
\]
Order \(15\) consequently requires \(27\mid p-\chi\), and order \(25\) requires \(125\mid p-\chi\). Every \(3\bmod4\) factor in the corresponding row fails its requirement. The replay reconstructs the resultants by a two-coefficient Dickson recurrence and certifies the factors by exact order tests.

**Native control.** On the literal class \(j\equiv131842838\bmod332781301\), the \(W\) residues at \(151,163,751,811,25799,51599\) are respectively \(78,53,225,140,5,5\). Their retained orders are \(5,9,25,29,1,1\). The last two rows have a genuine dependency: \(25799\) is the tame shift order at \(51599\). At \(j=263049410\) on the same frozen clock, both instead have exact valuation one, with leading units \(3379\) and \(698\).

**Scope.** The replay preserves \(n=E+S(t_0+T_0j)\) and the original denominator \(Q=1621(10079\cdot1439\cdot90227)^2\). The finite-cover exclusion applies to panels of primes \(p\equiv3\bmod4\) outside \(Q\) whose retained orders all lie in **\(\{1,3,5,9,15,25,29\}\)**. It certifies the simultaneous unit class \(j\equiv131842838\bmod332781301\) for the six native control primes. At \(j=263049410\), the two coupled control primes \(25799,51599\) both instead have exact depth one. The full integer norm remains unresolved.

The replay checks the nine positive offsets \(0,1,5,13,16,17,18,26,29\) for \(N=5W-25\). The 47 negative gates are the 16 offsets \(24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44\) for \(N\), and the 31 offsets \(-31,-27,\ldots,89\) for \(2N\). The literal \(e=73\) read is \(2N+73\equiv4259\cdot4017\bmod4259^2\).

The factor certificates use exact order tests. In the ordinary test, the selected prime factors of \(N-1\) must all divide \(r-1\) for every prime \(r\mid N\), and their product exceeds \(\sqrt N\). The norm-one test forces a certified prime \(q\) to divide \(r-1\) or \(r+1\), with \(q-1>\sqrt N\). The Dickson recurrence verifies the complete resultant factorizations.

## Cold replay

Save both pinned inputs alongside `replay.py`. The downloads are read-only. With the two inputs present, the replay is offline. [Original Pell source](https://github.com/Samsen879/a303656/blob/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py) · [Protected-control fixture](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py)

```sh
curl -fsSLo h91_crossphase.py 'https://raw.githubusercontent.com/Samsen879/a303656/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py'
curl -fsSLo h91_first_joint_odd_veto.py 'https://raw.githubusercontent.com/Samsen879/a303656/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py'
python3 -I -B replay.py
```

`replay.py` SHA-256 `74246ce5ea9b9cd413b8d8605cafa01c2a16ebdba20571959fa2f81c5fc48031`
