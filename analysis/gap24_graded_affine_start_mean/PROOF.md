# Graded affine cuts for the gap-24 signed start mean

Use the original mod-216 determinant rows and the complete nonzero spectrum, both signs, of [#3099](https://github.com/Samsen879/a303656/commit/90f3e59a754a63cb30f8ba5b6c45889c35ba321b). Keep either phase \(73\) or \(181\) separately, the literal window \((Z,Z+H]\), and bulk \(a_0\le Z-H\). Put \(H=CX^{2/3},\ G=\log\log X,\ B=H/G,\ L=1+\log X,\ v=X^\beta\), with \(0<\beta<1/87\). As in the preceding short-start result, use one split anchor in \([X^b,2X^b)\), \(\beta/2<b<\beta\), and at most two marks per bin in a fixed number of later original bins below \(L^\eta\), \(0<\eta<1\). Count each denominator \(D\) once. Then \(\mathcal M=\sum_D1/D\ll1/L\), and both \(D\) and the number of denominators are at most \(X^{b+o(1)}\). The [preceding local proof at #3102](https://github.com/Samsen879/a303656/blob/62682dea35297f67830208b194f577e9ab2cfa5e/analysis/gap24_signed_short_start_mean/PROOF.md) has SHA-256 `e49d773c3e24d84338e0bb55bb31faa4f69f124d618ebd00a24a745951b1bae4`.

**Theorem.** Write \(T_\alpha(Z)\) for the original signed family at phase \(\alpha\). For every real \(J=[U,V]\subset[X/3,X]\) with \(\Delta=V-U\ge GX^{17/20}\), uniformly in \(U,V\) and either phase,
\[
 \left|\frac1\Delta\int_U^V T_\alpha(Z)\,dZ\right|\ll\frac{H}{L^2G}.
\]
The result retains the planted rows of [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) and both physical atoms. The previous cutoff was \(GX^{229/256}\). This is an estimate for the signed mean over starts.

## Grading the active disk

Use \(A=s^2+t^2\), \(g\in\{1,3\},\ n=6/g\), \(sb'-tc'=n\), \(a_0=g^2A+n^2/A-12\) and \(m=g^2A+(c')^2+(b')^2-12\). In a signed largest-pivot chart write \(\sigma Q t_*-uz=n'\) with \(n'=\pm n\), and \(y=u/Q\). At a level \(Y\asymp X\) the closed disk has center \(c=-n'u/A\) and half-width \(R\). Define \(A_+,A_-\) as the roots of \(g^2 A^2-(Y+12)A+(n')^2=0\), with \(A_+\asymp X\), \(A_-=O(X^{-1})\). The exact factorization is
\[
 R=gQ\frac{\sqrt{1+y^2-\nu}}{1+y^2}\sqrt{\lambda-y^2},\qquad
 \lambda=A_+/Q^2-1,\qquad \nu=A_-/Q^2.
\]
The disk is active exactly on \(y^2\le\lambda\), because \(A\ge1>A_-\). A disk with \(\lambda<0\) is empty, and \(\lambda=0\) permits only its exact zero-radius point. If \(\lambda\ge2\), both endpoints have second derivatives \(O(\sqrt X)\) on \(|y|\le1\). A uniform \(K\)-piece mesh gives secant errors \(O(\sqrt X/K^2)\).

