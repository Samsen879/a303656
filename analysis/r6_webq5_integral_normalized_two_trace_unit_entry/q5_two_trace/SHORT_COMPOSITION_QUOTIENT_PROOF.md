# Short division-free witnesses for the full-B integral elimination

The following is a constructive polynomial result. It does not establish
`H_B=1`. It turns the monic divisibility used in the exact two-generator
elimination into an explicit short arithmetic circuit, avoiding expansion
of a polynomial whose degree is comparable to the enormous indices.

## 1. An integer Euclidean recurrence

For positive coprime integers a,b define

\[
 S_n(x)=1+x+\cdots+x^{n-1},\qquad
 \Delta_{a,b}(x)=\frac{(x^{ab}-1)(x-1)}{(x^a-1)(x^b-1)}.
\]

The expression is symmetric in a,b. If either index is one it equals one.
Otherwise arrange `1<a<b`, write `b=qa+r`, and note `0<r<a`.
Then the exact recurrence is

\[
 \boxed{\Delta_{a,b}(x)=\Delta_{a,r}(x)
 +(x-1)x^r S_q(x^a)\,
       S_a^{[1]}(x^b,x^r),} \tag{4}
\]

where `P^[1](u,v)=(P(u)-P(v))/(u-v)` denotes the polynomial divided
difference, evaluated by an arithmetic circuit without actual division.

Indeed, `Delta_(a,b)=S_a(x^b)/S_a(x)`, and subtracting the corresponding
expression with b replaced by r reduces the assertion to

\[
 x^b-x^r=x^r(x^a-1)S_q(x^a).
\]

The Euclidean recurrence terminates at index one. It therefore proves
integrality of Delta and constructs it using integer literals and only
addition, subtraction, and multiplication.

Geometric sums admit binary circuits via

\[
 P_{2n}=P_n^2,\quad S_{2n}=S_n(1+P_n),\quad
 P_{2n+1}=xP_{2n},\quad S_{2n+1}=S_{2n}+P_{2n},
\]

where `P_n=x^n`. A divided difference is carried at every gate as a
triple `(f(u),f(v),f^[1](u,v))`; multiplication uses

\[
 (fg)^{[1]}(u,v)=f(u)g^{[1]}(u,v)+g(v)f^{[1]}(u,v).
\]

Thus each Euclidean step takes `O(log a+log b)` arithmetic gates, and
the complete circuit has `O(log^2(ab))` gates. Intermediate integers or
polynomial coefficients are never expanded.

## 2. The monic trace-composition quotient

Let B be positive and odd, c positive and coprime to B, and

\[
 C_B(T)=1+\sum_{j=1}^{(B-1)/2}D_j(T).
\]

In the Laurent ring set `T=alpha+alpha^{-1}`. Then

\[
 C_B(T)=\alpha^{-(B-1)/2}S_B(\alpha),
\]

and consequently

\[
 \boxed{\frac{C_B(D_c(T))}{C_B(T)}
 =\alpha^{-((c-1)(B-1)/2)}\Delta_{B,c}(\alpha).} \tag{5}
\]

The exponent is an integer even when c is even. The polynomial Delta is
palindromic of degree `(B-1)(c-1)`, either directly from its displayed
rational expression or by reversing it. Hence the right side of (5) is
invariant under `alpha -> alpha^{-1}` and belongs to `Z[T]`.

This last assertion is integral: a symmetric Laurent polynomial has the
form `a_0+sum_(j>0) a_j(alpha^j+alpha^{-j})`, with integer coefficients,
and these pairs are exactly `D_j(T)`. No division by 2 is introduced.

To compute the quotient in `R=Z[T]/F`, work in the rank-two extension
`R[alpha]/(alpha^2-T alpha+1)`. The inverse is `alpha^{-1}=T-alpha`, so
all operations in (5) are division-free. The alpha coordinate of the
result is zero exactly; the remaining coordinate is the required element
of R. This rank-four algebra over Z can be compiled into integer scalar
gates with fixed overhead. Negative c is handled by replacing it with
`|c|`, because `D_{-c}=D_c`.

## 3. A second short quotient needed by elimination

Suppose `ec=1+kB` and put `n=(B-1)/2`. The quotient

\[
 L(T)=\frac{D_{ec}(T)-T}{C_B(T)}
\]

also has a direct short circuit. Define

\[
 G_j(T)=\frac{D_{1+jB}(T)-T}{C_B(T)}.
\]

The initial values and recurrence are

