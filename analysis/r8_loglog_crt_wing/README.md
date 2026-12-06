# Wider unbounded local CRT panel with depth-aware transfer

This is a local exponent/Haar theorem, not an asymptotic for true sums of two squares. Fix any of the 36 phases $(c_0,d_0)\in\{0,1\}\times\{0,\dots,17\}$. A prime $p\ge5$ reads $3^{c_0}9^x+5^{d_0}(5^{18})^y$ modulo $m_p$ on the common profinite exponent space, where $m_p=p$ for inert and $p^2$ for split primes; the second term at $p=5$ is its eventual zero. Write $a_p,b_p$ for the two actual periods (take $b_5=1$), and $\ell=L(p)$ for the largest prime factor of their lcm. Let $U_F$ be the mass avoiding specified targets in all rows of a finite panel $F$, and $Z_F=U_F/\prod_{p\in F}(1-1/m_p)$.

Set $W_2=\{p:p<2L(p)^2\}$. Our larger panel includes $W_2$ plus all rows with $\ell\ge4096$ and
$$
p<\tfrac12\ell^2(\log\ell+\log\log\ell-2).
$$
Every target vector has strictly positive $U_F$ on each finite subpanel. With independent uniform targets, $\sup_F\mathbb E Z_F^{-1}<\exp(13/20)<2$. The same panel glued to the verified complete prefix through 35803 in #166 has reciprocal bound $<4/3$. These claims concern this specified panel, **not every prime**. The exact order certificate at $p=69920743,\ \ell=4099$ shows the extra log-log term really includes a row excluded by the half-log threshold $p<\tfrac12\ell^2\log\ell$.

## Fresh digits and cost

Process groups by increasing $\ell$. In a group first process rows reading only the $y$ coordinate at $\ell$, then those reading $x$. Within each class process increasing actual selected-axis $\ell$-depth. At each new depth reset the digit budget to $\ell$. Fix all other CRT coordinates, including all the prime-to-$\ell$ choices. Earlier groups do not read this digit, nor do earlier same-class smaller depths; earlier $y$-only rows do not read an $x$ digit. In a shared depth each earlier row excludes at most one digit, since its selected-axis multiplier has exact order $\ell$ on that digit. After $j$ such rows, there are at least $q=\ell-j$ available digits in each old nonempty fiber, and each specific row output has surviving-mass fraction at most $1/q$. This proves literal positive mass for any target vector when the group count $k_\ell<\ell$. The local-only step and the highest-global-digit step can both fail; the supplied actual order examples check each failure.

For a new target uniform modulo $m$, let $w_n\le1/q$ be its output mass distribution. The normalized update $R$ is $(1-w_n)/(1-1/m)$, so
$$
\mathbb E(R^{-1}\mid\text{past})\le1+c(m,q),\qquad c(m,q)=\frac{m-q}{m^2(q-1)}.
$$
Expand $(1-w)^{-1}=1+w+w^2/(1-w)$ and use $w^2/(1-w)\le w/(q-1)$. Charges are paid once per row. For a nonphysical row $p=1+2j\ell$ the cost is at most $1/[p(q-1)]$. A physical row $p=\ell$ has split modulus $\ell^2$, selected depth one and is first in its batch; its bound is $\ell^{-3}$.

For $W_2$ and $\ell\ge5$ the nonphysical indices satisfy $1\le j\le\ell-1$, and at least $\lfloor(\ell-1)/3\rfloor$ are divisible by 3 after returning to $p$. With one physical row allowed this still leaves a gap $\ge(\ell-2)/3$. The cost is at most $3H_{\ell-1}/[2\ell(\ell-2)]+\ell^{-3}$. The small cases $\ell=2,3$ are respectively empty and one row of cost $2/49$. The supplied exact rational sum plus integral tail proves total $W_2$ cost $<3/5$, and cost above $\ell=133$ less than $3697/69696$.

## Log-log enlargement without raising the certified cost

For $\ell\ge4096$ write $A=\log\ell>8$ and $T=A+\log A-2$. We have $A<T\le17A/16$ by maximizing $(\log A-2)/A$; its maximum is $e^{-3}<1/16$. For $X=\ell^2T/2$ the logarithm in [Montgomery–Vaughan, Theorem 2, equation (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) is
$$
\log(X/\ell)=A+\log(T/2)>T+1.
$$
The difference from $T$ is $2-\log2+\log(T/A)>1$. The theorem applies to the progression $1\bmod\ell$, with an initial positive endpoint tending to zero. Hence
$$
k_\ell\le1+\frac{\ell^2T}{(\ell-1)(T+1)},\qquad
\ell-k_\ell\ge \ell\!\left(\frac1{T+1}-\frac2{\ell-1}\right)\ge\frac{\ell}{2T}.
$$
Use $T\ge8$ and $\ell-1\ge A^3/6\ge8T$. Summing the nonphysical costs over $j\le\lfloor\ell T/4\rfloor$ gives at most $TH_{\lfloor\ell T/4\rfloor}/\ell^2+\ell^{-3}$. In fact $H_{\lfloor\ell T/4\rfloor}\le4A/3$, by $\log A\le A/3$ for $A\ge8$ and $1+\log(17/64)<0$. Thus the existing upper envelope $2A^2/\ell^2+\ell^{-3}$ still suffices; its total high cost is $<1654381/33538050<1/20$ by the supplied elementary integral certificate. Adding the low cost gives the claimed $13/20$ exponent bound.

For the prefix glue, take the subset of prefix rows with $L(p)\le133$. It reads no later group's coordinates. This small-prime group part has reciprocal expectation at most $10769/9040$ by #166 and conditional Jensen. Append any of the larger groups as above, then remove unwanted core rows by the same Jensen argument. With total tail cost at most $3697/69696+1654381/33538050$ the bound is less than $4/3$, using $\exp(u)\le1/(1-u)$ here. The core is the verified finite prefix, not any larger unsolved finite component.

Run each of `strict_extension.py`, `arbitrary_depth_crt_replay.py`, `w2_exact_certificate.py`, and `bt_endpoint_certificate.py` with Python 3. The first code verifies strict membership via rational logarithm intervals and exact orders; the other scripts verify depth and constant controls. None invokes a floating-point decision or a conjectural prime estimate.
