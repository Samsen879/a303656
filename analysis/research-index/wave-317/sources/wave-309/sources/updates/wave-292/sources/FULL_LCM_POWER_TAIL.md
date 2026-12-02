# Independent proof of the 5.3 full-LCM high-power payment

## Quantified statement

Fix Z>=7481^2, H>=35801, and an integer modulus Q divisible by both
qZ=lcm(1,...,floor Z) and L3(H)=lcm(3^j-1:1<=j<=floor H).
Let P0=2 product_(p<=35801,p=3 mod4)p be the frozen low prime product.
Let rho(d) be the actual two-native-exponent collision probability on d,
with the same two exponent variables shared across all prime coordinates.

For every omitted high prime power p^nu not dividing Q, p not dividing
P0, nu>=2, reduction of the same collision and positive full-cofactor
extension give the following complete positive union majorant:

    sum_(p not|P0) sum_(nu>=2,p^nu not|Q)
        p^-nu sum_((m,P0)=1) min(1/H,1/ord_m3)/m
    < (53/10) I_P0(H)/(sqrt Z log Z),                       (P1)

where the source cofactor theorem gives

    I_P0(H)<(15/37)[(297/250)log H+86/125]/H.                (P2)

Consequently the code's exact power term

    (53/10)(15/37)[(297/250)log H+86/125]
           /(H sqrt Z log Z)

is a valid upper bound. This includes every retained/omitted mixed
cofactor and does not assume anything about Wieferich lifting.

## 1. Why the actual full LCM is indispensable

If p^nu does not divide Q, then ord_(p^nu)3>H: otherwise its actual order
k<=H would give p^nu |3^k-1|L3(H)|Q. Here p!=3 because3 divides P0.
Fixing the other three native exponents gives

    rho(p^nu)<=1/ord_(p^nu)3<1/H.

For the same collision modulo the remaining whole cofactor m,
rho(p^nu m)<=min(1/H,1/ord_m3). This is reduction of one event, not
primewise independence. Extending the positive cofactor sum proves P1
once its pure prime-power mass is bounded.

This order implication would not follow from a first-power-only modulus.
For a small exact negative control, Z=10,H=5, a first-power filter contains
p=11 but omits121, although ord_121(3)=5 because3^5-1=2*11^2.
The full LCM contains121. This control rejects replacing the full LCM
hypothesis by an unsupported lifting assumption; it is not a large-Z
counterexample to the stated theorem.

## 2. A global prime bound, avoiding BMOR below8*10^9

Put W=sqrt Z. Since Q contains qZ, the omitted higher-power mass is at
most

    U(Z)=sum_(5<=p<=Z)1/[(p-1)p^floor(log_p Z)]
                       +sum_(p>Z)1/[p(p-1)].                (P3)

For p<=W, p^(e+1)>Z implies its term is less than5/(4Z). Rosser--Schoenfeld
equation(3.6), pi(W)<1.25506 W/logW<(63/50)W/logW, therefore gives

    small-prime mass < (63/20)/(W log Z).                   (P4)

For p>W the terms in P3 coincide with1/[p(p-1)]. Use the global
Rosser--Schoenfeld bounds theta(t)<(51/50)t for t>0 and
theta(W)>(49/50)W for W>=7481. These are Theorem9 and Theorem10 in the
primary 1962 paper, not a BMOR bound applied below its range.
With f(t)=1/[t(t-1)logt], Abel summation gives

    sum_(p>W)1/[p(p-1)]
      =-theta(W)f(W)+int_W^infty theta(t)(-f'(t))dt
      <(2/50)W f(W)+(51/50)int_W^infty f(t)dt
      <=(53/50)/[(W-1)logW]
      =(53/25)[W/(W-1)]/(W logZ).                          (P5)

The integral bound uses t/(t-1)<=W/(W-1) and logt>=logW. Combining P4
and P5 gives the coefficient

    63/20+(53/25)W/(W-1)<53/10,                            (P6)

already valid for W>=72, and hence throughout the stated theta range.
At Z=2^63 it is below5.270000000699. This proves P1.

## Sources and independent verification

The project source `source2138/agent_tail/ENERGY_COMPLETE_TAIL.md` records
all three global prime inputs. I also opened the primary paper directly:
https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf,
equation(3.6) on printed page69, Theorems9--10 on printed page71.
The cofactor estimate P2 is the frozen excluded-low cofactor theorem in
#2219 and does not change its low set.

`verify_power_gate.py` checks P6 with rational arithmetic and independently
enumerates genuine modular orders for a positive full-LCM control and the
11-adic negative control. The proof above, not the finite samples, gives
the complete infinite prime-power and cofactor quantifiers.
