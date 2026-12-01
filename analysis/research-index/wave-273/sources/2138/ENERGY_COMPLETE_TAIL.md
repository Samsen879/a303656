# Complete mixed-conductor tail from two subgroup energies

Status: proved analytical input, independently audited by the threshold
agent, with the primary energy theorem and full modulus bridge separately
checked by root. The short exact arithmetic verifier passes. The final
integer stopping gate remains a separate theorem using this input.

## Quantified result

For every integer `z>=3^31`, put `q_z=lcm(1,...,z)` and `L=log z`, and set

    B_E(z)=12*z^(-3/4)+168*z^(-7/8)+(6019+10L+37/L)/z.

For each positive integer d, let P_d be the eventual distribution of
`3^c+5^e (mod d)` when c and e are independently uniform on their respective
whole eventual periods. The same c and e are shared across every prime
coordinate of d. Write `rho(d)=sum_(a mod d)P_d(a)^2`. Then

    C_E(z):=[4 sum_(d odd,d not dividing q_z)rho(d)/d
                +24 sum_(4|d,d not dividing q_z)rho(d)/d]/pi^2
       <[24 B_E(z)+3936/(25z)]/pi^2.                 (E)

This includes every mixed retained/omitted cofactor and every prime power.
It is an upper bound on the actual full shifted-correlation coefficient
tail; it is not an exception rate, an independence model, or a finite-local
proxy. The separately stated actual-prefix bridge below is also required
before using (E) in a finite integer window.

## Inputs and what the short computation certifies

The project input from the frozen #2057 `PACKED_PRIME_MIXED_TAIL.md` is,
with `k(m)=ord_m3` on `(m,6)=1` and k(1)=1,

    F(t)=sum_((m,6)=1,k(m)<=t)1/m =1 for 1<=t<3,
    F(t)<(6/5)log t+2/5 for every real t>=3.

Consequently the full cofactor function

    I(K)=sum_((m,6)=1)1/[m max(K,k(m))]
        =integral_K^infinity F(t)/t^2 dt

satisfies `I(1)<41/25`, `I(K)<((6/5)log K+8/5)/K` for all real K>=3,
and `I(ord_p3)<1` for every prime p>=5. This is a convergent whole-cofactor
sum, not an omitted single-prime Euler-product approximation.

The public explicit prime inputs are Rosser--Schoenfeld (1962):
`theta(x)<1.01624x<(51/50)x` for x>0; `theta(x)>.980x` for x>=7481;
`pi(x)<1.25506x/log x<(63/50)x/log x` for x>1. These are the same
ranges and constants audited in frozen #2057. Primary paper:
https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf .

The new input is Cochrane--Pinner, *Explicit bounds on monomial and
binomial exponential sums*, Theorem 2.1, PDF page 3:
https://math.k-state.edu/about/personal/pinner/binsumRevised.pdf .
For every prime p and multiplicative subgroup A of F_p^* of size
a<p^(2/3), it gives `E(A)<=16a^(5/2)/3`, where E counts ordered additive
quadruples in A. No unspecified constant or additional large-p cutoff
appears. For a>=p^(2/3), the Gauss bound gives
`E(A)<=a^4/p+p*a<=a^4/p+a^(5/2)`. Indeed, if
`S_A(t)=sum_(x in A)e_p(tx)`, then `|S_A(t)|<=sqrt p` for t!=0,
Parseval gives `sum_t|S_A(t)|^2=pa`, and
`E(A)=a^4/p+p^-1 sum_(t!=0)|S_A(t)|^4`. Therefore, uniformly,

    E(A)/a^4 <=1/p+(16/3)a^(-3/2).                  (1)

`verify_energy_tail.py` independently checks all new finite log-LCM
gates and all rational rounding gates below. It needs only Python's
standard library and finishes in well under one second in this workspace.
The infinite inequalities are proved here, not inferred from those tests.

## 1. Whole-modulus reduction and genuine two-axis collision

For `(m,p)=1`, reduction of the same collision event modulo p and m gives

    rho(p^nu m)<=min(rho(p),1/k3(m)),
    k3(m)=ord_(m/3^v3(m))(3).

The second bound fixes the other three exponent values and uses the
uniform eventual 3-orbit. No independence between distinct primes is used.
Defining `J(r)=I(1/r)=sum_(m,6)=1 min(r,1/k(m))/m` shows that J is
increasing and `J(r+s)<=J(r)+J(s)`.

