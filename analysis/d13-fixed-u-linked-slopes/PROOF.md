# Fixed-U linked-slope criterion at 13

Put \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\) and \(S=(B+C)/2\).
Use the literal positive axes \(ab=A,\ dt=S\) of the original \(3-2i\) orientation.
Write the lower and upper corners in the common transformed frame as
\[
Z_- = L+iR=(b-13a)+i(t-13d),\qquad
Z_+ = M+iN=(b+13a)+i(t+13d).
\]
The transform is multiplication by \(2(3+2i)\). The hypothesis is that the two
raw Gaussian corner norms \((U-B)/2,(U+B)/2\) are units at 13. It holds at all
three fixtures in the replay. Also \(v_{13}(A)=1,\ v_{13}(a)=1\) and
\(b,d,t\) are 13-units, as required in the indicated native orientation.

If a second literal representation has the same \(U\), quotients of the new
and old raw corners give norm-one rotations \(\lambda_-,\lambda_+\).
They are units in \(\mathbb Z_{13}[i]\). Their Gaussian denominator primes are
disjoint because the gcd of the two raw norms divides \(B\), and the original
3-head makes both raw norms prime to 3. All assertions below hold regardless
of the orientations of those denominator primes.

**Common reduction.** The congruence \(Z_+\equiv Z_-\pmod{13}\) holds on a
nonzero isotropic line. The same congruence holds at the second point.
Multiplication by a norm-one unit is invertible there.
Over \(\mathbb F_{13}\) the two Gaussian components are obtained using
\(i\mapsto\pm5\). The old vector is nonzero in exactly one component. The
two rotations therefore agree in that component. Their other components
are the inverses of the first ones, so the rotations agree modulo rational
13. Every rotated projection on that nonzero isotropic line has two
nonzero real coordinates modulo 13.

**Exact relative precision.** Write \(\lambda_-=u+iv\),
\(H=\lambda_+/\lambda_-=h+iw\), and
\(M_0+iN_0=\lambda_- Z_+\), \(L_0+iR_0=\lambda_- Z_-\).
The base condition says \(H\equiv1\pmod{13}\).
Let \(J=at+bd\). The exact preliminary discrepancy is
\[
M_0^2-L_0^2-52A=52v(Cv-uJ).
\]
Indeed \(M_0-L_0=26(ua-vd)\), \(M_0+L_0=2(ub-vt)\), and
\(S-A=C,\ u^2+v^2=1\). Modulo 13, \(Cv-uJ\equiv-dM_0\), a unit.
The actual upper real reading is \(M'=hM_0-wN_0\), and
\(h-1=-w^2/(h+1)\). Hence
\[
M'^2-M_0^2\equiv-2M_0N_0w\pmod{13w\mathbb Z_{13}}
\]
for \(w\ne0\), and that change has exactly valuation \(v_{13}(w)\).
The linked gate \(M'^2-L_0^2=52A\), for \(v\ne0\), gives
\[
v_{13}(H-1)=1+v_{13}(v),\qquad
\frac{w}{13v}\equiv-\frac{2d}{N_0}\pmod{13}.
\]
Here the Gaussian valuation is the minimum of the two coordinate
valuations. If \(v=0\), the same calculation forces \(H=1\) exactly.
Then the positive widths and sums permit only \(\lambda_-=\lambda_+=1\).

For primitive rational Cayley slopes
\(\lambda_\pm=(s_\pm+ir_\pm)/(s_\pm-ir_\pm)\),
\(r_\pm^2+s_\pm^2\) are 13-units. Indeed the numerator and denominator
cannot cancel on either split component of the residue ring if
\(r_\pm,s_\pm\) are not both zero modulo 13. Thus a nonidentity pair must obey
\[
v_{13}(r_+s_- - r_-s_+)=1+v_{13}(r_-s_-).
\]
This follows by writing \(H-1\) over
\((s_+-ir_+)(s_-+ir_-)\), with numerator \(2i(r_+s_- - r_-s_+)\).
In particular the product of the two integral squared slope lengths is at
least \(13^{2+2v_{13}(r_-s_-)}\), by the determinant bound. An inverse upper
rotation, or one congruent to it modulo \(13^{1+v_{13}(v)}\), fails for
every \(v\ne0\). In fact \(\bar\lambda_-^2-1=-2iv\bar\lambda_-\) has valuation
\(v_{13}(v)\).

**Full local graph.** For any norm-one lower unit, start the upper at the
same mod-13 class. At level \(j\ge1\), a norm-one Cayley correction with
slope \(13^j\delta/2\) multiplies the upper by
\(1+i13^j\delta\bmod 13^{j+1}\).
The increment in the linked square residual divided by \(13^j\) is
\(-2M'N'\delta\bmod13\). Both coordinates are units. Thus exactly one
choice lifts the gate at every step, and every compatible upper occurs
on this graph. The same norm difference then implies
\(N'^2-R'^2=52S\) to that precision. The nonzero coordinate sums imply
\(v_{13}(M'-L')=2,\ v_{13}(N'-R')=1\) for the exact local solution.
The ordinary reconstruction by dividing differences by 26 and sums
by 2 satisfies \(a'b'=A,\ d't'=S\) locally.

The graph is a test of the two literal circle charts. The remaining integer
gate is whether an upper rotation in the allowed Gaussian-divisor stock
equals this locally determined upper for an admissible lower chart. For
two rational rotations the equality in the 13-adic field implies literal
rational equality, but a finite prefix cannot certify it. A proposed new
physical point must also have the native integer coordinates, the positive
width and height conditions, the 2- and 3-heads, both signed Gaussian
products, and all 42 inert conditions. No new physical point is asserted.

**Controls.** The replay rebuilds tags 1198448091, 2104726299, 3116554459
from pinned factors. It checks both true Gaussian products and their
difference, both heads, ordinary height, all 49 valuations, the exact
singleton \(Q=5301533\) row and all 42 inert tests. It compares each of
156 lower actions at precision \(13^2\) against all 13 upper same-base
choices. At precision \(13^4\) it checks all 26,364 lower actions per
anchor and the determinant, leading digit and reconstructed local
products. Truncated relative depths 1, 2, 3, 4 occur with multiplicities
21,970, 4,056, 312, 26 respectively at each anchor, with bin 4 meaning
at least 4. The inverse-upper control follows from the strict valuation
and is also checked by the replay for every nonreal lower action whose
relative depth is visible at this precision.

At each anchor exactly two inverse pairs passed the unsigned linked square
at precision 13^4 while failing the signed common reduction. For example at
1198448091 the lower multiplier (6695, 5407) and its conjugate upper give
real readings L'=18705, M'=3941 modulo 28561. The readings have opposite
signs modulo 13. This is a finite negative control on the orientation gate.
