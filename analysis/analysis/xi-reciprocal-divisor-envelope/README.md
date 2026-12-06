# Compose reciprocal divisor envelopes with exact Xi root tags

Reusable prime-power-safe reciprocal divisor envelope compatible with exact p² lifts and native height. Excludes four finite edge strips in the literal allocation and checks a genuine shared-power control; no new factor or sixth true row. Root portable replay passed.

I obtained a **reciprocal divisor test** for joining a recovered factor to any of the seven exact \(p^2\) root menus. It works with shared prime powers and preserves the native height interval. On the literal residuals, it excludes four specified edge strips using row \(5301533\). It produced no new residual prime or sixth verified row.

### The test

Write \(XE=C=C_1C_2\) and \(D=uX\), where \(u\) is the allocation of known primes. Suppose recovered factors \(a\mid X\) and \(b\mid E\) are prescribed, with \(ab\mid C\). Set
\[
 X=aY,\qquad E=bZ,\qquad YZ=N=C/(ab),\qquad s=ua.
\]
The native height interval for \(D\) gives an integer interval \([L,U]\) for \(Y\), and hence \([\lceil N/U\rceil,\lfloor N/L\rfloor]\) for \(Z\).

Keep the **same** root tag on both sides of one physical row. A literal residue \(d\) for \(D\) transports to \(d/s\) for \(Y\) and \(Ns/d\) for \(Z\). Both maps transport the forbidden lifts modulo \(p^2\) exactly. For the resulting two candidate sets, compute
\[
 G=\operatorname{lcm}_{y}\gcd(N,y),\qquad
 H=\operatorname{lcm}_{z}\gcd(N,z).
\]
Every genuine pair satisfies
\[
 \frac NH\mid Y\mid G.
\]
If \(N/H\nmid G\), the tagged root is impossible. Otherwise the remaining product is \(m=GH/N\), and every genuine pair has the form
\[
 Y=(N/H)t,\qquad Z=(N/G)(m/t),\qquad t\mid m .
\]
Rechecking the intervals and original menus on these pairs gives an exact decision whenever the remaining product is tractable. Several physical rows compose by intersecting their upper divisors with gcds and combining their lower divisors with lcms, within a fixed choice of root tags. The argument uses full valuations and does not require \(\gcd(Y,Z)=1\).

The lcm matters. In the control \(N=72\), the forward candidates \(12,20\) and reciprocal candidates \(9,15\) give \(G=12,H=9\), so the required divisor \(8\) cannot fit. Using gcds of the two products instead gives \(24,9\) and leaves a false survivor. The replay also accepts the genuine shared-power pair \(45\cdot45=2025\) through a two-depth row.

### Literal controls

With \(u=353\), I used \(a=C_1\) and \(a=C_2\) in turn, with \(b=1\). At each end of the resulting \(Y\) interval, row \(p=5301533\) rules out the first or last \(16p=84{,}824{,}528\) integer positions. Each strip has exactly 16 legal lifts under each of its four roots. Each root's forward envelope is \(1\), so none can supply a genuine divisor. The replay also finds a literal \(D\equiv2943\bmod73^2\) lift inside the height interval that passes the base row and fails its exact \(73^2\) read.

These are exclusions inside the original height interval, restricted to the stated allocations and strips. The interiors and other allocations remain open. A survivor of a single row still needs the original heads, remaining rows, and inert checks.

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
controls: strict rejection for 72, shared pair (45, 45)
native edge 1 lo [16, 16, 16, 16]
native edge 1 hi [16, 16, 16, 16]
native edge 2 lo [16, 16, 16, 16]
native edge 2 hi [16, 16, 16, 16]
native hole 73 2943
```