For p>=7, put A=<3>, B=<5>, a=ord_p3, b=ord_p5. If
`r_A(u)=#{(x,y) in A^2:x-y=u}`, then the actual prime collision is
`rho(p)=sum_u(r_A(u)/a^2)(r_B(u)/b^2)`. The weighted elementary
inequality `2xy<=(7/6)x^2+(6/7)y^2` and (1) yield

    rho(p)<=(85/84)/p+(28/9)a^(-3/2)+(16/7)b^(-3/2).  (2)

Thus `I(1/rho(p))` is at most the sum of I evaluated at
`84p/85`, `(9/28)a^(3/2)`, and `(7/16)b^(3/2)`.

For every p>=5, summing the omitted powers and extending the positive
cofactor sum gives exactly the complete prime union majorant

    B_q=sum_(p>=5) I(1/rho(p))/[(p-1)p^v_p(q)].       (3)

Every omitted coprime-to-6 conductor occurs at least once in this sum.
Counting it at more than one omitted prime only enlarges the bound.

## 2. All-real-order packing, with certified lower domain

Integer LCMs and outward rational logarithms verify

    log lcm(3^j-1:j<=h)<(7/20)h^2, h=32,...,99,
    log lcm(5^j-1:j<=h)<(53/100)h^2, h=20,...,99.

For h>=100 these inequalities follow from
`sum_(r<=h)phi(r)<(31/100)h^2`, the bounds log3<11/10, log5<81/50,
and the cyclotomic corrections 3h/4 and 5h/16. The short script
independently sieves the totient inequality through 40000. Beyond that,

    sum_(r<=h)phi(r)<=(3/pi^2)h^2+h log h+(3/2)h+1/2
                    <(61/200)h^2

by pi>3.14, log40000<11 and decreasing error ratios. The first bound
follows from `2 sum phi-1=sum_(r<=h)mu(r)floor(h/r)^2`, the reciprocal
square tail, and H_h<=log h+1. Thus these LCM bounds hold for EVERY
integer h in the stated infinite ranges.

For p>z>=3^31, the orders satisfy a>=32 and b>=22, the latter because
5^21<3^31. For either base j=3,5, let `W_j(t)=sum_(p>z,ord_pj<=t)1/(p-1)`.
Putting `lambda=z/(z-1)<1000001/1000000`, the global packing argument gives

    W_j(t)<=lambda*(51/50)/L *log(1+D_j t^2),
    D_3=5/(14z), D_5=53/(98z), for EVERY real t>=0.   (4)

For completeness, the log-mass of the prime set below y is at most
`min(A_j t^2,(51/50)y-(49/50)z)`. Abel summation and log p>=L bound
its reciprocal weight by lambda/L times the integral of this minimum
against dy/y^2. That integral is at most `(51/50)log(1+A_j t^2/((49/50)z))`.
The prime set is finite for each t, so the boundary at infinity is zero.

## 3. The main prime tail and the signed endpoint payment

For alpha=3/2 and c equal to 28/9 or 16/7,

    I(k^alpha/c)<g_c(k)
      =c*k^(-alpha)*[(9/5)log k+8/5-(6/5)log c].

All actual arguments of I exceed 3, and -g_c' is positive on the actual
order support. Integration of (4) against -g_c' gives the following exact
whole-half-line expression, before correcting its negative lower part:

    lambda*(51/50)/L *c*pi*sqrt2*D^(3/4)
      *[(9/10)log(1/D)+8/5-(6/5)log c-(9pi)/10].     (5)

This follows by differentiating the convergent identity
`integral_0^infinity t^(-alpha-1)log(1+Dt^2)dt
=pi D^(alpha/2)/(alpha sin(pi alpha/2))`, for 0<alpha<2.
Euler's beta integral proves the identity; dominated differentiation on
closed subintervals of (0,2) is valid at both endpoints.

Writing D=D0/z, the constant in the bracket after removing (9/10)L is
negative for both bases: `log(1/D0)<=log(14/5)<21/20`, log c>0, pi>3.
The negative derivative part occurs below `t0=c^(2/3)exp(-2/9)`.
Using log(1+Dt^2)<=Dt^2, its absolute contribution is at most

    lambda*(51/50)/L *c*(54/5)*D*t0^(1/2),
    t0^(1/2)<c^(1/3).                               (6)

This amount is added, so extending the integral has the correct direction.
The exact gates use

    (5/14)^(3/4)<463/1000, (53/98)^(3/4)<631/1000,
    (28/9)^(1/3)<3/2, (16/7)^(1/3)<4/3,
    pi<22/7, sqrt2<99/70.

