# Frozen H91 nonsquare signed twists: mod-3 and exact 5-adic chart exclusions

For true original C=Yb+5Ta, (D b²≡1 (mod 3)) forces both signed radicands to 2 modulo 3; in particular nonsquare twist D=7 with 3∤b is excluded throughout. The positive generator is (1,0) modulo 3 and both chart R lie in the zero class, so the original signed test gives -16 ≡2. No independent Pell exponents are identified.

**Both complementary branches have new all-index exclusions on the frozen H91 chart.** If \(v_5(D)=1\) and \(5\nmid b\), neither signed radicand is a rational square at any frozen index. Taking \(D=15\) gives \(Db^2\equiv0\pmod3\). Taking \(D=5\) and \(3\nmid b\) gives \(Db^2\equiv2\pmod3\). Both twists have nonsquare leading class in \(\mathbb Q(\sqrt{10})\).

### Exact chart and residue conditions

At \(n=E+St\), put \(Y=X_{n/2}\), \(T=Z_{n/2}\), and \(Z=2YT\). Keep \(C=Yb+5Ta\), and set
\[
u=D(2C^2-b^2),\qquad R_+=2+10u,\qquad R_-=\frac{200}{11}Z^2+8+10u.
\]
The native identity \(20C^2-10b^2=(a^2+10b^2)X_n+100abZ-a^2\) gives these chart values. The signed test uses
\[
F_s(R)=11R^2+s(200Z^2+36)R-16=(10J)^2,
\qquad R>0,\quad R\equiv2s\pmod{10},\quad 9R^2\le50W(Z)-16.
\]
The minus denominator is integral because \(12\mid E,S\) and the native generator returns to \((1,0)\bmod11\) after 12 steps. The two chart shapes and their residue hypotheses are recorded in the [#2345 proof excerpt](https://github.com/Samsen879/a303656/blob/refs/pull/2345/head/analysis/r5-p2-h91-signed-native-infinite-families/original_proof_excerpt.md). The original square test is stated in the [#2054 signed test](https://github.com/Samsen879/a303656/blob/refs/pull/2054/head/analysis/analysis/h91_literal_signed_norm_test/README.md).

Writing \(G_s=F_s(R_s)/100\), exact substitution gives
\[
G_+=1+8u+11u^2+(4+20u)Z^2,\qquad
G_-=4+14u+11u^2+(104/11+20u)Z^2.
\]
The frozen half orbit has \((Y,T)\equiv(1,4)\bmod25\). Hence \(u\equiv D(b^2+5ab)\bmod25\), and
\[
G_+\equiv7+13u+11u^2,\qquad G_-\equiv19u+11u^2\pmod{25}.
\]
When \(v_5(D)=1\) and \(5\nmid b\), the plus value is \(2\bmod5\) and the minus value has valuation exactly one. This proves the two complementary exclusions. The argument permits \(a,b,D\) to vary with \(t\) and puts no restriction on the auxiliary Pell exponent.

### Exact deeper result for \(D=7\)

For \(3\mid b\), the new 5-adic conditions are

| Condition | Plus sign | Minus sign |
|---|---|---|
| \(b\equiv\pm1\pmod5\) | Excluded | Excluded |
| \(5\mid b\) | Excluded | Local square density \(5/12\) for fixed \(a,b\) |
| \(b\equiv\pm2\pmod5\) | Requires \(b^2+5ab\equiv14\pmod{25}\), then local square density \(5/12\) | Square in \(\mathbb Q_5\) at every index |

The density comes from an exact digit law. For \(h=5^rv\), frozen powering gives
\[
\beta^{hS/2}\equiv(1,2v5^{r+2})\pmod{5^{r+3}}.
\]
Thus \(\Delta Y\equiv0\), \(\Delta T\equiv2v5^{r+2}\), \(\Delta u\equiv0\), and \(\Delta Z^2\equiv4v5^{r+2}\) modulo \(5^{r+3}\). Both constant coefficients of \(Z^2\) are \(4\bmod5\), so
\[
G_s(t+h)-G_s(t)\equiv v5^{r+2}\pmod{5^{r+3}}.
\]
When \(G_s(0)\equiv0\bmod25\), \(G_s(t)/25\) therefore permutes the index residues modulo every \(5^r\). Its square density is \(\sum_{j\ge0}2/5^{2j+1}=5/12\). This density holds for fixed coefficients and measures only the 5-adic condition.



Run `python3 verify.py h91_crossphase.py`. An independent root run authenticated the fixture and verified actual 9 positive and 47 negative original gates, e=73, both signed controls, plus all exact small-depth digits. The density claims are only local at 5 and for fixed coefficients, not global existence. The previously open tenth remains open.