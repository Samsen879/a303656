**Exact H91 order \(529515\) is excluded throughout the frozen phase \(n\bmod T\), with no prime-size bound.** The streamed radix replay returned literal gcd one under a hard **16 MiB process address-space limit** and a separate **8 MiB live GMP allocation limit**.

| Implementation | Process limit | Peak live GMP bytes | Result |
|---|---:|---:|---|
| Streamed radix | 16 MiB | 8,252,496 | gcd one |
| Unchunked radix | 64 MiB | 9,290,328 | gcd one |
| Explicit modulus | 64 MiB | 15,403,304 | gcd one |

The unchunked and explicit versions both failed allocation at 16 MiB on this build. The two radix versions use the same exponent schedule, folding, and terminal gcd. Streaming changes the digit multiplication and reduces the largest phase product from **4,630,543 to 2,577,417 bits**. The allocation counter tracks all outstanding GMP heap requests and counts both buffers during reallocation. The hard process limit separately covers stack, allocator overhead, and mappings.

### Exact orientation and terminal reduction

For \(m=529515\), let \(a=5m/3=882525\) and write \(W^a=x+y\sqrt{10}\), \(c=2x\). At a good prime of odd \(B\)-order \(m\), the quadratic algebra splits. Since \(5\mid m\) and \(B=E^5\), \(E\) has order \(5m\). Exactly one split orientation of \(W\) has odd order \(5m\), so \(W^a\) has order three there. Its signed trace gives \(c^2+3=0\).

In the quotient by \(Q=c^2+3\), take \(s=-20y\). The norm identity gives \(40y^2=c^2+4\), hence \(s^2=10\) and \(W^a=(c-1)/2\) in the selected orientation. The cubic equation gives \(B^m=(W^a)^6=1\). This justifies reducing the **literal** exponent modulo \(m\).

The implicit run folds two radix digits using \(c^2=-3\) throughout the phase. At the terminal residue \(D=d_0+cd_1>0\), it uses \(q=\lfloor c/d_1\rfloor\) and \(r=c\bmod d_1\) to compute
\[
\gcd(Q,D)=\gcd(3-qd_0+cr,D).
\]
The actual quotient was \(q=7\). The gcd operands reach 4,630,542 bits, while the implicit run never expands \(Q\).

The literal \(199\) control preserved orientation \(127\), bare depth one, and ordinate depth two. The \(991\) control preserved orientation \(694\), \(W\)-order \(495\), and literal \(P=282\bmod991\). The replay here checks these two literal prime controls at the frozen baseline. It does not rerun the entire nine-positive/47-negative catalogue. Rational \(w_1\) remains open.



Replay on LP64 Linux with GMP:
```sh
g++ -std=c++17 -O3 q3.cpp -lgmpxx -lgmp -o q3
./q3 stream 16 8388608
./q3 wide 64 16777216
./q3 explicit 64 16777216
```
Memory peaks are measurements on the reviewed GMP build, not portable across all GMP versions. The residue/gcd result is exact. This excludes the named order in the frozen phase, not the full H91 problem.
