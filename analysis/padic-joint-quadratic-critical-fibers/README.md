# Exact joint quadratic fibers and sensitive higher critical counts

## Finite-field canonical types

For two independent binary quadratic forms over \(\mathbb F_p\), \(p\) odd, a nonzero joint target has **at most two projective source directions**. Each direction contributes either zero or two points. The two marginal images alone cannot decide the joint fiber.

### Exact fiber law in the original target coordinates

Write \(Q=(Q_1,Q_2)\). For a nonzero target \((r,s)\), solve
\[
rQ_2(x,y)-sQ_1(x,y)=0
\qquad\text{in }\mathbb P^1(\mathbb F_p).
\]
This homogeneous quadratic is nonzero by independence. To list its directions, solve at \([1:m]\) and check \([0:1]\) separately. Count a repeated root once.

For each resulting direction, choose a representative \(v\). Discard the direction if \(Q(v)=(0,0)\). Otherwise \(Q(v)\) is proportional to \((r,s)\). Choose an index \(i\) with \(t_i\ne0\), where \(t=(r,s)\). The direction contributes two points if \(t_i/Q_i(v)\) is a square, and zero otherwise. Indeed, \(Q(av)=a^2Q(v)\). Changing the representative only multiplies the ratio by a square.

At target \((0,0)\), the count is \(1+(p-1)c\), where \(c\) is the number of common projective zero directions. Independence gives \(c\le1\), because two common zero directions would force proportional binary quadratics.

### Projective conic and canonical types

The map
\[
[x:y]\longmapsto[X:Y:Z]=[x^2:xy:y^2]
\]
identifies the source directions with the conic \(XZ=Y^2\). The two forms are independent linear reads of \((X,Y,Z)\). Their common kernel is a single projective point \(K\), and a target direction cuts out a line through \(K\). The line–conic intersection gives the candidate directions; the square test above recovers the actual affine fiber.

Represent \(K\) by the symmetric matrix \(\left(\begin{smallmatrix}X&Y\\Y&Z\end{smallmatrix}\right)\). Its rank and split type give three canonical cases. The forms in this table use a source basis change **and an invertible target change**. To use a canonical form for a particular target, apply the same target change to that target.

| Kernel type | Canonical pair | Exact fibers |
|---|---|---|
| Rank one | \((x^2,xy)\) | At \((0,0)\), \(p\) points. At a nonzero square first value, two points for every second value. Otherwise empty. |
| Rank two, split | \((x^2,y^2)\) | \((1+\chi(r))(1+\chi(s))\) points, with \(\chi(0)=0\). |
| Rank two, anisotropic | \((x^2+d y^2,2xy)\), \(d\) nonsquare | One point at zero. At nonzero \((r,s)\), two points exactly when \(r^2-ds^2\) is a square. |

For the classification, a source basis change acts on \(K\) by matrix congruence. Rank one can be put on the \(Z\)-axis, and a split rank-two matrix can be put on the \(Y\)-axis using an isotropic basis. An anisotropic matrix, up to scalar and congruence, is \(\operatorname{diag}(-d,1)\). Once the kernel is fixed, any two independent reads with that kernel differ by an invertible target change. In the anisotropic case the canonical map is squaring \(x+y\sqrt d\) in \(\mathbb F_{p^2}\). A nonzero element there is a square exactly when its norm to \(\mathbb F_p\) is a square, giving the stated test.

### Finite check at \(p=11\)

The following are exact histograms over the 121 **joint targets**. Each row accounts for all 121 source pairs after weighting by fiber size.

| Kernel type | Empty | 1 point | 2 points | 4 points | 11 points |
|---|---:|---:|---:|---:|---:|
| Rank one | 65 | 0 | 55 | 0 | 1 |
| Split rank two | 85 | 1 | 10 | 25 | 0 |
| Anisotropic rank two | 60 | 1 | 60 | 0 | 0 |