For \(0<\lambda<2\), set \(t=|y|/\sqrt\lambda\) on each half, truncated by \(|y|\le1\). The half-width is a smooth multiplier times \(\sqrt{1-t^2}\). The multiplier and its first two derivatives are \(O(\sqrt X)\) uniformly in \(\lambda,Q,Y\). The center has bounded derivatives. Thus the second derivative away from \(t=1\) is \(O(\sqrt X(1-t)^{-3/2})\). Use the nodes \(1-t=(j/K)^4\), \(0\le j\le K\), clipping at the exact end of the domain. On the initial active cell adjoining tangency the radius and its secant are both \(O(\sqrt X/K^2)\). On cell \(j\ge2\) the second-derivative error times the squared cell width is at most a constant times
\[
 \sqrt X\frac{(j^4-(j-1)^4)^2}{K^8}\left(\frac{K}{j-1}\right)^6
 \ll \sqrt X/K^2.
\]
The secants of the center and radius give ordered affine endpoints. The activation point is accounted for with its actual endpoint convention. At two levels one overlays the two meshes, still with \(O(K)\) pieces. Every moved mark belongs to an affine boundary strip of width \(O(\sqrt X/K^2)\). Each representative cut is shared across all projections; this is needed for the signed continuous parts to cancel.

## Signed affine completion with the actual optional variables

For survivor \(r\mid D\), write the phase and gate modulus as \(m_*=216r\). In a branch fix \(u\bmod m_*\), the pivot bottom digit \(z_*\bmod e\), and companion digit \(t_0\bmod d\), where \(d\) collects the full prime powers in \(m_*\) supported on \(Q\), \(e=m_*/d\). With \(z=z_*+ez'\), the exact inverse residue has modulus \(M=dQ\) and value
\[
 z'\equiv\bar e((\sigma Q t_0-n')\bar u-z_*)\pmod M.
\]
In particular \(d\le216\gcd(Q,r)\) and the gcd of the inverse coefficient with \(M\) is bounded absolutely. There are \(O(r)\) branches at a pivot for this fixed-rank family. Passing from period \(108r\) to \(216r\) doubles the number of row marks and the modulus together.

