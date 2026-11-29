For the explicit family \(H_m=3^{2m}+5^{2m}\), I proved a modulus obstruction for certificates that use a small unrestricted panel, then add rows whose target residue is zero modulo their prime or whose actual rejection set is bounded. For a fixed panel and a fixed bound on the rejection sets, the optimal logarithmic modulus cost in this class is \(\Theta((\log H_m)^2\log\log H_m)\), the same order as private assignment.

There is also a constructive comparison. On \(m\equiv1\pmod{252}\), a single legal mod-49 row rejects a fixed positive fraction of the earlier shifts, including shifts protected at two arbitrarily deep seed rows. Completing this certificate with private assignments gives a strict constant-factor modulus saving over an assignment that buys a distinct prime for every earlier numerical shift. The prior unrestricted grouped construction gives a stronger asymptotic rate.

## Uniform obstruction for deep zero-residue rows

A certificate chooses one residue \(a_p\bmod p^{e_p}\) per prime. It must allow \(a_p-H_m\) to be a sum of two squares modulo every row and reject every distinct earlier numerical shift \(h=3^c+5^d<H_m\) in at least one row. Write \(M=\prod_p p^{e_p}\). Odd split primes impose no restriction, so only \(2\) and inert primes \(p\equiv3\pmod4\) enter the proof.

Fix a finite set \(T\) of inert primes. At \(2\) and \(T\), allow arbitrary legal residues and depths, even choices depending on \(m\). At other inert primes, allow any number of rows with \(a_p\equiv0\pmod p\), with arbitrary higher digits. Every remaining row may reject at most \(K\) distinct shifts in the rectangle
\[
\mathcal R_m=\{9^u+25^v:m\le u<m+\lfloor m/4\rfloor,\ 0\le v<\lfloor m/2\rfloor\}.
\]
The cutoff \(K\) applies to the actual rejection set, including incidental hits.

All shifts in \(\mathcal R_m\) are earlier than \(H_m\). Indeed \(9^5<25^4\) and \(5<9\). They are distinct because the gap between different \(9^u\) terms exceeds \(25^{m/2}\), the entire range of the other summand. Each is a primitive sum of two squares with coordinates \(3^u,5^v\). No inert prime divides any of them. Consequently **every row with \(a_p\equiv0\pmod p\) keeps the entire rectangle**, whatever its depth.

Here is the quantitative protection against the unrestricted seed rows. Define
\[
\begin{aligned}
B&=\operatorname{lcm}_{p\in T}\operatorname{ord}_p(25),&
s_p&=v_p(25^B-1)\quad(p\in\{2\}\cup T),\\
P&=\operatorname{lcm}_{p\in(\{2\}\cup T)\setminus\{3\}}
          \operatorname{ord}_{p^{s_p}}(9),&
D&=B\prod_{p\in\{2\}\cup T}p^2 .
\end{aligned}
\]
Use \(B=1\) for empty \(T\). Put \(j_2=1\), and put \(j_p=p(p-1)\) for even \(s_p\) and \(j_p=p-1\) for odd \(s_p\) at odd primes. Set \(J=\prod j_p\). For every legal seed tuple, at least
\[
W_m=
\left\lfloor\frac{\lfloor m/4\rfloor}{P}\right\rfloor
\left\lfloor\frac{\lfloor m/2\rfloor}{D}\right\rfloor J
\]
distinct shifts survive all its rows, provided \(2m\ge s_3\) if \(3\in T\).

To see this, choose \(u\equiv m\pmod P\) and vary \(v=m+Bt\), interpreting the latter as a congruence and taking nonnegative representatives. At \(3\) both first summands vanish modulo \(3^{s_3}\). At the other seed primes they agree modulo \(p^{s_p}\). Thus the two remainders initially agree through depth \(\min(e_p,s_p)\). The binomial expansion shows that varying \(t\bmod p^2\) fills the entire coset for the next two digits. More explicitly, for \(g=25^B\), \(v_p(g^{p}-1)=s_p+1\) and \(v_p(g^{p^2}-1)=s_p+2\). This holds at \(2\) because \(s_2\ge3\). Hence \(g\) generates the subgroup \(1+p^{s_p}\mathbb Z\bmod p^{s_p+2}\). Multiplication by the unit \(25^m\) preserves bijectivity.

At an odd inert prime, a nonzero remainder modulo \(p^e\) is legal exactly when its valuation is even. If its valuation is already decided at depth \(s_p\), every choice works. If the low part is zero and \(s_p\) is even, the \(p(p-1)\) choices giving valuation \(s_p\) work. If \(s_p\) is odd, the \(p-1\) choices giving valuation \(s_p+1\) work. At shorter depths these choices either still work or truncate to zero. At \(2\), a nonzero remainder of valuation \(v\) is legal if only one odd-unit bit is visible or if its odd part is \(1\bmod4\). A zero low part can be lifted to \(2^{s_2}\bmod 2^{s_2+2}\). A nonzero low part can require at most one further bit to settle the odd part. Thus at least one of the four choices works, uniformly in the final depth.

The odd-prime rule follows by dividing both square coordinates by \(p\) whenever their sum of squares is zero modulo \(p\). Every unit is a sum of two squares modulo \(p\) by intersecting two sets of size \((p+1)/2\), and a nonzero coordinate lifts. At \(2\), division by \(1+i\) reduces the norm valuation by one whenever the coordinates have the same parity. An odd unit \(1\bmod4\) can be written modulo any power of \(2\) as a square plus \(0\) or \(4\), using that units \(1\bmod8\) are squares. This gives the stated finite-precision rule.

