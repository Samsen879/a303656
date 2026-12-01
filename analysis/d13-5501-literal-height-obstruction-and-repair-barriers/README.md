# D=13 height repair barrier for control 42623835

Run python3 -B verify_height_repair.py after unpacking. The replay uses
the standard library. It reconstructs the literal out-of-height control,
checks its signed norms, both heads, exact marked rows and all 42 inert
tests, and verifies the following three determinations.

1. The exact multiplier at fixed d is [L/a,R/a], with L and R computed
   from the original height bound by integer square roots. The minus
   contribution alone exceeds the total budget. Changing only d is
   impossible. The only pure power-of-three repair with any plus divisor
   is a*=3^16*a by height. Both Q discriminants for this a* are nonsquares.
2. For the literal d, all reduced ratios a'/a=u/v with max(u,v)<=10^15
   are covered, including allowed dyadic and hard-prime anchor changes.
   Height gives v<=54060159. A bounded prime sieve and exact batch gcds
   give all 2958 divisors of a in that range. The base CRT and exact
   interval leave 11 ratios, and none has its required numerator divisor
   on the opposite axis.
3. Keep the minus core outside 2,3,73,P,Q. Allow all native pivot
   allocations and middle phases. Four of the fourteen phases reaching
   the independent height interval pass the dyadic head. Two of the four
   pass the local marked and selected inert residue tests. Neither has
   a base P/Q and orientation match over the complete 37-factor plus
   stock at either plus endpoint.

The bounded rational result fixes the literal plus divisor. The final
stock result fixes the nonpivot minus core. Simultaneous unrestricted
changes of the minus core and plus divisor remain outside these counts.