For a literal marginal trap, take \(Q=(x^2+2y^2,2xy)\) over \(\mathbb F_{11}\). Both forms are split, so each nonzero marginal target has ten preimages. Yet \((1,1)\) has **zero** joint preimages, since \(1^2-2\cdot1^2=-1\) is a nonsquare. The target \((1,2)\) has **two** joint preimages, since \(1^2-2\cdot2^2=4\bmod11\), and \((4,3)\) is one of them. The marginal counts agree for those two targets. The joint norm test distinguishes them.
## Extension square and cubic-depth critical fiber

Let \(p\) be odd and let \(\mathcal O=\mathbb Z_p[\omega]\), where \(\omega^2=d\) and \(d\) is a nonsquare unit. Thus \(\mathcal O/p\mathcal O=\mathbb F_{p^2}\). The square map has an exact all-depth count. A perturbation with **the same reduction modulo \(p\)** gives different counts at a singular target.

### The extension square map

For \(S(z)=z^2\), count \(z\bmod p^k\mathcal O\) with \(S(z)\equiv t\bmod p^k\mathcal O\). The answer is
\[
N_k^S(t)=
\begin{cases}
p^{2\lfloor k/2\rfloor},&t\equiv0\pmod{p^k},\\
2p^{2n},&v_p(t)=2n<k\ \text{and }p^{-2n}t\bmod p
                  \text{ is a square in }\mathbb F_{p^2}^{\times},\\
0,&\text{otherwise}.
\end{cases}
\]
The first line requires \(z\in p^{\lceil k/2\rceil}\mathcal O\). In the second, write \(z=p^n u\). The two simple unit roots lift uniquely to precision \(p^{k-2n}\), and \(u\bmod p^{k-n}\) retains \(n\) free digits in each of its two coordinates. The finite-field square test for \(a+b\omega\ne0\) is that \(a^2-db^2\) be a square in \(\mathbb F_p^\times\).

### A singular target for a perturbed map

Take \(p\ge5\) and
\[
P(z)=z^2+p\bar z,\qquad \bar\omega=-\omega,\qquad t_*=\frac{3p^2}{4}.
\]
This map reduces to \(S\) modulo \(p\). At \(z=p/2\) its value is \(t_*\), and its derivative sends \(w\) to \(p(w+\bar w)\), which has rank one over \(\mathbb Q_p\). That rank distinguishes this critical point from the extension square map, whose derivative has rank zero at the origin and rank two everywhere else.

Any solution over \(t_*\) satisfies \(z\equiv0\bmod p\). For \(k\ge3\), write \(z=p(x+y\omega)\), put \(X=x-\tfrac12\), and divide by \(p^2\). The reduced system at precision \(p^n\), \(n=k-2\), is
\[
X^2+2X+dy^2=0,\qquad 2Xy=0.
\]
Modulo \(p\) it has exactly two points, \((-2,0)\) and \((0,0)\). The former has a unit Jacobian determinant and contributes one lift at every depth. On the latter branch, the first equation uniquely determines \(X=X(y)\equiv0\bmod p\). Since \(X+2\) is a unit,
\[
2X(y)y=-\frac{2d}{X(y)+2}\,y^3.
\]
Thus the second equation is exactly the condition \(y^3\equiv0\bmod p^n\). The singular branch contributes \(p^{n-\lceil n/3\rceil}\) solutions to the reduced system.

Returning to \(z\bmod p^k\) leaves one free top digit in each coordinate of \(z/p\). Hence
\[
\boxed{
N_k^P(t_*)=
\begin{cases}
1,&k=1,\\
p^2,&k=2,\\
p^2\bigl(1+p^{k-2-\lceil(k-2)/3\rceil}\bigr),&k\ge3.
\end{cases}}
\]

### Literal comparison at \(p=11\)

Take \(d=2\). For the same target \(t_*=3\cdot11^2/4\), the square map has two unit roots after division by \(11^2\), since \(3/4\equiv9\bmod11\).

| Precision | Square map \(S\) | Perturbation \(P\) |
|---|---:|---:|
| \(11\) | 1 | 1 |
| \(11^2\) | 121 | 121 |
| \(11^3\) | 242 | 242 |
| \(11^4\) | 242 | 1,452 |
| \(11^5\) | 242 | 14,762 |