For any real affine lower and upper endpoints, the error after subtracting the continuous length at each top is \(O_\epsilon(X^\epsilon\sqrt M)\) per branch even after multiplying by \(e(\theta u)=\exp(2\pi i\theta u)\) for any real \(\theta\). To see the signed version, express the error of the interval count as a difference of two sawtooth values and, for the chosen endpoint convention, exact integer atoms. Approximate the symmetric sawtooth by the degree-\(M\) Vaaler polynomial with coefficients \(O(1/|h|)\). Its pointwise error and the atom are bounded by a constant times the Fejér kernel divided by \(M+1\). The latter has coefficients \(O(1/M)\) and can be summed without the twist in this error bound. The constant term contributes \(O(Q/M)\). Each nonconstant term is an inverse sum with an arbitrary real linear twist. Interval completion has Fourier norm \(O(1+\log M)\) and the branch indicator has norm one. Weil–Estermann bounds the completed sum by \(O(\tau(M)\sqrt{M(h,M)})\). Summing using \(\sum_{h\le M}\sqrt{(h,M)}/h\ll\tau(M)(1+\log M)\) proves the claim, including the endpoints. The bounded-conductor case is direct. The modulus and room for real twists are those of [#3062](https://github.com/Samsen879/a303656/commit/6b060c3cdd301d9a0aef3e6f5158d8e5b915f388). The pointwise trigonometric approximation is from [Vaaler, Some extremal functions in Fourier analysis](https://projecteuclid.org/journals/bulletin-of-the-american-mathematical-society-new-series/volume-12/issue-2/Some-extremal-functions-in-Fourier-analysis/bams/1183552525.full).

At an eligible split prime the native root count is
\[
 R_p(A)=4-2{\bf1}_{A=0\bmod p}-{\bf1}_{gA=n\bmod p}-{\bf1}_{gA=-n\bmod p}.
\]
For \(A\ne0\pmod p\), completing the square on the determinant line gives two squares equal to \(-(gA-n)^2\) and \(-(gA+n)^2\) after scaling by \(A^2\). The roots are disjoint because \(p\nmid24\). For isotropic \(A=0\pmod p\), the dot product of the top with the bottom is a unit by the determinant identity. Each equation is linear. At fixed \(Q\) each indicator above, as a function of \(u\), is a union of at most two classes modulo \(p\), and the three indicator supports are pairwise disjoint. Thus the unnormalized sum of squares of the values of \(4-R_p\) is at most \(2\cdot 2^2+4=12\). Parseval and Cauchy–Schwarz bound the normalized Fourier \(\ell^1\) norm of \(R_p\) by \(4+\sqrt{12}<8\). Therefore the original \(t_p=y(p)R_p(A)/p\) has norm at most \(8/p\). The actual fixed-rank \(P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f}t_p\) has norm at most \(\prod_{p\le v}(1+8/p)=L^{O(1)}\) by submultiplicativity. The signed bin polynomial has \(|\rho_v|\le1\) because the full product and the single-bin correction occupy disjoint monomial supports. The finite expansion contributes through its Fourier norm because completion accepts arbitrary real twists. Multiplying by the fixed-rank omitted factors \(R_p/p\) still has polylogarithmic norm. The magnitude of the actual coefficient on native rows remains bounded by the original \(O(W_g(A)r/(LD))\), with \(W_g=\prod_{p\mid A(gA-n)(gA+n),\ p\equiv1(4)}(1-2/p)^{-1}\), for the positive boundary strips. This argument uses all optional variables and preserves the original signs. [Original marked extraction](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

Finally use actual pivot sharing in summing the errors, as in #3062. For \(Q\le C'\sqrt X\),
\[
 \sum_Q\sqrt{dQ}\ll X^{1/4}\sum_{a\mid r}\sqrt a\,\#\{Q\le C'\sqrt X:a\mid Q\}
 \ll X^{3/4}\sum_{a\mid r}a^{-1/2}\ll X^{3/4}.
\]
The fixed-rank error for \(r\) and \(O(K)\) pieces is consequently \(O_\epsilon(X^{3/4+\epsilon}Kr)\). The same bound applies to the positive envelope \(V_g\), obtained by restricting the product for \(W_g\) to \(p\le\sqrt L\). Its normalized Fourier norm is polylogarithmic since each prime factor differs from one by \(O(1/p)\) on at most six residue classes. On native tops \(W_g\ll V_g\) by the bounded Mertens ratio between \(\sqrt L\) and \(L\) and the fact that the exceptional integer has size \(O(X^3)\). In the matched signed count the common continuous length times the exact phase-mark count and \(\prod_{p\mid D}R_p/(216DQ)\) is independent of the omitted divisor. Multiplying by the common signed \(y(D)P_D(A)\) and summing the Möbius signs gives zero for each actual top. This cancellation is before completion errors and holds for the common affine lengths.

## The local error ledger

The preceding local annulus argument gives total continuous mass \(O(E/r)\), with the positive \(V_g\) envelope, for \(Y_1<m\le Y_2\) with \(E=Y_2-Y_1\ge H\) and levels in \([X/4,2X]\). In brief, small \(A\) contributes by the sum \(\sum_{A\ll X}V_g(A)/\sqrt A\ll\sqrt X\). For \(A\asymp X\), top norm bands of width \(S\ge E\) contain \(O(S)\) weighted tops, by the squarefree expansion of \(V_g\) and lattice annulus counts. The bands \(Y_1-a_0\asymp S\) then contribute \(O(E\sqrt{S/X}/r)\), and the innermost band has \(S=E\). The affine strips add \(O(X/(rK^2))\) in zero mass by the same weighted sum of \(1/\sqrt A\). The resulting positive bound is
\[
 O_\epsilon\left(E/r+X/(rK^2)+X^{3/4+\epsilon}Kr\right).
\]
For a signed cumulative cut at \(U\) or \(V\), the matched mass vanishes. Summing the strip zero terms with the native coefficient bound and the completion errors over \(D\) gives the cumulative bound
\[
 O_\epsilon\left(X\mathcal M/(K^2L)+X^{3/4+\epsilon}K X^{2b+o(1)}\right).
\]
Choose \(K=\lceil X^{3/40}\rceil\). Then \(X/K^2\ll X^{17/20}\) and \(3/4+3/40+2/87+1/1024<17/20\), with \(1/1024\) absorbing all completion and \(o(1)\) losses. Thus the positive bound on \([U-H,V+2H]\) is \(O(\Delta/r)\). Dividing the signed cumulative difference by \(\Delta/H\) costs \(O(H/(L^2G))\) in the asserted range.

For clarity the remaining terms of the preceding proof apply with the same physical cuts and actual weights. The two smoothing tails integrated on the local band cost \(O(B\mathcal M/L)\) by the positive bound. Outside it, both distances are at least \(H\). The short survivor count and the dyadic decay \( (1+|m-Y|/B)^{-9/2}\) pay the same allowance even with the pointwise \(W_g\ll1+\log L\). The sharp weight for one shift integrates to the length of \(J\cap[m-H,m)\cap[a_0+H,\infty)\). Its discrepancy from \(H{\bf1}_{U<m\le V}\) has two sources. The actual end strips cost \(O(H^2(1+\log L)\mathcal M/(\Delta L))\) by the short survivor count. The asymmetric bulk strip \(m-a_0\le2H\) has top-norm band of width \(O(\Delta+H)\) and bottom of size \(O(\sqrt H)\). Even retaining the preceding rougher completion its averaged cost is
\[
 O\left(\frac{H\mathcal M}{L}\sqrt{H/X}+\frac{H X^{3/4+(5/2)b+1/1024}}{\Delta L}\right).
\]
Both are power savings here. The shorter-start proof's freezing error is absent because the full polynomial was completed. The signed difference of the two closed disks has its actual upper and lower atom values throughout. [Fixed-rank short survivor counts and original tails](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

## Exact replay

Extract the Python block below with `awk '/^```python$/{run=1;next} /^```$/{if(run) exit} run' PROOF.md | python3 -I -B -`. It checks graded mesh arithmetic, actual determinant coordinates against affine enclosures, true phase and survivor digits, both literal atoms, and the exponent inequalities. The tangency control also compares the ungraded secant with the exact curved cut. The replay verifies finite identities. The uniform completion estimate is proved above.

```python
from bisect import bisect_right
from fractions import Fraction as F
from math import floor, gcd, isqrt, prod


def sqrt_lower(square):
    scale = 2**24
    return F(isqrt(floor(square * scale**2)), scale)


def disk_data(q, u, determinant, cut):
    a = q*q + u*u
    return F(-determinant*u, a), F(q*q, a)*(cut + 12 - a - F(determinant**2, a))


def check_affine(q, tangency, determinant, k=12):
    tangent_norm = q*q + tangency*tangency
    cut = tangent_norm + F(determinant**2, tangent_norm) - 12
    nodes = sorted(tangency*(1 - F(j, k)**4) for j in range(k+1))
    values = [(c, sqrt_lower(r2)) for c, r2 in
              (disk_data(q, u, determinant, cut) for u in nodes)]
    # A uniform first cell loses more than twice the target height at its midpoint.
    uniform_inner = tangency*(1-F(1, k))
    midpoint = (uniform_inner+tangency)/2
    at_inner = sqrt_lower(disk_data(q, uniform_inner, determinant, cut)[1])
    at_mid = sqrt_lower(disk_data(q, midpoint, determinant, cut)[1])
    assert at_mid - (at_inner+F(1, 2**24))/2 > F(2*q, k*k)
    pad = F(20*q, k*k)
    tested = 0
    for u in range(-tangency, tangency+1):
        i = min(k-1, bisect_right(nodes, abs(u))-1)
        a = (abs(u)-nodes[i])/(nodes[i+1]-nodes[i])
        center, radius = [(1-a)*lo + a*hi for lo, hi in zip(values[i], values[i+1])]
        center *= 1 if u >= 0 else -1
        actual_center, actual_r2 = disk_data(q, u, determinant, cut)
        margin = pad - abs(center-actual_center)
        assert margin > 0 and actual_r2 <= (radius+margin)**2
        assert radius < margin or actual_r2 >= (radius-margin)**2
        if gcd(u, q) != 1 or (u-q) % 2 == 0:
            continue
        residue = -determinant * pow(u, -1, q) % q
        for z in range(residue-3*q, residue+4*q, q):
            w = (determinant+u*z)//q
            m = q*q + u*u + z*z + w*w - 12
            literal = (z-actual_center)**2 <= actual_r2
            assert literal == (m <= cut)
            if literal != (abs(z-center) <= radius):
                assert abs(abs(z-center)-radius) <= pad
            tested += 1
    assert tested > 500
    return tested


def crt(a, q, b, p):
    return a + q*((b-a)*pow(q, -1, p) % p)


def check_native(phase, s_pivot):
    sign = 1 if s_pivot else -1
    for k in range(1, 13*5*37+1):
        s, t = 11+216*sign*k, 8+216*sign*k
        pivot, u = (s, t) if s_pivot else (t, s)
        if pivot % 13 == 0 and pivot % 5 and (s*s+t*t) % 37 == 0:
            break
    else:
        raise AssertionError('missing shared and exceptional prime control')
    a = s*s+t*t
    assert gcd(s, t) == 1 and 2*(s-t) == 6

    def norm(j):
        return a+(2+j*s)**2+(2+j*t)**2-12

    j, step = {73: 46, 181: 100}[phase], 216
    for p in (5, 13, 37):
        roots = [j0 for j0 in range(p) if norm(j0)*(norm(j0)+24) % p == 0]
        assert len(roots) == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
        if p != 37:
            j, step = crt(j, step, roots[0], p), step*p
        else:
            assert len(roots) == 2  # A genuine unmarked optional exception.
    c, b = 2+j*s, 2+j*t
    m = norm(j)
    assert m % 216 == phase and m*(m+24) % 65 == 0
    z, w, determinant = (c, b, 6) if s_pivot else (b, c, -6)
    q = abs(pivot)
    d = prod(power for p, power in ((2, 8), (3, 27), (5, 5), (13, 13)) if q % p == 0)
    e = step//d
    z0 = z % e
    transformed = (z-z0)//e
    inverse = pow(e, -1, d*q)*((pivot*(w % d)-determinant)*pow(u, -1, d*q)-z0)
    assert (transformed-inverse) % (d*q) == 0
    false_z = z0+e*(transformed+q)
    false_w = (determinant+u*false_z)//pivot
    assert pivot*false_w-u*false_z == determinant
    assert (false_w-w) % 13 != 0  # Dropping the extra digit admits a false branch.
    height = F(31, 3)
    base = a+F(36, a)-12
    displacement = F((s*c+t*b)**2, a)
    assert displacement == m-base
    def disk(y):
        return int(displacement <= y-base)
    assert disk(m)-disk(m-height) == 1
    assert disk(m+height)-disk(m) == 0
    return d


for k in (2, 12, 64):
    for j in range(2, k+1):
        width = F(j**4-(j-1)**4, k**4)
        assert width**2 / F((j-1)**6, k**6) <= F(225, k*k)
    assert F(1, k) > F(1, k**4)  # Tangency radius squared scales as distance.
print('graded mesh; determinant addresses:', check_affine(229, 140, 6), check_affine(230, 141, -6))
for phase in (73, 181):
    print('phase', phase, 'shared digits and atoms:', check_native(phase, True), check_native(phase, False))
assert F(3, 4)+F(3, 40)+F(2, 87)+F(1, 1024) < F(17, 20) == 1-2*F(3, 40)
assert F(3, 4)+F(5, 2*87)+F(1, 1024) < F(17, 20) < F(229, 256)
print('PASS: completion, boundary and asymmetric-strip exponents')
```

Expected output

~~~text
graded mesh; determinant addresses: 980 770
phase 73 shared digits and atoms: 13 104
phase 181 shared digits and atoms: 13 104
PASS: completion, boundary and asymmetric-strip exponents
~~~
