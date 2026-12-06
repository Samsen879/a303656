# Uniform circle completion


The earlier proof fixes coordinates modulo M. This is unnecessary. Instead,
combine the panel norm congruence and the q_i congruences into a single
unit right-hand side modulo `m=M Q`, where `M=4 product p^e_p`. The complete
circle Fourier bound extends to arbitrary odd prime powers with a constant
local factor 2. For the factor 4 use the separate absolute constant 4:
if m=4m_odd, the valid combined bound is

    |C_m(h,k;A)| <= 4*2^omega(m_odd)*sqrt(m)*gcd(h,k,m)^(1/2).

Indeed the mod-4 circle has 8 points, and CRT gives the stated bound.
The smaller local constant 2 is false: A=1, h=k=2 gives C_4=-8,
whereas 2sqrt(4)*sqrt(gcd(2,2,4))=4sqrt(2)<8.

At a primitive frequency `(h,k)` modulo an odd inert prime power `q=p^e`, enforce the circle with the additive-character average over `lambda mod q`. If `p|lambda`, the factor with an invertible frequency vanishes by translation by `q/p`. For unit lambda, completing the two squares gives the phase `-(h^2+k^2)/(4 lambda)`. The two identical quadratic Gauss sums contribute `G(lambda;q)^2/q`, a sign independent of lambda: reduce the quadratic Gauss sum recursively by two prime powers, then use the classical prime Gauss identity. Thus the coefficient, up to sign, is the Kloosterman sum with parameters `-A` and `-(h^2+k^2)/4`. Both are units because the frequency is primitive and p is inert.

For `p^e`, after reducing the common p-adic order of `(h,k)`, the primitive
frequency is a Kloosterman sum with both parameters units. If `e=2r`, write
the auxiliary variable as `u+p^r v`; summing v enforces `a u^2=b modp^r`,
with at most two unit roots, each contributing p^r. If `e=2r+1`, r>=1,
write it as `u+p^(r+1)v`; after summing v, expand the two root families
`u=u0+p^r z`. Each becomes a nondegenerate quadratic Gauss sum in z,
contributing `p^r sqrt(p)`. Thus `2p^(e/2)` holds for every e>=2; e=1 is
exactly the classical Weil theorem. If s=min(v_p(h),v_p(k),e)<e, smooth
lifting of the norm circle yields a factor p^s and a lower-modulus
primitive sum, proving `2 p^((e+s)/2)`. At s=e the point count satisfies
`p^(e-1)(p+1)<=2p^e`.


## The box bound


Let B be any product of two intervals of T consecutive integers. The
Fourier formula and bound remain valid also for T>m, since an interval may
wrap through several complete residue periods.
Let `Z_m(B;A)` count its solutions to the circle congruence, with any fixed
invertible affine coordinate change as above. The zero frequency gives

    Z_m(B;A)=rho(m)*T^2/m^2 + E,
    rho(m)=2m*product_{p odd,p|m}(1+1/p).

For an interval Fourier transform F, and d|m,

    sum_{d|h} |F(h)| <= T + (m/d)*(2+log m).

Use `gcd(h,k,m)^(1/2)<=sum_{d|h,k,m} sqrt(d)` in the complete-sum bound. It is essential to
remove `(h,k)=(0,0)` **before** bounding: its contribution would otherwise
be as large as the main term. The resulting explicit bound is

    |E| <= 4*2^omega(m_odd) * [
      2T/sqrt(m) * (2+log m) * sigma_{-1/2}(m)
      +sqrt(m)*(2+log m)^2*sigma_{-3/2}(m) ].                 (2)

Replacing divisor sums by tau(m) and absorbing the constant 4 gives the simpler bound

    |E| << 2^omega(m)*tau(m)*
           (sqrt(m)log^2m + T/sqrt(m)logm).                 (3)

All estimates are uniform in the box location and in the unit A.


The prime-level step uses [Weil’s Kloosterman bound](https://doi.org/10.1073/pnas.34.5.204); the prime-power cases above are elementary.
