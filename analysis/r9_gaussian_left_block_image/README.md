# Reduce all Gaussian left-block descents to one variable

Work over $G=\mathbb Z[i]$. Let odd $C>1$ have a verified three-square decomposition $C=N(a)+b^2$, $a=X+iY$, with $\gcd(C,b)=1$. For a nonzero left block $(u,v)$ define
$$
A=au-bv,\quad B=bu+\bar a v,\quad L=N(u)+N(v),\quad d=\gcd_G(A,B).
$$
In the right multiplication convention the second component is $As+B\bar r$. Its entire kernel is $(r,s)=(\overline{(A/d)k},-(B/d)k)$ and the surviving first component ranges over $z_0G$, where $z_0=CL/\bar d$. This follows from coprimality of $A/d,B/d$ and $N(A)+N(B)=CL$.

Write $\delta=\gcd_G(C,z_0)$ and $\eta=C/\delta$. Formula #181 gives $\tau_C(z_0)=C/N(\eta)$; for any further nonzero right multiplier $w$,
$$
\tau_C(z_0w)=\frac{C}{N(\eta)}N(\gcd_G(\eta,w)).
$$
Indeed after the common factor $\delta$ is removed, $z_0/\delta$ is relatively prime to $\eta$. The generator is the best right-block descent.

## The complement is primitive

First divide out $\gcd_G(u,v)$. The inverse equations $Cu=\bar a A+bB$ and $Cv=-bA+aB$ imply $d\mid C$. Consequently $\eta$ is associated to $\bar d/\gcd_G(\bar d,L)$. If $r_0=\gcd(\Re d,\Im d)$ then $r_0\mid C$ and $bv=au\bmod r_0$, so $b^2 L=CN(u)=0\bmod r_0$ and $r_0\mid L$. This cancels the entire rational content of $d$; $\eta$ is primitive. Restoring a common left factor $e$ replaces $z_0$ by $ez_0$, so only removes factors from $\eta$. Because $C$ is odd, $N(\eta)$ can contain only the rational split primes of $C$. It also divides $C$ by #181.

If $\gcd(C,bY)=1$, the real one-variable left block $(1,t)$ realizes every such divisor. For this block
$$
d=\gcd_G(C,X-bt+iY).
$$
Indeed $bB=C-\bar a A$, and $b$ is invertible modulo $C$. The imaginary component is coprime to $C$, so there is at most one Gaussian orientation at each split prime and $N(d)=\gcd(C,N(X-bt+iY))$. The same orientation cannot divide $1+t^2$: modulo it that would give both $a=bt$ and $\bar a=bt$, contradicting $Y$ invertible and odd characteristic. Thus no additional cancellation in $\eta$ occurs. Equivalently,
$$
N(\eta)=\gcd(C,w^2+1),\qquad w=(bt-X)Y^{-1}\bmod C.
$$
The map in $t$ is a permutation, and simple roots of $-1$ at split primes, their lifts, and CRT realize every requested truncated exponent. Inert primes give none. This is an exact attainable-value description, not an algorithm to recover the split part quickly.

For two or more normalized complements, the combined ideal can be fed back to #181 if and only if $N(\operatorname{lcm}_G(\eta_i))\mid C$. The common divisor of the corresponding $\delta_i$ is associated to $C/\operatorname{lcm}_G(\eta_i)$. Thus opposite orientations at a split prime can both appear in a successful combination only when its square divides $C$.

## Reproduction

Run `python3 replay.py`. It verifies the original rank-seven three-square decomposition directly, two entire no-descent non-perpendicular examples on that same cofactor, good and bad ideal combinations, and complete one-variable periods plus bounded arbitrary-left holdouts for six other small moduli. No two-square certificate or odd inert factor for the original rank-seven cofactor has been found: **UNKNOWN**.
