# Exact valuations in a denominator-preserving native exponent family

**There is an explicit infinite subfamily of the native exponent expression with odd valuations at both 3 and 7.** It preserves the denominator \(441\cdot39929\) and keeps both exponent differences divisible by 7. Literal \(C\) is the unshifted member, where both valuations are zero. **Its two-square status remains UNKNOWN.**

Let \(P=39929\), \(J=441P\), \(L=119784\), and for \(k,\ell\ge0\) define
\[
C_{k,\ell}=
\frac{3^{540+Lk}+5^{270+L\ell}-3^{113}-5^{200}+7986363}{J}.
\]
Here \(L=\operatorname{lcm}(42,P-1)\). This preserves the numerator modulo \(9,49,P\): the 3-power vanishes modulo 9, the 5-power has period dividing 6 there, and both powers are units at 49 and \(P\). Thus every \(C_{k,\ell}\) is a positive integer.

### An exact negative subfamily

The frozen coefficients give
\[
C_{k,\ell}\equiv 2+8\ell\pmod9,\qquad
C_{k,\ell}\equiv15+9(k+\ell)\pmod{49}.
\]
Consequently
\[
\boxed{\ell\equiv206-99k\pmod{441}
\quad\Longrightarrow\quad
v_3(C_{k,\ell})=v_7(C_{k,\ell})=1.}
\]
These integers cannot be sums of two squares.

The shared derivative at 7 comes from the two exponent differences themselves. In fact the next digit gives
\[
C_{k,\ell}\equiv309+156(k+\ell)
 +49\left(\binom{k}{2}+\binom{\ell}{2}\right)\pmod{343}.
\]
This yields a separate exact cancellation result. If \(m=k+\ell\equiv80\bmod343\), then
\[
C_{k,\ell}/49\equiv(k+2)^2+1\pmod7.
\]
Since \(-1\) is a nonsquare modulo 7, **every split of that total \(m\) has \(v_7(C_{k,\ell})=2\)**.

### All-depth valuation counts

For each fixed \(k\) and distinct \(\ell,\ell'\), the lifting-the-exponent identity gives
\[
v_p(C_{k,\ell}-C_{k,\ell'})=v_p(\ell-\ell')
\qquad(p=3,7),
\]
because \(v_3(5^L-1)=v_7(5^L-1)=2\), exactly the valuations of \(J\). Thus the map in \(\ell\) permutes each residue ring \(\mathbb Z/p^a\mathbb Z\). CRT gives independence across the two primes. The natural density in \(\ell\) of integers certified negative by these two places is exactly
\[
1-\left(1-\frac14\right)\left(1-\frac18\right)=\frac{11}{32}.
\]
This is the density of the certified subset. Other primes may supply additional obstructions.


Run `python3 -I -B verify.py`. The result is about a literal family with variable exponent, not a statement that the unshifted rank-7 C is representable or not. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
