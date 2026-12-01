# A303656 independent audit · Wave 217

[Source map](source-map.json) · [Scope, priority records and dependency graph](scope.json) · [Receipt index](receipt-index.json)

| PR | Audit result | Exact scope |
|---|---|---|
| #2046 | All-depth dyadic cluster proof and alternate norm determinant | A genuine signed septic must have positive sextic sign and \(16\mid D\). The controls use local ordinates or local square conditions. |
| #2047 | Exact split-fiber equivalence and independent residue and divisor checks | The named cover family with \(k\equiv\pm3\bmod25\). The neighboring split control is off orbit and outside the coefficient class. |
| #2048 | Double-quotient proof, both bounded searches, and stronger height bound | The same family, with \(k^{29}>(4Z)^{12}\) for a split frozen fiber. Its exact integral split control is off orbit. |
| #2049 | Fourteen literal targets reconstructed from pinned addresses and the compiled census rerun | Five physical rows in two tested plus-body families with the 49-factor minus menu. No global six-row conclusion. |

## Genuine dyadic cluster and local controls

Let \(P=DS\) be the primitive numerator of a genuine signed septic. #2044 leaves \(P\equiv-U^2\bmod4\), where \(U(1)\) is even and \(U\) is a nonzero binary polynomial of degree at most three. The monic Hensel factor \(B\) containing all roots reducing to 1 has degree \(2k\), where \(k=v_{X-1}(\bar U)>0\). This argument applies to a nonmonic \(P\): Hensel lifting of the monic distinguished factor gives \(P=BR\) with \(R\) integral and \(\bar R(1)\ne0\). If \(U=V U_0\) with \(V\) the monic distinguished factor, write \(B=V^2+2E\bmod4\) and \(R=-U_0^2+2F\bmod4\). The comparison modulo 4 gives \(\bar V^2\mid \bar E\bar R\); the factors are coprime and \(\deg E<2k\), so \(B\equiv V^2\bmod4\).

At the simple rational sextic place \(\beta_0=t+d\), \(d\equiv108\bmod128\), the quotient \(K=GJ(X-t)/(X-\beta_0)\) is integral and a unit throughout the cluster. Its resultant with \(B\) is \(1\bmod4\) by the squared factor congruence. Also \(R(\beta_0)/R(t)\equiv1\bmod4\). A negative global sign would make the normalized unit of \(B(\beta_0)/B(t)\) equal to \(3\bmod4\), giving the same nonsquare unit in the cluster norm \(B(t)B(\beta_0)\operatorname{Res}(B,K)\). An actual ordinate forces this norm to be square, excluding that sign at every denominator depth. The separate sextic place at infinity forces the negative sign at \(v_2(D)=2\) by #2044, so every genuine support has positive sign and \(v_2(D)\ge4\). The result rules out the inherited negative-sign depth-eight branch at 7 and the negative-sign six-outer-root branch at 31.

I lifted the denominator-20 control's cluster by linear Hensel steps, using the inverse of its monic quotient in the binary residue algebra. A multiplication determinant recovers \(B=[105429,48122,1]\bmod2^{19}\) and norm valuation 8 with normalized unit 3 modulo 8. The control passes the stipulated local \(G\)-square and the two rational sextic conditions at 2. Its cluster ordinate fails. The two positive rational abscissae separately give local \(H\)-profiles \((8,1),(10,1)\) in valuation and odd unit. They certify an actual dyadic local cluster rather than a genuine global septic support.

## Split fibers and the second quotient

For \(c=(k^2-9)/5\) and \(Y^2=4k^2Z^2+5-c^2\), the identity \(W=(10Z^2-c)^2+Y^2\) is exact. The radicand has a simple quartic numerator under Pell substitution, so this is a nontrivial quadratic cover. On the frozen orbit \(Z\equiv8\bmod10\). In the named coefficient class the radicand is \(4\bmod5\); a \(K\)-square must then be a rational square, since the other rational squareclass made square in \(K\) has odd 5-adic valuation. The exhaustive mod-32 and mod-5 check verifies that the 2-adic square condition is exactly \(k\equiv2\bmod4\). At that parity, \(Y\) is even, \(M=(c^2-5)/4\) is odd, and integer splitting is equivalent to positive odd factors \(ef=M\), \(e\le f\), with \(e+f=2kZ\). Reduction modulo \(k/2\), followed by the parity upgrade, gives \(k\mid25e^2-11\). In particular \(3\mid k\) is forbidden despite admissible locally square examples. With \(e\ge\sqrt{k+11}/5\), \(e\le \sqrt M<k^2/10\) and \(M<k^4/100\), the divisor sum gives \(k^5>400Z^2\).