The \(t\)-choices combine on the distinct moduli \(p^2\). For each permitted \(u\), there are at least \(J\) allowed classes of \(v\bmod D\), all keeping the *same* seed tuple. Counting complete periods in the rectangle proves \(W_m\).

At least \(R=\lceil W_m/K\rceil\) other rows must then reject something in \(\mathcal R_m\). Each has exponent at least two, and the primes are distinct, so
\[
\boxed{\log M\ \ge\ 2\log(R!).}
\]
For fixed \(T,K\), this is \(\Omega_{T,K}(m^2\log m)\). Matching order is attainable within the class. For each earlier \(h\), assign a distinct inert \(p\) that divides none of \(H_m-h\) and \(h'-h\) for the other earlier shifts \(h'\). Use \(a_p=h+p\bmod p^2\). There are \(O(m^2)\) earlier shifts and each nonzero difference excludes \(O(m)\) primes. Thus primes from an initial list of \(O(m^3)\) inert primes suffice, even with the requirement of no incidental hits. Their logarithms are \(O(\log m)\). [Bennett, Martin, O’Bryant and Rechnitzer, Corollary 1.6](https://arxiv.org/pdf/1802.00085#page=6)

Two consequences give the scope of the obstruction.

- **A growing unrestricted panel.** If \(T\subseteq[3,Y]\), then \(\log(PD)=O(1+Y^2/\log(2Y))\). To obtain this, put \(b_p=\operatorname{ord}_p25\mid p-1\). Elementary lifting gives \(s_p=v_p(25^{b_p}-1)+v_p(B)\) at odd \(p\), and \(s_2=3+v_2(B)\). Bound \(\operatorname{ord}_{p^{s_p}}9\) by \(p^{s_p}\), and use \(\log B\le\sum_{p\in T}\log(p-1)\). The resulting bound is \(O(1+\sum_{p\in T}p)\). If \(Y^2/\log(2Y)=o(\log m)\) and \(K=m^{o(1)}\), the exact count still forces \(\log M\ge m^{2-o(1)}\). [Prime-counting bound in Corollary 1.6](https://arxiv.org/pdf/1802.00085#page=6)
- **Unrestricted high primes in place of a rejection cap.** Fix \(T\) and allow arbitrary nonzero residues outside it only at \(p\ge Y\). Apply the same proof to the rectangle with index \(w=\min(m,\lfloor\log Y/(2\log25)\rfloor)\), retaining the seed congruences relative to \(m\). Its shifts are below \(2\sqrt Y<Y\) for \(Y>4\). Each high prime rejects at most one of these distinct integers, since rejection requires equality modulo \(p\). For \(m,Y\to\infty\), this forces \(\log M=\Omega_T(\min(\log H_m,\log Y)^2\log Y)\). In particular, \(Y=H_m^\eta\) with fixed \(\eta>0\) costs \(\Omega_{T,\eta}((\log H_m)^3)\). This order is sharp within that high-prime scheme by using distinct private primes in \([Y,2Y]\), where the available primes outnumber the \(O(m^3)\) exclusions at each step. [Prime-counting bound in Corollary 1.6](https://arxiv.org/pdf/1802.00085#page=6)

## A nonzero row that escapes the obstruction

Take \(m\equiv1\pmod{252}\) and consider the subrectangle with
\[
u\equiv0\pmod{84},\qquad v\equiv85\pmod{252}.
\]
The following congruences hold throughout it for sufficiently large \(m\).
\[
H_m-h\equiv8\pmod{32},\qquad H_m-h\equiv9\pmod{27},\qquad
h\equiv26\pmod{49},\qquad H_m\equiv6\pmod7 .
\]
The first two follow from the actual powers of \(9,25\). The third uses \(9^{21}\equiv25^{21}\equiv1\pmod{49}\). Therefore these shifts survive the \(2\)- and \(3\)-rows centered at \(H_m\) at **every depth**. They also survive every inert row with zero residue modulo its prime. But the legal row \(a_7=33\bmod49\) rejects them all, with \(v_7(a_7-h)=1\).

The subrectangle contains \(G_m=m^2/169344+O(m)\) distinct shifts. If \(N_m\) denotes the total number of distinct earlier shifts, then \(N_m\le(3m+1)(2m+1)\) and \(N_m\gg m^2\). Complete the mod-49 row with private assignments for the at most \(N_m-G_m\) remaining shifts. For this construction incidental hits are allowed. For each shift one need only avoid the primes already used and the \(O(m)\) prime divisors of its difference from \(H_m\). The first \(N_m+O(m)\) inert primes therefore suffice. The resulting modulus satisfies
\[
\log M\le 2(N_m-G_m)\log N_m+O(N_m\log\log N_m).
\]
Any assignment buying a distinct prime for every earlier numerical shift costs at least \(2\log(N_m!)\). Since \(\liminf G_m/N_m\ge1/1016064\), the displayed construction costs at most \(1-1/4000000\) times that private-assignment minimum for all sufficiently large \(m\equiv1\pmod{252}\). The certificate residues are simultaneous by CRT. The comparison concerns the modulus of a constructed class. It supplies no height bound for a first integer in that class and no claim about a prescribed target. [Prime-size bound in Corollary 1.6](https://arxiv.org/pdf/1802.00085#page=7)



## Replay

Run `python diagonal_rectangle.py` for the exact deep seed and small full-certificate controls.
