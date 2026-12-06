The individual \(R\)-characters reduce to an exact binary linear system for the odd-valuation prime support of the literal 372-bit residual. The product character gives only the sum of its rows. I verified two matched controls where that sum agrees and the system gives opposite verdicts on every proper allocation. The literal \(R\) is composite, but I did not obtain its odd-valuation prime support or certify a proper allocation. **Literal \(C\) and the genus-16 target remain UNKNOWN.**

### Exact criterion for a proper \(R\)-allocation

Keep the original \(C\), and set
\[
P=39929,\quad A=1327,\quad B=2287,\quad Q=389178389,\quad
T=PC,\quad M=T-\lfloor\sqrt T\rfloor^2,\quad R=M/(3ABQ).
\]
This result concerns \([\gcd(X^2,C)]=[C]^f\), \(f\in\{0,1\}\), in the rational square-class group. It allows **arbitrary** allocations of the odd-valuation support of \(R\). Write \(\delta\delta'=\operatorname{sf}(R)\), with \(\delta\) assigned to \(X^2-TZ^2\) and \(\delta'\) to \(X^2-4TZ^2\).

Write \(t_\ell\) for the bit of \((\delta/\ell)\), so a nonsquare has bit 1. Solving the five previously verified character equations gives, over \(\mathbb F_2\),
\[
\begin{aligned}
\eta&=(-1)^{1+t_P+t_B}, & e+f&=1+t_P+t_B+t_A+t_Q,\\
b&=a+t_3+t_A, & c&=t_B+t_3+t_Q,\quad j=t_Q+t_3+t_A.
\end{aligned}
\]
Only \(a\) is free. Put \(L=3ABQ,\ D=3^aA^bB^cQ^j,\ G=\eta P^{e+f}\). At every prime \(p\) of \(\operatorname{sf}(R)\), \(T\) is a nonzero square because \(T\equiv\lfloor\sqrt T\rfloor^2\bmod p\). Thus \((C/p)=(P/p)\), which eliminates \(f\) from the residual test. The exact conditions there are
\[
\begin{cases}
(GD\delta/p)=+1 & p\mid\delta',\\
(-G(L/D)\delta'/p)=+1 & p\mid\delta.
\end{cases}
\]
They are sufficient for the two prescribed square classes **at these places**. The two factors have distinct simple roots modulo \(p\). Lift near a root of the assigned factor to prescribe its valuation and unit, while the other factor retains its unit character.

Encode \(\delta\) by its incidence vector \(x\). Let \(B(x)\) be the vector of residual bits above with \(a=0\), and put \(u=B(0)\). Then \(H x=B(x)+u\) is linear. In a row for \(p\), switching its assignment replaces the product over selected primes other than \(p\) by the complementary product and multiplies the scalar by \(-L\) in square class. The change is a fixed bit times \(x_p\). All five \(t_\ell\) are themselves linear in \(x\).

Changing \(a\) adds the vector \(v=((3A/p)_{\rm bit})_p\). For literal \(R\), the endpoint tags are \((0,0,0,1,1)\), which give \(H\mathbf1=v\). Therefore **one system \(Hy=u\)** tests both choices of \(a\), with \(y=x+a\mathbf1\). An allocation is proper exactly when \(y\) is nonconstant. The aggregate product gives \(\mathbf1^\mathsf{T}H=0\) and \(\mathbf1^\mathsf{T}u=0\). Consequently, if the system is consistent, it excludes every proper allocation exactly when
\[
u=v=0,\qquad \operatorname{rank}H=\#\{p:v_p(R)\text{ odd}\}-1.
\]
The required input is a certified list of the odd-valuation primes. Given that list, an exact square check on \(R/\prod p\) verifies completeness without factoring the square remainder. For a supplied unitary split \(R=R_1R_2\), there is also a cheaper rejection test before building the matrix. Evaluate \((GD R_1/R_2)\) and \((-G(L/D)R_2/R_1)\) as separate Jacobi symbols. Either \(-1\) vetoes that assignment.

### Exact controls and replay

The comparison blocks \(5\cdot3947\) and \(5\cdot6899\) have the same five tags and residue modulo 8 as literal \(R\). Literal \(T\) splits at each comparison prime. Both blocks pass the aggregate product for every allocation. The first admits both proper allocations at the tested places. The second rejects both, for either \(a\). These controls test the character system.


### Independent replay and scope

`python3 -B verify.py` replays matched-character synthetic controls with differing proper allocation verdicts. The exact criterion for literal R requires its certified odd-valuation support, which remains unknown. No literal C certificate or global rational point is asserted.
