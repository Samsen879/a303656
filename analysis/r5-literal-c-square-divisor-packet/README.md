# Exact modulus saving for the literal-C width-two packets

I obtained a sharp obstruction to choosing \(X\) for modulus saving. **Every saving packet yields an actual square divisor of \(C\), and every square divisor gives a canonical packet.** After fixing the square divisor, the deep-side choice has an exact minimum numerator. The two coupled characters reduce that choice to at most two prime-power blocks. On literal \(C\), the character test has an explicit passing choice at the full modulus \(C\). No proper square divisor or root of \(-1\) was obtained. **\(C\) remains UNKNOWN.**

### Exact classification of the packets

Keep the previous notation \(P=39929\), \(T=PC\), \(G=\gcd(X^2,T)\), \(U=X^2/G\), \(V=TZ^2/G\), and \(L=\gcd(C,UV)\), where \(X/Z\ne0\) is primitive. Define
\[
g=\gcd(C,X),\qquad J=\gcd(g,C/g).
\]
Then
\[
\boxed{L=C/J^2.}
\]
At \(p^e\Vert C\), put \(t=\min(v_p(X),e)\). The loss in the modulus exponent is \(2\min(t,e-t)\), exactly twice the valuation of \(J\).

Conversely, fix **any** \(J^2\mid C\), put \(L=C/J^2\), and choose any unitary divisor \(B\mid L\). Assign the prime support of \(B\) to the deep side and the remaining support of \(L\) to the shallow side. The smallest positive numerator for this packet is
\[
\boxed{X_{\min}=JB,\qquad Z=1.}
\]
In fact, at a prime of \(L\) the shallow depth is \(v_p(J)\), and the minimum deep depth is \(e-v_p(J)=v_p(J)+v_p(L)\). At primes outside \(L\), the depths tie. These valuations give both the divisibility lower bound and its attainment. The exact Gaussian content attached to the tie block is
\[
H=J/\operatorname{sat}_J(L),
\]
where \(\operatorname{sat}_J(L)\) keeps the full prime powers of \(J\) supported on \(L\). Hence changing deep sides leaves both \(L\) and the two-sided denominator cost \(H\) unchanged.

This gives precise boundaries for selecting \(X\).

- With \(|X|\le B_0\), the least modulus is \(C/J_{\max}^2\), where \(J_{\max}\) is the largest \(J\le B_0\) with \(J^2\mid C\). A canonical numerator \(X=J_{\max}\) attains it.
- With a prescribed divisibility budget \(H\mid D_0\), the least modulus has exponent \(1\) at an odd-depth prime. At \(p^{2m}\Vert C\), its exponent is \(0\) if \(p^m\mid D_0\), and \(2\) otherwise. This describes the packet optimum before testing for roots.
- For squarefree inputs every packet uses the full modulus. On the promise \(C=p^2q\) with distinct odd primes, **one** strict-saving packet determines the complete factorization: its computed \(J\) is \(p\) and \(L=q\). This reduction needs no ordinate or root witness.

### Exact character and height filter

In the normalization omitting \(P\), the shared \(C\)-class of a genuine width-two point is \(\operatorname{sf}(B)\). The prime exponents in \(C\) and \(L\) differ by even integers, which gives this equality on the deep side. Thus the necessary coupled word is
\[
\Psi(B)=(-1,-1)\Psi(K),\qquad
\Psi(b)=(\psi_{1327}(b),\psi_{2287}(b)).
\]

Given the prime-power blocks of \(L\), the least \(B\) with a specified nonidentity word can be calculated in one pass over them. It is either the smallest single block with the target word, or the product of the smallest blocks with the other two nonidentity words. A minimal product cannot contain an identity word, two copies of the same word, or all three nonidentity words, since deleting those factors preserves the word and decreases the numerator. The resulting \(JB\) is an exact minimum for the packet and character filter. A rational point on the twist still requires the simultaneous square equations.

For **literal \(C\)**, \(\Psi(C)=(-1,-1)\). The independent canonical choice \(J=1,\ B=C,\ X=C\) therefore passes the coupled word with \(K=1\), in contrast to the shallower \(X=1\) choice. It gives \(L=C,\ H=1\). Its missing input is still a root of \(-1\bmod C\). A strict reduction of this modulus requires a nontrivial \(J^2\mid C\), which the known arithmetic has yet to supply.


### Independent scope check

The valuation identity follows by writing the local exponents of U,V as the positive and negative parts of 2v_p(X)-e when p divides X (then p does not divide Z); otherwise their product is divisible by p^e. For the mixed-power test, `python3 verify.py` recomputes the numerator, Hensel lift and Gaussian norm from scratch. The root in the test is not a root modulo literal C. The displayed character conditions are necessary only.