#2048 uses \(s=(25e^2-11)/k\). Its oddness and the \(k\)-class give \(s\equiv13,37\bmod50\). Multiplying the divisor-sum equation by \(25e\) and cancelling \(k\) gives \(50Ze=k^3/4-9k/2+s\). Clearing \(4s^3\) after substituting \(ks=25e^2-11\) gives \(e\mid G(s)=4s^4+198s^2-1331\). For \(h=G(s)/e\), the relation \(25G(s)^2-11h^2\equiv0\bmod s\) gives \(s\mid11(25\cdot11^5-h^2)\). The right side is nonzero. Conversely, with the coefficient and positivity checks, exact \(Z\) from the full sum gives the original two factors and hence the square identity. When \(11\mid k\), the first relation gives \(11\mid e\) and numerator valuation one, so \(11\nmid s\). That contradicts \(e\mid G(s)\).

Writing \(B_0=25\cdot11^5\), the second relation implies \(s\le11(B_0+h^2)<7000^2h^2\). Since \(G(s)<6s^4\) at \(s\ge13\), \(e<42000s^{7/2}\). The inequality \(k<25e^2/s\) and the exact \(25\cdot42000^2<8^{12}\) give \(s>k^{1/6}/64\) and \(e>k^{7/12}/40\). Substitution into the original divisor sum gives \(Z<k/20+k^{29/12}/5\le k^{29/12}/4\), proving the strict bound.

The alternate search enumerates prime-factor divisors and tests \(e\mid M\) and the original sum directly. It reproduces the unique \(h\le100\) hit \((25,80513,6723323725049111855,14035957519844082764523409798511278)\). The reconstructed \(Z\equiv6\bmod10\) and \(250Z^2+1\) is nonsquare. For \(s\le200\), the lone preliminary candidate \((37,25,422)\) also fails the original product since \(M\bmod e=5\). The second-quotient gate independently rejects the earlier \(k=22,e=11,s=137\) control. There is no new frozen split.

## C3 physical targets and scoped census

The pinned #2049 receipt supplies all fourteen witness addresses. Each was decoded independently from the mixed-radix minus coordinates and the pinned plus shelf. The validator checks actual divisor quotients, both heads, ordinary height, both original squared Gaussian-length identities, every prime-square row and all 42 inert predicates. The complete profile of each positive is \(73,1181,29,53,5301533\). The fourteen tags are distinct and differ from earlier tag 465571739. The explicit negative 2751798427 retains the additional physical row 5501, misses 53 at the prime-square read for label 4, and fails inert 7.

The full pinned census uses the original 29-block plus catalog on the two stated cosets, with both allowed base signs and the 49-factor minus menu. It reports 744 projected pairs, 678 with exactly four base rows and 66 with exactly five. There are zero six-base profiles in these tested families. The fourteen inert-passing positives break down as \(3,5,3,0,3\) across the five trace cases. Together with the inherited #2003/#2018 seven 956353-profile targets and #2036's one earlier complementary target, the certified inventory has **22 distinct original \(D=1\) five-row targets**. The historical seven use a different complete physical profile. The census excludes six only in its listed families.

## Replay and retained records

Run `python3 -B check.py` to check the manifest, Git blobs, and recorded receipts. Use `python3 -B check.py --full` to reproduce the nine command receipts, including a temporary C++17 build for the compiled C3 census and SymPy for the dyadic and independent quotient checks.

#2050 was visible during this audit and remains queued. The #367, #356, #693 and #765–774 priority scopes are unchanged. The #1529 asymptotic caps remain 224.202027299178 ppm overall and 226.886965867679 ppm per fixed mod-216 slice. The #1629 effective overall cap remains 224.202377299180 ppm at \(2^{2^{328}}\). H91 remains at protected 9/47/e73. The true zero rate and literal \(C,T\) remain open.
