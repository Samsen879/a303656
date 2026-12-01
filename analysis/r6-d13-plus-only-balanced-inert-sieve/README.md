# Exact plus-only inert sieve for balanced D=13 allocations

**The balanced \(v_{19}(a)=1\) allocation has an exact plus-only sieve.** Define \(\lambda(d)\in\mathbb Z/9\) by \(d\equiv\pm2^{\lambda(d)}\pmod{19}\). The entire allocation is rejected exactly when
\[
\boxed{\lambda(d)\in\{5,6,7\}}
\qquad\Longleftrightarrow\qquad
\boxed{d^2\bmod19\in\{6,11,17\}}.
\]
The other five inert primes always have a nonempty local menu for every actual plus divisor. At 19, both outer allocations \(v_{19}(a)=0,2\) also always have a nonempty menu.

Applied to the frozen 8,881-word plus catalogue, the sieve rejects **2,882** words and retains **5,999** for the balanced allocation. For the original orientation \(a/13\equiv10\pmod{13}\), the 458 words with \(d\equiv11\pmod{13}\) split into **197 rejected and 261 retained**. These counts measure local feasibility. Actual minus divisibility, height for the paired axes, and the seven exact rows still require separate checks.

### Exact filter for middle plus words

Here \(b=A/a,\ e=S/d,\ R=169d^2+e^2\), and \(26U=169a^2+b^2+R\). At 19, \(v_{19}(A)=2\) and \(S\equiv9\). In the balanced allocation both minus squares vanish. With \(z=d^2\), the remaining trace is \(R=17z+5/z\pmod{19}\). The forbidden \(U\) values are \(7,9,10,12\), and among actual plus residues the resulting forbidden \(R\) values are exactly \(11,13\). The nine values of \(R\), in order of \(\lambda(d)\), are
\[
(3,17,17,3,10,11,13,11,10).
\]

For a fixed \(3\)-free core \(c\) and \(d=c3^\ell\), the character is additive:
\[
\lambda(d)=\lambda(c)+4\ell\pmod9.
\]
The original orientation is \(d\equiv5(a/13)\pmod{13}\), with \(v_{13}(a)=1\). If this condition is attainable for the core \(c\), it fixes one \(\ell\)-class modulo 3. **Exactly two of its three lifts modulo 9 pass the 19 gate.** Height can resolve the exponent before that choice arises. The necessary plus interval \(R\le26(V-A)\) has endpoint ratio less than \(7/2\), so a fixed core gives at most two consecutive exponents. The orientation then leaves at most one.

For whole cyclotomic factors, the only nontrivial coefficients are:

| \(n\) | 16 | 48 | 144 | 272 | 816 | 2448 |
|---:|---:|---:|---:|---:|---:|---:|
| \(\lambda(\Phi_n(3))\) | 6 | 6 | 7 | 4 | 8 | 6 |
| \(\Phi_n(3)\bmod13\) | 10 | 8 | 1 | 3 | 9 | 1 |

All other plus orders \(n=16s,\ s\mid8721\), contribute \(0\) to \(\lambda\) and \(1\) modulo 13. This follows from Möbius inversion of \(3^{8s}+1=\prod_{k\mid s}\Phi_{16k}(3)\). In the unit quotient modulo 19, \(1+3^{8k}\) depends only on \(k\bmod9\). Möbius terms cancel when \(19\mid s\), since \(19\equiv1\pmod9\), or when \(27\mid s\), since both retained 3-power exponents are multiples of 9. Modulo 13 the same argument uses period 3 and cancels already when \(9\mid s\). Thus the filter can be evaluated before expanding the whole cyclotomic products.

### Remaining inert gates and heads

For each inert \(p\) and prescribed \(r=v_p(a)\), write \(a=p^r w\). Put \(C_p=169p^{2r}\), \(D_p=(A/p^r)^2\), and let \(\mathcal T_p\) be the forbidden \(U\) residues. An exact local count follows by subtracting twice the number of nonzero square solutions \(z\) of the following equation for each \(t\in\mathcal T_p\), where \(z=w^2\):
\[
C_p z^2+(R-26t)z+D_p=0.
\]
Each square \(z\) contributes two unit coordinates. When \(C_p=D_p=0\), the count is \(p-1\) or zero according as \(R/26\) passes or fails. At \(101399\), each of at most 14 forbidden traces excludes at most four units, leaving at least \(101342\). The exact minimum over plus residues at \(7,11,23,31\) is respectively \(4,4,14,18\). At 19 the two outer allocations each have minimum \(14\).

The two heads add no further plus restriction in \(0<\ell<22610\). The identity \(R\equiv26\pmod{128}\) follows from \(S^2\equiv113\pmod{128}\) and \(d^2=1+8r\). The \(64\)-head therefore requires \(a/2\equiv\pm7\pmod{16}\) when \(v_2(a)=1\), or \(a/8\equiv\pm1\pmod{16}\) when \(v_2(a)=3\). The \(3\)-head requires \(v_3(a)\in\{0,22610\}\), since the middle plus has both axes divisible by 3. These conditions and the inert menus are at coprime primes and combine on the local charts.

The complementary plus controls from the last run have \((\lambda(d),R\bmod19)=(5,11)\) and \((4,10)\). The first rules out every balanced 19 allocation. The second passes the sieve and is the sector of the previously verified physical tag `3602702747`.



Run `python3 -I -B verify.py` for the exact local and genuine plus controls. Optionally pass the original SHA-pinned catalogue JSON, available in the [R5 P6 source archive](https://chatgpt.com/g/g-p-6a44ad9acd008191a2070bebdc60b616-malun-wen/c/6b0eeb2c-51e0-83e8-b84c-f9300a0e6231), to reproduce the 8,881-word count. The count does not assert catalogue completeness or that a local pass yields a physical point. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
