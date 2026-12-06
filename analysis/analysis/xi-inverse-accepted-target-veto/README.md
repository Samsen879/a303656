# Invert the fixed Xi chart exactly and rule out the accepted witness phase

On the required 3-head, a square discriminant plus the correct 185² divisibility fully reconstructs the fixed Xi divisor and two Gaussian coordinate pairs. The genuine original D=13 five-row target cannot be transported to this Xi chart: modulo 11 its phase 8 is excluded. Xi-compatible inert phases are 2 or 9. Six-row local control is not a genuine Xi positive; exact root replay passed.

I obtained an **exact, factorization-free inverse test for a proposed integer target \(U\)** in the fixed-\(\Xi\) chart. It either rejects the target or recovers the actual divisor and both Gaussian coordinate pairs.

Applied to the accepted five-row target \(U\bmod2^{32}=174009051\), the test gives a decisive obstruction: **that same target has no allocation in the fixed-\(\Xi\) chart**. Its two integer norm identities in the original \(D=13\) chart still verify. The obstruction already holds for every \(U\equiv\pm3\bmod11\), at every height. No new residual factor or sixth genuine row was found.

### Exact inverse and the native obstruction

Let \(R=N(\Xi)\), \(h=185^2\), and \(M=hR\). For a positive integer \(U\) satisfying the \(3\)-head, a fixed-\(\Xi\) allocation exists exactly when:

1. \(U^2-M=v^2\) for an integer \(v\ge0\).
2. One of \(U+v,U-v\) is divisible by \(h\).

The forward implication follows from
\[
 2U=hD+R/D,\qquad v=\frac{|hD-R/D|}{2}.
\]
For the converse, the divisible sign gives \(D=(U\pm v)/h\), and \((U+v)(U-v)=hR\) gives \(D\mid R\). Since \(\gcd(h,R)=1\), the sign is unique. The \(3\)-head forces \(v_3(D)\) to be either \(0\) or \(45216\). Write \(\Xi=3^{22608}Q\), with \(Q\) primitive. The Gaussian gcd of \(Q\) with the prime-to-\(3\) part of \(D\) recovers exactly that norm in the correct orientation. Restoring the \(3\)-part gives \(\Xi=\bar g f\). The original coordinate formulas then give \(U^2-b^4\) and \(U^2-c^4\) as integer norms. Height and the physical reads are checked on the same \(U\).

An exact square discriminant alone is insufficient. The native replay constructs one at ordinary height with \(U\equiv27\bmod64\), where one sign carries \(5^2\) and the other carries \(37^2\). Neither sign is divisible by \(185^2\). This control fails the \(3\)-head as well.

For the accepted five-row target, \(M\equiv1\bmod11\) and \(U\equiv8\bmod11\), so \(U^2-M\equiv8\bmod11\) is nonsquare. The original inert read allows \(U\bmod11\in\{0,2,3,8,9\}\). The fixed-\(\Xi\) test reduces that set to **\(\{2,9\}\)**. In particular, a sixth-row search that freezes the accepted witness’s phase at 11 cannot succeed in this chart. The replay constructs an integer at ordinary height with both heads, all six inert reads, and six complete physical \(p^2\) rows, while retaining that frozen phase. The inverse test rejects it.

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
genuine height inverse 146402 27 0
square but wrong signs 19650 15059 27
genuine outside-height chamber 11 2
genuine outside-height chamber 71666 2
accepted five-row target 174009051 Xi veto 11 8 8
mod-11 inert-safe and Xi-safe [0, 2, 3, 8, 9] [2, 9]
inert counts [(7, 3, 2), (11, 5, 2), (19, 15, 8), (23, 15, 9), (31, 23, 11), (101399, 101385, 50694)]
six-row integer target rejected by frozen phase 8 393800343870
```
