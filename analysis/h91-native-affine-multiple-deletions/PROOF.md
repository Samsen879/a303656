# Exact cubic orientation for native H91 affine position constraints

This combines four affine faces and two disjoint single-prime-deletion families in the two literal full blocks. The ordered roots and original common precision are kept. Antecedent: #2553.

### Exact deletion criterion


Use the original $d=S/(657\cdot275g)$, $g=\gcd(E,S)$, and the same ordered roots at the same common precision $p^\ell$. Let $H_*=-\lambda^{576}$, $G=G_0^9$, $x^9=G^A$, and $y^9=G^B$. The signed Pell anchor gives $H_*^2=G_0$ and $x^{3d}=y^{3d}=H_*^{3d}=\omega$, where $\omega$ has order three.

For $\rho=x^ry^t/H_*^k$, put $J=2rA+2tB-k$ and $s=d/\gcd(d,J)$. Then $\rho^9=G^{J/2}$, with division by two modulo $d$, and $\rho^{3d}=\omega^{r+t-k}$. Since $3\nmid d$, these give the exact order
$
\operatorname{ord}(\rho^3)=s\,3^{[r+t-k\not\equiv0\pmod3]}.
$
Consequently, deleting $h\mid d$ puts $\rho^{3h}$ in cubic torsion **exactly when $s\mid h$**. The original anchor then selects the linear or quadratic factor. Two distinct single-prime deletions for the same word can both pass only if $s=1$. This is a unit-group criterion through the original depth. An arithmetic unit certificate is still needed to exclude a selected family.

For $h=37$ and $(r,t,k)=(-4,2,1)$, the linear branch excludes
$
-8A+4B\equiv1\pmod{d/37}.
$
The two norms against the literal signed period $D_{15gd}(38)-1$ each have 1,341,871 bits and gcd 1. Every right side $1+jd/37$, $0\le j<37$, occurs in the formal primitive stock model. Combining this face with the earlier $-2A+4B\equiv1\bmod d/29$ would force $6A=0\bmod13$, contradicting primitive stock.

At the same native $p=8566145281$, the old and new words leave residual orders 29 and 37, respectively. The new degree-111 trace matches at $4518005632\bmod p$. Using deletion 29 for that word gives unequal degree-87 traces $2105260870$ and $1198884842$. The exact next digit of $\rho^{111}-1$ after division by $p$ is $2258200142$. This control uses genuine native roots and signed depth one, with different raw labels from the literal full blocks. **$H_B$ remains unknown.**


### Replay

Run: `python3 -I -B native.py`, then `g++ -O3 check.cpp -lgmpxx -lgmp -o /tmp/a303656-h91-affine-check`, then `python3 -I -B native.py --emit | /tmp/a303656-h91-affine-check`. The eight rows are deletion index, first literal label, branch, norm bit length, and exact gcd. The no-deletion linear branch covers one of the four original faces; its quadratic branch covers the other three. The frozen prior for the literal E,S is h91_crossphase.py at commit 8533b1f43f34666b5a2f88700a3ab332e9ac614f (blob 4985c252c37bfb4090b4bb97bfccc45a3e86d523).
