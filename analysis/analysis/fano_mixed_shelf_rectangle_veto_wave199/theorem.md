**The accepted five-row target is the only ordinary-height target with four or more physical rows in the tested mixed-divisor family.** The family includes the independent factor allocations observed in all four verified \(D=13\) slopes, the full signed-factor shelves from which they came, and the exact minus-divisor involution \(a\mapsto13A/a\). Either missing row fails already at base depth throughout this family once both original heads are imposed.

The check covered **1,541,602,800** pairs in the projected height envelopes. Of those, **933,376** meet both heads, and **zero** also meet either \(956353\) or \(5301533\) at base depth. Among the five old primes, the five possible quartet tests return just two distinct pairs. One is the accepted target. The other has \(U>\lfloor\sqrt{2B^2+25}\rfloor\). No sixth row or distinct five-row profile was found. Fixed \(\Xi\) is outside this result.

### What transfers when slopes are mixed

For divisors \(a\mid A,\ d\mid S\), the trace separates:
\[
26U(a,d)=T_A(a)+T_S(d),\qquad
T_P(x)=169x^2+(P/x)^2.
\]
Thus \(U(a,d)+U(a',d')=U(a',d)+U(a,d')\). At a row prime \(p>3\), if all four corners pass at base depth, at least one axis is constant modulo \(p\). If both axes change, each must move the starting sign to the opposite sign, so the fourth corner is \(3\) or \(-3\) modulo \(p\).

This failure of row inheritance occurs on the actual slopes. Mix the **minus divisor of companion \(2492174555\)** with the **plus divisor of the accepted target**. The result has \(U\equiv619443419\pmod{2^{32}}\), both exact integer norm coordinates, ordinary height, both heads, all six inert checks, and physical row set **\(\{73\}\)**. Both parents pass row \(29\), but their signs \(1,-1\) become \(-3,3\) at the two crossed corners. The other crossed corner exceeds the height ceiling.

The observed factor allocations give \(1536\) minus skeletons and \(16384\) plus skeletons when each coprime block independently takes an exponent seen in a parent. The replay checks a superset. On the minus axis it allows all exponents in the 23 signed blocks, and both the original and complementary allocations of the frozen factors. On the plus axis it allows all exponents in the 18 refined blocks. Every depth of 3 is included on both axes. The involution keeps the unique factor of 13 in \(a\) and complements every other allocation. The plus involution \(d\mapsto S/d\) already stays in its shelf.

The join uses \(26U\equiv4030\bmod4992\) for the heads. At a tested row it joins the two axis residues to \(26\) or \(-26\bmod p\). This uses the same divisor pair at every row. Head satisfaction also guarantees one integral chart orientation in this family. At 2 it forces \(a\) and \(A/a\) both even, while \(d\) and \(S/d\) are odd. At 13 it gives \(s^2+t^2=0\) for \(s=A/a,\ t=S/d\), with \(t\) a unit. Exactly one sign \(j=\pm2\) gives \(3s-jt=0\bmod13\), and \(js+3t=0\) follows. The replay checks the coordinates directly on the accepted pair and on the crossed control.

### Standalone replay

Run `python3 -I -B replay.py`. The exact mixed-shelf replay passed; independent audit pending. Scope is the stated divisor catalogue and projected height envelopes, not all D=13 or fixed Xi.
