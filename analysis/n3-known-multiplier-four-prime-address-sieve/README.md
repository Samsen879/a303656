All four primes dividing the known multiplier \(D\) admit an exact exponent-address sieve. It requires only modular exponentiation and applies at arbitrary exponent height. On the literal assignment with only \(37\) on the \(Y\) side, I found separate infinite families rejected at \(5\) and at \(39929\), and an infinite family passing all four \(D\)-prime tests. Each family has infinitely many tuples inside the real size cone. Thus the \(D\)-prime tests alone cannot close this assignment.

### Exact sieve

Use the literal \(n=DC\), \(L=n+r\), and the signed factors \(X=W-U,\ Y=W+U\), with \(XY=rk\). Put \(R=X/Y\) and \(s=n/r\). The single polynomial
\[
F(R)=4sR-(R-1)^2
\qquad\text{satisfies}\qquad
V^2=\frac{Y^2}{4}F(R).
\]
At each \(p\mid D\), \(X,Y,r,k\) are units. The local bridge has an integral ordinate exactly when \(F(R)\) is a square in \(\mathbb Q_p\). Such an ordinate supplies a valid local \(\delta\) profile for the Gaussian CRT, because \(U+iV\) has norm \(nk\) and the valuations at \(p\mid D\) are known. The global lattice norm test still has to be satisfied.

| Prime | Exact test |
|---|---|
| \(39929\) | Pass iff \(R\not\equiv1\bmod39929\). At a collision, \(v_{39929}(F)=1\). Away from a collision the residue is a nonzero square, since \(-1\) is a square. |
| \(7\) | Pass iff \(R\bmod49\in\{8,15,36,43\}\). The reduction forces \(R=1+7z\), and \(F/49\equiv5-z^2\bmod7\). This is a nonzero square exactly at \(z\equiv\pm1,\pm2\). |
| \(5\) | Pass automatically when \(v_5(R-1)<5\). Otherwise write \(R=1+5^5z\) and \(u=s/5^{10}\). The reduced polynomial \(g(z)=F/5^{10}=4u(1+5^5z)-z^2\) has reduction \(1-z^2\). The residue \(z=0\) passes and \(z=\pm2\) fails. In either branch \(z\equiv\epsilon=\pm1\), let \(\rho_\epsilon\) be its unique Hensel root. Pass exactly when \(z=\rho_\epsilon\), or \(v_5(z-\rho_\epsilon)\) is even and its leading digit is a nonsquare. The other factor contributes the nonsquare unit \(-2\epsilon\bmod5\). |
| \(2\) | Let \(h=v_2(R-1)\). The cases \(h<4\) and \(h=5\) fail, and \(h\ge6\) passes. For \(h=4\), put \(R=1+16z\), \(u=s/64\). Test the valuation and odd unit modulo \(8\) of \(F/256=u(1+16z)-z^2\). Its two roots are \(8u\pm\sqrt{u(1+64u)}\) in \(\mathbb Z_2\), one in each odd class modulo \(4\). This gives a two-branch lifting test at arbitrary depth. |

The lifting tests terminate on rational \(R\). The discriminant of \(F\) is \(16nL/r^2\), with valuation one at \(39929\), so \(F\) has no rational zero.

### Exponent addresses and literal controls

Write
\[
R=(d/e)\,37^{\epsilon_a a}41^{\epsilon_b b}
       q^{\epsilon_c c}P^{\epsilon_f f},\qquad q=67362697,
\]
with sign \(+1\) on the \(X\) side. The logs of \((37,41,q,P)\) to base \(3\) modulo \(39929\) are \((15715,8712,10749,19626)\). Since \(10749\) is coprime to \(39928\), **every assignment and every choice of the other exponents gives exactly one forbidden \(c\bmod39928\)**. The same \(q\) generates the units modulo \(5^j\) for every \(j\), by its order modulo \(25\). This turns the two \(5\)-adic branches into exponent-address lifts as well.

For the literal assignment \(e=37,\ b=13,\ f=1\), use \(M=1497300000\) and \(a\equiv1\bmod M\).

| \(c\bmod M\) | \(R\bmod64\) | \(R\bmod49\) | \(R\bmod15625\) | \(R\bmod39929\) | Verdict |
|---:|---:|---:|---:|---:|---|
| 151286973 | 1 | 15 | 1 | 13232 | All four pass |
| 112436973 | 1 | 15 | 1 | 1 | Rejected at \(39929\) |
| 301016973 | 1 | 15 | 6251 | 13232 | Rejected at \(5\) |

Each row has infinitely many positive \(a,c\) with \(R\) in any open interval around \(1\). Indeed \(\log37/\log q\) is irrational by unique factorization. Varying \(a,c\) by multiples of \(M\) gives an irrational rotation modulo \(M\log q\), and both exponents can tend to infinity. The signed size inequality is \(r(R+2+R^{-1})\le4L\), which holds in an open interval around \(1\).

There is also an exact address-density calculation. With \(a=1,b=13,f=1\) and \(c\equiv117\bmod168\), the \(2\)- and \(7\)-tests pass throughout. The \(39929\) veto occupies \(1/713\) of this progression. The \(5\)-adic near ball \(R\equiv1\bmod3125\) occupies \(1/625\). Inside it the passing fraction is \(1/5+(2/5)(1/12)=7/30\), since in each root branch the conditional probability of positive even valuation is \(1/6\), and half its leading digits qualify. The remaining periods are powers of \(5\) and the coprime odd factor \(713\), so CRT gives joint passing density \(6666812/6684375\). This density concerns the exponent progression, without a real-size restriction.



Run `python3 verify.py` for the exact prime orders and liftable control classes. These are necessary and sufficient only for the indicated local ordinate at the four primes in the known multiplier; they are not a replacement for the Gaussian global test #2188 or a decision of literal C. The density has no size truncation.