For any nonzero target modulo \(p\), the common finite-field map suffices: each field preimage has an invertible Jacobian and lifts uniquely at every depth for both maps. At the zero residue target, the higher coefficients matter. Here they produce the exact cubic condition \(y^3\equiv0\) on the singular branch, accounting for the larger finite fibers.
## Classification of critical targets and a square-depth fiber

The normalized critical targets are exactly
\[
\boxed{\quad T=\frac{w^2+2w^{-1}}4,\qquad w\bar w=1.\quad}
\]
At the distinct target \(T=-1/4\), the singular branch has a **square-zero** lifting condition. The earlier target \(T=3/4\) had a cube-zero condition, so the two critical fibers have different growth.

### Critical-target classification

Let \(p\ge5\), let \(d\) be a nonsquare unit, and use \(\mathcal O=\mathbb Z_p[\omega]\), \(\omega^2=d\). Normalize the original map by \(z=pu\) and divide the output by \(p^2\), giving \(H(u)=u^2+\bar u\). For \(u=x+y\omega\), its coordinates are
\[
x^2+dy^2+x,\qquad (2x-1)y.
\]
The Jacobian determinant is \(4(x^2-dy^2)-1\). Hence the critical points are \(u=w/2\) with \(w\bar w=1\), which gives the displayed targets. The same parametrization works over \(\mathbb F_{p^2}\), where it gives \(p+1\) distinct nonzero critical targets.

An equivalent test in the literal target coordinates is that
\[
P_T(X)=X^3-4\bar T X^2+4TX-1
\]
have a repeated root. For a critical target the polynomial is \((X-w)^2(X-w^{-2})\). Conversely, a cubic with a repeated root has a unique repeated root. The identity \(X^3\overline{P_T}(1/X)=-P_T(X)\) sends it to \(1/\bar w\), so \(w\bar w=1\). Comparing coefficients recovers \(T\). This also proves injectivity of the critical-target parametrization.

### Exact count at \(T=-1/4\)

This is the value at \(w=-1\). Set \(X=x+\tfrac12\). The normalized fiber modulo \(p^n\) is
\[
X^2+dy^2\equiv0,\qquad 2(X-1)y\equiv0\pmod{p^n}.
\]
Modulo \(p\), the critical branch is \((X,y)=(0,0)\). On that branch \(X-1\) is a unit, so the second equation fixes \(y=0\bmod p^n\). The first becomes \(X^2=0\bmod p^n\), with exactly \(p^{\lfloor n/2\rfloor}\) choices.

The other residue points have \(X=1\) and \(y^2=-1/d\). There are \(1-\chi(-1)\) of them, because \(d\) is a nonsquare. At each, the Jacobian determinant is \(4\bmod p\), so each contributes one lift at every depth. Thus the normalized count is
\[
p^{\lfloor n/2\rfloor}+1-\chi(-1).
\]

For the original map \(z^2+p\bar z\), take the literal target \(-p^2/4\). Reduction forces \(p\mid z\). At \(k\ge3\), dividing by \(p^2\) leaves precision \(n=k-2\) and one free top digit in each coordinate of \(z/p\). The exact original-coordinate count is
\[
N_k=
\begin{cases}
1,&k=1,\\
p^2,&k=2,\\
p^2\bigl(p^{\lfloor(k-2)/2\rfloor}+1-\chi(-1)\bigr),&k\ge3.
\end{cases}
\]

At \(p=11,d=2\), the two regular residue points are \((1,\pm4)\) in \((X,y)\) coordinates. The original fiber counts at \(11^3,11^4,11^5,11^6\) are **363, 1,573, 1,573, 14,883**. These counts concern the literal two-coordinate perturbation and the specified target.

Two standard-library replays enumerate all finite joint targets of the canonical types and independently count the stated higher fibers: `python3 -I -S -B verify-field.py` and `python3 -I -S -B verify-critical.py`. These are standalone tools, not claims about new native chart coverage.