They round the combined coefficient of z^(-3/4) upward to 12, and all
of (6) upward to 37/(zL). The remaining p-term follows from
`I(84p/85)<(85/84)*((6/5)log p+8/5)/p` and
`sum_(p>z)log p/p^2<2*(51/50)/z`; its bound is <3/z since L>30.
We have proved

    T(z):=sum_(p>z)I(1/rho(p))/(p-1)
          <12z^(-3/4)+(3+37/L)/z.                  (7)

## 4. Every omitted deep prime power

For real Y>=40000 use the elementary product log-LCM bounds
`(11/10)h^2` and `(81/50)h^2`, valid for all h>=1. The same packing has
`D_3=55/(49Y)`, `D_5=81/(49Y)`, and `lambda<100003/100000`.
Use the unweighted collision inequality, so c=8/3 for both bases and
the p coefficient is 1. The same calculation (5)-(6), with minimum
orders 10 and 7, gives

    T(Y)<28Y^(-3/4)+(3+123/log Y)/Y
         <28Y^(-3/4)+16/Y, EVERY real Y>=40000.      (8)

All three rational constants are certified independently by the short
script. Here the two D0 exceed 1, so the omitted constant brackets in
(5) are negative; the endpoint payments remain explicitly included.

Put `A(W)=sum_(5<=p<=W)I(1/rho(p))`. The initial bound is A(40000)<4800,
because I(1/rho(p))<=I(ord_p3)<1, pi(40000)<(63/50)40000/log40000,
and log40000>21/2. This includes the nonunit p=5 case without applying
the subgroup theorem there. For Y0=40000 and W>=Y0,

    A(W)-A(Y0)=(Y0-1)T(Y0)+integral_(Y0)^W T(t)dt-(W-1)T(W).

Drop the last nonpositive term and apply (8). The resulting endpoint
constant is negative, giving, for every real W>=1,

    A(W)<4800+112W^(1/4)+16log W.                  (9)

Take W=sqrt z, which exceeds 40000. For p<=W the omitted-power
coefficient in (3) is <5/(4z). For W<p<=z it is `1/[p(p-1)]`, at most
`1/[W(p-1)]`. Thus all omitted deep prime powers cost

    <(5/(4z))*[4800+112z^(1/8)+8L]+T(W)/W
    <168z^(-7/8)+(6016+10L)/z.                    (10)

No prime-power lifting hypothesis was used. Equations (7) and (10) prove
`B_(q_z)<B_E(z)` with all mixed cofactors present.

## 5. Restoring 2 and 3, and actual finite prefixes

Write d=2^v3^e r with (r,6)=1 and reduce the same collision modulo r.
The positive union over omitted r, excess v, and excess e gives the
frozen exact restoration

    pi^2 C_E(z)<=24B_(q_z)
       +(36*2^(-v2(q_z))+8*3^(-v3(q_z)))*I(1).

Since I(1)<41/25 and each omitted power exceeds z, the last term is
<3936/(25z), proving (E).

For a genuine finite exponent rectangle, let C=log X>=140, with its
inner lengths L3>=9C/10 and L5>=3C/5. If mu_d is the actual prefix law,
the exact periodic-prefix identity, including both nonunit preperiods,
and Young's inequality give in ordinary counting-measure l2

    ||mu_d-P_d||^2 <=2(1/L3+1/L5)
                      +2(v3(d)^2/L3^2+v5(d)^2/L5^2),
    rho_mu(d)<=(101/100)rho(d)+101||mu_d-P_d||^2.

Over all C^2-smooth d with weight 1/d, the frozen Euler budget is
`S<=13(1+2log C)`, while its normalized moments satisfy
`E v3^2<=1`, `E v5^2<=3/8`. Therefore the error sum is
`<=S*(50/(9C)+1475/(324C^2))<S*(28/5)/C`.
The coefficient 24/pi^2<8/3, the old rough-divisor cost 208/3, and the
old diagonal cost 512/C give the complete replacement input

    R_E(C,z)=(101/100)*[24B_E(z)+3936/(25z)]/pi^2
                 +[20000(1+2log C)+512]/C.          (11)

The numerical gate `(8/3)*101*13*(28/5)+208/3<20000` is exact. Original
Phi, shifted-convolution remainder, lattice endpoints, normalization, and
soft-square/high-moment gates still require their separate proofs and
payments. Equation (11) does not substitute a local or weighted quantity
for the requested real-integer window count.