\[
 \begin{aligned}
 G_0&=0,\\
 G_1&=D_{n+2}-D_{n+1},\\
 G_{-1}&=D_n-D_{n-1},\\
 G_{j+1}&=D_B G_j-G_{j-1}+T(T-2)C_B.
 \end{aligned} \tag{6}
\]

The initial identities follow directly in the Laurent ring, and the
recurrence follows from `D_B D_a=D_(a+B)+D_(a-B)` and
`D_B-2=(T-2)C_B^2`. Thus (6) proves polynomial divisibility for every
integer j. An affine three-by-three matrix with determinant one computes
`G_k` by binary powering. Its inverse also has integer polynomial entries,
so negative k causes no division. The circuit has `O(log B+log(1+|k|))`
gates in the coefficient ring.

## 4. Explicit witnesses for both directions of the integral ideal equality

Let t be a separate variable and define

\[
 f=C_B(T),\quad h=D_c(T)-t,\quad
 r=C_B(t),\quad s=T-D_e(t).
\]

Let `Q_c(T)=C_B(D_c(T))/C_B(T)` and define `Q_e` similarly.
With `L` from (6), the following four **integer polynomial identities**
are explicit witnesses:

\[
 \begin{aligned}
 r&=Q_c(T)f-C_B^{[1]}(D_c(T),t)h,\\
 s&=-L(T)f+D_e^{[1]}(D_c(T),t)h,\\
 f&=Q_e(t)r+C_B^{[1]}(T,D_e(t))s,\\
 h&=L(t)r+D_c^{[1]}(T,D_e(t))s.
 \end{aligned} \tag{7}
\]

Equations (4)–(6) and gate-by-gate divided differences construct every
coefficient in (7) with a short division-free circuit. Therefore

\[
 (C_B(T),D_c(T)-t)=(C_B(t),T-D_e(t))
\]

is an integral ideal equality with constructible witnesses, not merely a
root-set or radical statement. Specializing `t=T_g` gives the full
original-B elimination. This specializes the actual gamma as required;
it does not manufacture a missing scalar unit identity.

## 5. Fixed exact divisions can also be compiled away

There is a separate elementary compilation rule useful for the actual
P,K factor-removal certificates and the scalar-to-trace transport.
Given an integer circuit and a fixed positive modulus m, compute the
small residue `r_x` of each node and carry a quotient circuit `q_x` with

\[
 x=r_x+m q_x,\qquad 0\le r_x<m.
\]

For multiplication, use

\[
 q_{xy}=q_x y+r_x q_y+
                  \frac{r_xr_y-r_{xy}}m. \tag{8}
\]

The last quotient is a **known small integer literal**, obtained from
the already computed residues. Addition and subtraction use the same
carry rule. Literal input quotients are literal integers. Induction at
each gate proves the invariant exactly. If the final residue is zero,
the final quotient circuit computes the desired integer division by m.

This uses a constant number of new gates per original gate, with sharing
preserved. Thus any fixed finite number of the already certified
divisions by `5,10,25,10000,10^8`, or the two fixed factor norms can be
removed from the corresponding certificate circuits at constant-factor
cost. This is not a claim about unlimited nested division gates, and it
does not solve general arithmetic-circuit equality testing.

## 6. Actual full-input construction record

`short_composition_quotient.py` constructs the circuit for the literal
original `B` and least positive inverse c. It streams a hash of all gates,
so it need not save millions of nodes merely to count or inspect them.
The recorded actual run has:

* B: 772 bits; c: 771 bits;
* 428 Euclidean reductions;
* 2,967,463 rank-four algebra circuit nodes;
* 1,047,359 additions, 428 subtractions, and 1,919,672 multiplications;
* gate-stream SHA256
  `5b42969a6f8e3cba9354d43ad0e08353025ba13895bcac5656485f389582d9d5`.

These are algebra gates, not the expanded number of scalar integer gates.
Ten independent small polynomial controls check exact monic division and
palindromicity for both index parities. On the actual full input, a
separate evaluation modulo 1000003 checks zero alpha coefficient and
`C_B * quotient = C_B(D_c)` in the four-dimensional algebra. That modular
evaluation is an implementation control; exactness comes from the proved
identities above. The runtime is a program measurement, not research time.

`check_short_elimination_witnesses.py` additionally checks all four
identities (7), and recurrence (6), exactly in `Z[T,t]` for ten small
coprime inputs, including negative c and negative k. These checks expand
only the small control polynomials; they never expand the full-B objects.

The next full-B task is still to obtain a scalar unit certificate or a
true common divisor. These circuits make exact ideal transport practical
at the representation level, without answering that arithmetic question.
