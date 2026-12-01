**The open shelf given by move 4 cannot produce an ordinary-height witness with the original heads, for any actual plus divisor.** Its live depth admits a common physical CRT address for all five accepted rows and the missing row \(956353\), but every integer trace at that depth has \(U\equiv59\pmod{64}\). The required head is \(27\).

### The sharp obstruction

For the literal \(D=13\) chart, write
\[
T_A(a)=169a^2+(A/a)^2,\qquad T_S(d)=169d^2+(S/d)^2,\qquad
26U=T_A(a)+T_S(d).
\]
Here \(S\) is odd and \(S^2\equiv113\bmod128\). For **every** actual \(d\mid S\),
\[
T_S(d)\equiv26\pmod{128}.
\]
So the \(64\)-head is decided by the minus divisor alone.

The transferable statement is that for odd \(c\), the function \(c d^2+c'd^{-2}\) on odd residues is constant modulo 128 exactly when \(c'\equiv9c\bmod16\). Write \(d^2=1+8w\). After multiplying the difference from its value at \(d=1\) by the odd unit \(d^2\), it becomes
\[
8w(c-c'+8cw).
\]
The condition follows from \(d=3\), and it suffices because \(w(w+1)\) is even. The constancy cannot extend to all odd residues modulo 256. The tests \(d=3,7\) would require incompatible congruences on \(c-c'\) modulo 16. On the literal plus axis the two actual divisors \(1\) and \(3^{22610}\) give \(26\) and \(154\bmod256\), so modulo 128 is sharp even on actual divisors.

Move 4 removes the four blocks at indices \(9,42,43,66\) of the prior ordered refinement. Its exact minus projection leaves two depths.

| Minus depth | Outcome |
|---:|---|
| 3876 | A literal plus divisor reaches the real height interval. The physical CRT address below has the negative sign at \(956353\). Yet \(T_A(a)\equiv100\bmod128\), forcing every integer trace to have \(U\equiv59\bmod64\). |
| 3877 | \(T_A(a)+26S>26V\), where \(V=\lfloor\sqrt{2B^2+25}\rfloor\). Since \(T_S(d)\ge26S\), no plus divisor reaches ordinary height. |

The control at depth 3876 keeps the distinctions exact. Plus address `3763126118` decodes to an actual divisor with \(26B<T_A+T_S\le26V\), but the sum is \(5\bmod13\), so it gives no integer target. Separately, the CRT address in the replay passes all six physical prime-square rows, all six inert tests, the 3-head, and the congruence at 13 needed for integer coordinates. It is a residue address and gives no actual divisor witness.

The accepted five-row target is independently replayed with its real height, original heads, integer norm coordinates and inert checks. Fixed \(\Xi\) is outside the result. No sixth-row witness was found.

### Standalone replay

Run `python3 -I -B check.py`. Exact controls passed, independent scope review pending. Uses the moved shelves of #1942; this is a local-to-global mismatch control, not an all-shelf result.
