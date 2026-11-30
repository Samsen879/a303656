# Exact projected quotient period and six-mark native interface

Depends on #931. The period theorem applies to the fixed power-of-three subsequence and does not preclude other special digit algorithms. The finite interface consumes a certified block but does not compute or authenticate the literal block itself. The same new k must pass each mark.

**The shared quotient block does not acquire a shorter \(5\)-primary period when the power-of-three recurrence is projected to that block.** This rules out a small-period shortcut for #931. I did not evaluate the native block. I did verify a separate **191-bit supplied-block contract** for all six physical reads, with a control where changing \(k\) at just one mark rejects the pair.

### Exact period of the projected recurrence

Fix the native \(U\), let \(A_0=3^U-1\), and use the #931 modulus \(L=2D_{46}D_{104}\). Consider
\[
B(j)=\left\lfloor A_0\,3^j/5^\nu\right\rfloor\bmod L.
\]
The small integer
\[
d=\operatorname{lcm}\{p-1:p\in
(19,97,211,86104418687354329,577,2339,478417,116814309467)\}
\]
satisfies \(3^d\equiv1\bmod L\) and \(v_5(d)=1\), both checked directly. No primality assumption on this list is needed.

On **every** progression \(j=j_0+4dt\), the numerator modulo \(L\) is fixed. By lifting the exponent,
\[
v_5(3^{4d}-1)=2,\qquad
\operatorname{ord}_{5^\nu}(3^{4d})=5^{\nu-2}.
\]
The numerator is a unit modulo \(5\). Shifting \(t\) by \(5^{\nu-3}\) changes its least remainder modulo \(5^\nu\) by a nonzero multiple of \(5^{\nu-1}\), with multiplier of absolute value at most four. That change is nonzero modulo \(L\), since \(5\) is a unit there and \(L>4\). The quotient residue therefore changes as well. Its period divides \(5^{\nu-2}\), and this excludes every proper divisor. The period on each progression is **exactly \(5^{\nu-2}\)**.

Consequently any period of the full sequence \(B(j)\) is divisible by \(5^{\nu-1}\): a period \(p_0\) induces the progression period \(p_0/\gcd(p_0,4d)\). This is a restriction on periodic compression, not a lower bound for other extraction methods.

### Supplied-block contract for all six marks

For \(r=46,104\), take the literal non-\(5\) read periods
\[
M_{46}=41135876372736,\qquad M_{104}=93002850929664.
\]
These include the extra divisibility at \(23\) and \(13\), respectively. With \(\rho=r/2\) and \(d_r=M_r/2\), define
\[
L_r=\frac{D_r d_r}{\gcd(\rho,d_r)},\qquad
\Lambda=\operatorname{lcm}(L_{46},L_{104})
=2258420651327448641064727228182414167875315954674281572224.
\]

1. **Read the rounded slope class.** Given a certified \(Q=\lfloor N/g\rfloor\bmod\Lambda\), apply the #931 carry rule to obtain \(\lfloor x_r\rfloor\bmod d_r\), hence \(s\bmod M_r\). If the carry is unresolved, keep both classes. A veto of both classes needs no carry comparison.
2. **Retain the paired \(k\)-fibres.** At each mark, test \(k\) in its literal local ring. Divide the nonunit part out of the actual \(F\) before reading \(q\), then take the coordinate halves. An empty fibre vetoes that slope class. Keep the surviving fibres as a list of local sets. There is no need to expand their CRT product.
3. **Check the actual lift.** For the actual slope and positive depth \(m=v_5(1+s^2)\), take the unique centered \(k\) from full pole cancellation. Require that **this same \(k\)** lies in every fibre and in the small-\(k\) interval. Then use \(q=F/p\) for the exact height and integer-coordinate checks.

The supplied block is a prerequisite for the finite verifier. This contract does not certify that a claimed block is the native one, and nonempty fibres alone establish no ordinary-height candidate.

### Standalone replay

The replay uses the actual \(U,L\) at reduced \(5\)-adic precision for the period test. The physical control uses the original native marks. For each cofactor it joins a genuine finite pair cell, then changes only the \(103\)-coordinate of \(k\). That change is rejected. It also checks that a slope can retain its dyadic class while the \(103\)-fibre becomes empty.

