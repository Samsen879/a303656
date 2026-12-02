The additional base-3 cut gives a strict whole-window bound for **every real \(X\ge 2^{769\,856\,518}\)**. The independent safe and physical scalers passed at that same onset.

| Scaler | Strict A303656 exception ceiling in \((X,2X]\) |
|---|---:|
| Physical moment | **8.7931423271211275%** |
| Safe moment | 8.7961927757742130% |

This lowers \(\log_2 X_0\) by \(67{,}677{,}266\). The tighter \(8.1863289781211298\%\) physical ceiling still applies from \(2^{837\,533\,784}\). The denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\), with both shifted physical endpoints and all original label multiplicities.

### Exact cut and new conductor payment

Starting from the previous two-reservoir modulus \(Q'\), take
\[
D_+=L_3(25800)/L_3(24400).
\]
Strip from \(D_+\) every prime tower supported on \(L_3(24400)\), **the full \(L_5(10000)\)**, or \(q_{2^{29}}\). Call the remaining integer \(R_+\), and use \(Q''=Q'/R_+\). Protecting the full base-5 reservoir ensures that a removed prime has no additional base-5 depth in \(Q'\).

For \(p\mid R_+\), \(24400<\operatorname{ord}_p3\le25800\) and \(\operatorname{ord}_p5>10000\). At every retained depth \(p^e\) in the original base-3 reservoir, the order is the order modulo \(p\) times a power of \(p\). Since every reservoir index is below \(p\), that multiplier is one. Thus the full depth in \(Q'\) is exactly the depth in \(D_+\). The cut removes entire towers, including any exceptional lifted depths. The inert prime \(540092867\), with orders \(25643\) and \(540092866\), exercises the new removal. The inert prime \(81944351\), with base-3 order \(24461\), is protected by the prime cutoff.

The cyclotomic and Möbius constructions agreed as integers on \(D_+\). The exact strip gives
\[
\operatorname{bitlength}(D_+)=33859934,\qquad
\operatorname{bitlength}(R_+)=33838634.
\]
The preceding modulus enclosure then gives \(384928025<\log_2 Q''<384928028\). The chosen onset supplies the 231-bit lattice reserve. The same modulus would need \(\log_2 X_0>769856510\) for the inherited 230-bit guard, leaving eight bits between that necessary condition and this certificate. 

The new omitted conductors are exactly \(d\mid Q'\) with \(\gcd(d,R_+)>1\). Assign each to its least prime in \(R_+\), then enlarge to all powers of that prime and all coprime cofactors. For the new primes, the saturation bound uses \(H=24400\), \(V=48H\), and the same \(c_*=493/200\) and \(\lambda=200/191\). In the adaptive range the active dimension parameter exceeds 200. The floor bounds \(159/200\) and \(319/200\) on the two dimensions still give
\[
\frac1{(159/200)(319/200)}+\frac85\lambda<c_*.
\]
The resulting singular term is bounded by
\[
\frac{241}{1000\,m^{2/3}\sqrt h}\,
z\!\left(\frac{\lambda\,10001\sqrt h}{4p}\right),
\qquad z^2+\eta z^3=1.
\]
Above \(V\), the ratio \(h^{1/6}z\) increases in \(h,p\). At \(h=V,\ p=2^{29}\) it exceeds \(10.2\cdot0.995\), enough to cover the single-coset coefficient \(487/200\). The affine term stays \(2\lambda/p\). The cofactor bound \((891/3700)(\log a+3)\) applies because \(\log a>10\) and \(1.099+21056/24400<2\). The same 512-panel prime-rank calculation, now with the new band’s exact bit bound, charges **12560791574484172** units of \(10^{-24}\). The complete tail is **375913635795596043** in those units. 

### Lower diagonal guard and physical support

For distinct equal labels, orient \(u>u'\), \(v<v'\), and put \(r=u-u'\), \(s=v'-v\). The literal equality gives \(u'=v_3(5^s-1)\) and \(v=v_5(3^r-1)\). Those valuations restrict each of the two smaller coordinates to at most \(\log c+2\) choices. Fixing those coordinates leaves at most the shorter axis length many pairs. Counting both orientations gives the same collision ratio \(1+20(\log c+2)^2/(9c)\) for \(c\ge2^{28}\). Both its correction and \(32+240/c\) decrease there. At \(2^{28}\), the directed diagonal coefficient is below \(61/10\), so the charged coefficient \(7\) still holds. At the new left endpoint \(528287498<c<528288261<2^{29}\), and the base-5 nominal length exceeds \(2^{28}\).

The smooth-prefix transient now uses \(1/24401\), since \(L_3(24400)\mid Q''\). The retained Euler bound carries over by inclusion. The full \(Q_I''\) is formed from every inert prime of \(Q''\); all removed primes exceed \(2^{29}\), so the signed low support and marked depths are retained. The same signed test at the shorter literal prefixes gives low payments `68020556200317` and `43851050408272`. The AP reserve is \(322640259/800>0\).



Reproduce all scalar and modulus-band assertions from the parent tree with `python3 -I -B a303656-stage-L20-ranked/replay_extra_band.py . full hex --verify-band`. Depends on the exact parent #2614.
