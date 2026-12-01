# The low-head bound used by the actual finite-window gate

This lemma retains the frozen physical chooser from #1529. It applies
to every finite inert projection containing the fixed low panel, so it
does not assume that the finite projection equals its infinite limit.

## 1. Integrate the whole dyadic exponent coordinate

Write the selected phase as `(c0,d0)`, with `c0=0,1` and `0<=d0<18`.
On that phase the common exponent labels are
`3^(c0+2u)+5^(d0+18v)`. For every inert prime `p>=7`, the orders of
`9` and `5^18` modulo every power of p are odd. Their labels therefore
do not depend on the 2-primary coordinates of u,v. The eventual
3-component also does not depend on those coordinates.

For every `j>=3`, 9 generates `1+8Z` modulo `2^j`. Conditional on all
odd exponent coordinates and on v, averaging the exact norm kernel
over the 2-primary coordinate of u gives exactly

    kappa_phi = nu_8(r-3^c0-5^d0),
    nu_8=(1,2,2,0,1,2,0,0).

Eligibility of the frozen phase gives `kappa_phi=1 or2` and forces the
eventual 3-kernel to equal `4/3` (valuation zero or two, fixed modulo27).
The phase has probability 1/36, so its total 2/3 multiplier is
`kappa_phi/27`. For each remaining inert prime power, retaining only
the unit part of the norm kernel gives a factor `1-p^-2` times the
normalized survival kernel. The exact product through40000 and the
elementary reciprocal-square tail give

    product_(p>=7,p=3 mod4)(1-p^-2)>24/25.

Consequently, for the full Gaussian profile and any reference modulus
containing all integers through40000,

    H_q >= [kappa_phi*(8/225)/C_split(q)] S_A^phi.       (1)

The chooser reads target coordinates, so conditioning on its selected
phase does not change the uniform exponent-coordinate integration.
This recovers the whole dyadic kernel, rather than keeping one small
dyadic branch. For the independent7/13 control, 13^2 supplies the
generator of `1+8Z`; no incorrect claim about7^2 is made.

## 2. A shifted conditional-Cantelli envelope

The frozen #327 continuation input gives, conditional on `S_Y=s>0`,

    Var(S_A | S_Y=s) <= alpha*s^2+beta*s,
    A=1/(1-E), alpha=E/(1-E), beta=(C-D)/(1-E),

with exact rational numerators

    (C,D,E)=(271772074279126736580,
              759407019371064967,
              291803558458345998)/10^24.

Conditional variance decreases under the finite projection, so the
same inequality holds for every A containing Y. For `0<=z<=beta/4`,
Cantelli and a direct check when `s<=z` give

    P(S_A<=z | S_Y=s) <= (alpha*s+beta)/(A*s+beta-2z).  (2)

Let `m=(k/1575)/(2268000/3220063)`, `x=S_Y/m`, `u=7/4`.
The fixed seed certificate gives `E x=1`, `0<x<=u`, `E(1/x)<=a`.
Set `theta=(u-1)/(u*a-1)` and

    B_a(v)=[1+(u-1)/(v+theta)]/(v+u).

For `v>=0`, `E[1/(x+v)]<=B_a(v)`. One direct proof uses the majorant
`q(x)=c0+c1*x+c2/x`, for which

    x(x+v)[q(x)-1/(x+v)]
      = v*(u-x)*(x-theta)^2/[(u+v)*(v+theta)^2]>=0.

Its coefficient of1/x is nonnegative; the two-point measure on theta,u
with mean1 and reciprocal mean a attains the resulting expectation.
Applying this to (2) gives

    Q_z(m,a)=E+(beta+2alpha*z)/(A^2*m)
                  *B_a((beta-2z)/(A*m)).              (3)

At z=0 this is exactly the existing terminal score, so the old score
can be retained as an anchor. It can also be replaced by the new
all-43-target score: that refund lowers the same inverse budget a,
pointwise at each seed, not merely its final global average.

## 3. A uniform slope and its physical average

Let `a_max=K7*(1+926977884/10^12)`, with the exact K7 in the verifier;
let `theta_min=(u-1)/(u*a_max-1)` and

    bprime=a_max/u+(u-1)/(u*theta_min^2),
    c1=2alpha*a_max/A^2,
    c2=2beta*(1+alpha/2)*bprime/A^3.

Differentiating (3), using `B_a(v)<=a_max` and
`-B_a'(v)<=bprime`, yields

    dQ_z/dz <= c1/m+c2/m^2.                            (4)

At the minimum winning k=1095 this is less than61/100000, hence less
than1/1500. With C_split<=50, (1) gives the simple uniform bound
`P(H_q<=h | slice r)<=B_r+(15/16)h` for `0<=h<=48*10^-9`.

For the sharper gate, integrate the actual seed-specific quantity

    (225/8)*(c1/m+c2/m^2)/kappa_phi

over every physical winner in each slice. Two independent chooser
implementations give the following upward ceilings at scale10^18:

    full window average: 7041247172467641,
    maximum even slice: 10243819122878448,
    maximum odd slice:   5469663764095373.

Multiplying these by C_split gives the final slope constants A_full,
A_even,A_odd. The complete216-entry rational data are included. The
original physical addresses, eligibility, and tie rule are unchanged.

If `B'_r` is the all-43-target improved seed-score aggregate, the exact
conclusion is

    P(H_q<=h | r mod216) <= B'_r+A_r*h,
                      0<=h<=48*10^-9, C_split<=50.     (5)

The proof of (4) only requires `a<=a_max`, so lowering a by the new
conditional refund does not invalidate (5).
