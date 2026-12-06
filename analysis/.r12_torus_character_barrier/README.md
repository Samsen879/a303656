# A primewise character barrier for Pell local power cosets

**The Pell factor equations cannot force the 7177-character needed by the five-row obstruction.** This holds for all three factors, even after imposing the fixed power coset $\beta^R T(\mathbb F_p)^M$. There is also a counterexample on the **actual frozen orbit**: the split prime $145681$ divides the first $B$ factor at $k\equiv186,455\bmod607$ and supplies the character column that breaks the quotient invariant.

### Barrier from ramification

Let $U=y+w\sqrt{250}$ have norm one, $Z=2yw$, and $X=U^4+U^{-4}=2+1000Z^2$. For $A=t+8$ and $B=B_1B_2$, with $B_1=10Z^2+3$ and $B_2=50Z^2+3$, the three monic polynomials in $U$ are
$
\begin{aligned}
F_A(U)&=(U^8+178U^4+1)^2-16400U^8=2000U^8 A,\\
F_1(U)&=U^8+298U^4+1=100U^4B_1,\\
F_2(U)&=U^8+58U^4+1=20U^4B_2.
\end{aligned}
$
Their reductions are separable outside the respective sets
$
\{2,5,41,911\},\qquad \{2,3,5,37\},\qquad \{2,3,5,7\}.
$
For $F_A$, the two traces $-178\pm20\sqrt{41}$ are distinct away from $2,5,41$, and the norms of their differences from $2$ and $-2$ are $16000$ and $14576=16\cdot911$. For $F_1,F_2$, the relevant discriminants are $298^2-4$ and $58^2-4$. Passing from $U^4$ to $U$ adds only 2, since every root is nonzero.

For any one branch take the splitting field over $\mathbb Q(\sqrt{250})$ of $F_i(\beta^R V^M)$, then its normal closure over $\mathbb Q$, with $i,\sqrt5,\sqrt{113}$ adjoined. Call the result $L$. The leading coefficient is a unit, and the substitution adds ramification only at primes dividing $M$. This follows by reducing the polynomial and its derivative at the remaining primes, where its roots are nonzero and simple. The same argument applies to the conjugate polynomial. In particular $L$ is unramified at 101 and 7177, since $M\bmod101=85$ and $M\bmod7177=4459$.

Every nontrivial quadratic subfield of $\mathbb Q(\sqrt{101},\sqrt{7177})$ ramifies at one of those primes. Its intersection with $L$ is therefore trivial. Chebotarev gives infinitely many primes splitting completely in $L$ with **any prescribed pair of characters at 101 and 7177**. At each such prime a reduced root $V$ gives a point in the power coset. The added square roots fix the characters at 5 and 113 to $+1$. [Chebotarev’s original theorem](https://doi.org/10.1007/BF01206606)

In particular, on **each** branch the local model admits $(p/5)=(p/113)=(p/101)=+1$ and $(p/7177)=-1$. This gives column 16 for either an $A$-side or a $B$-side prime in the previous five-row encoding. The known column 48 from $(5,1,5)$ gives $48\mathbin{\mathrm{XOR}}16=32$, the alignment target. Thus universal individual characters of this local power-coset model cannot exclude the target. The argument neither determines the unknown cofactor support at a fixed index nor replaces the actual subgroup $\langle\beta^M\rangle$ by the power image when claiming an actual orbit hit.

### Actual orbit and strict control

At $p=145681$, the $U^4$ step has exact order 607. Of its 607 phases, just $186$ and $455$ have either $B$-trace, and both have trace $-298$. At these representatives the first factor has valuation one, with $B_1/p\equiv47959,86791\bmod p$, respectively. The valuations persist on the corresponding progressions of step $607p$. This is a split prime offering column 16 on the actual orbit. It does not imply that any of those indices meets the other five-row hypotheses or the H91 requirements.

Conversely, $269$ has the same relevant $B$-side characters and a genuine modular conic root of $B_2$. On the frozen orbit $\beta^M=1\bmod269$, and neither factor vanishes at $\beta^R$. This verifies the distinction between the two scopes.



Run `python3 -B replay.py`. The Chebotarev statement concerns the power image, not the narrower actual cyclic orbit; that orbit has a separate exact countercontrol.
