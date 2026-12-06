# Native cover extraction and exact valuation-one transport

For native adjacent labels L=3^c+5^d and U=3^(c+1)+5^(d+1), write D=U-L and set M=9*2^h, Q=27*2^(2h-2), S=9*2^(h-1), with h>=4 and S²=3Q. Let a=(-D mod M)>0 and coprime to 3. For V_i=a+Mi, any inert prime p>3 giving odd valuation certifies the same single cover class i=-a/M mod p whenever it recurs. Thus a completely non-norm block of J positive V_i gives a genuine free-phase cover on the J consecutive indices. This produces an input of the type used by [#221](https://github.com/Samsen879/a303656/pull/221), but the explicit example here is far below its effective length and concerns distinct target integers, not many labels at a fixed target.

## Preserve valuation one while forcing a first lower-label norm

For chosen witnesses p_i with v_(p_i)(V_i)=1, put I_p={i:p_i=p} and T_p={-Qi mod p²:i in I_p}. All T_p elements lie over the same rho_p mod p. There is at least one lift in that fibre outside T_p because (Q/M)*a avoids it, exactly by the original valuation-one witnesses. Want N_i=N0+Qi and N0-L=S²(x²+y²). Writing r=N0-U mod p², the new valuation-one conditions say r=rho_p mod p and r not in T_p. If D+rho_p is nonzero mod p then the lower residual is a local unit and can be represented as a norm at any such r. If D+rho_p is zero mod p then both local square coordinates must be divisible by p, so the only permitted lift is r=-D mod p². Consequently existence of a lower-label anchored target with those witnesses is equivalent to every such forced lift lying outside T_p.

For sufficiency find local square pairs of (D+r)/S² and combine both coordinates by CRT independently modulo O=prod_p p². Unit norm representation follows from intersecting the two (p+1)/2-element sets of squares and translated squares in F_p, then lifting a nonzero coordinate by its unit derivative. Let y be in [0,O) and take the first x in its CRT class strictly above sqrt(X-L)/S. Then 0<N0-X<=2SO sqrt(X-L)+2 S²O². If X>U, 100(SO)²<X and 2(J-1)Q<X, all the constructed targets lie in (X,2X) and all their excluded remainders are positive. This gives actual integers, not only a consistent CRT class.

## Original controls

- On the native depth-32 address of [#151](https://github.com/Samsen879/a303656/pull/151), the first 36 address values have supplied exact valuation-one witnesses using 30 distinct inert primes. At the original scale X=5^(2d+2) this transport constructs all 36 upper-label failures and a first genuine lower-label norm. The normalization offset 1146080131 mod 3221225472 shows no original index 0,...,35 is a literal upper residual within the imposed lower-label progression.
- Keeping the stronger literal scaling of V_i makes that first lower-label norm impossible even on this same address: it forces valuation one at 11 and 71. This is different from flexible transport.
- At the depth-nine genuine address in the script, both available inert witnesses for i=1 make the flexible forced local lift forbidden, so no first lower norm survives while preserving those exact valuations.
- Ordinary and primitive representations are different: the supplied depth-six address value 490 is 7²+21² and has no primitive coordinates, since 7 divides both coordinates in any representation.

Run `python3 verify.py` with assertions enabled for the original addresses, exact norms, CRT lift, and all positive/negative controls. No same-n cross-label bridge is asserted.
