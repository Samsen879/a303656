# Walk only the ramified Pell cycle to test the opposite edge

Constant-space exact cycle symmetry gives a split or principal outcome from the opposite edge of the literal candidate, without constructing the fundamental unit. Only the first literal transitions and independent controls checked; no literal endpoint or factor, C/T still UNKNOWN.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I obtained an exact test that starts at the candidate \((N,N)\) and walks its **own** reduced cycle. The first opposite symmetric edge either confirms that \((N,N)\) is on the principal cycle or gives a proper saturated factor of \(C\). The test does not require constructing the fundamental Pell unit or traversing the principal cycle first. I verified the literal starting transitions and recovered factors and two-square coordinates on controls. The literal opposite edge remains uncomputed.

### The opposite-edge test

Let \(D=CN\), \(s=\lfloor\sqrt D\rfloor\), and write a reduced state as \((P,Q)\) for \(\alpha=(P+\sqrt D)/Q\). Start at
\[
A=(N\lfloor s/N\rfloor,N).
\]
This is \((N,N)\) for the literal input. Its first step keeps \(P\) fixed, so the starting edge is symmetric. Stop at the first later edge that also keeps \(P\) fixed.

The initial lattice is the ramified ideal \((N,\sqrt D)\) up to scaling. Its square is \((N)\), so it is invertible with multiplier ring \(\mathbb Z[\sqrt D]\). Each continued-fraction step scales the lattice and preserves this ring. A return after \(L\) steps gives a lattice automorphism whose determinant is \((-1)^L\), hence a unit of that norm. The previously proved absence of a negative unit forces \(L\) even. Reversal \(R(\alpha)=-1/\bar\alpha\) sends the state at index \(j\) to the state at index \(1-j\bmod L\), because it interchanges the endpoints of the starting edge. Thus the first later symmetric edge occurs at \(j=L/2\).

At that edge \(Q\mid2P\). An even \(Q\) would force \(P\) odd and \(v_2(Q)=1\), while \(D\equiv5\bmod8\) would make \((P^2-D)/Q\) even. That contradicts primitivity. Therefore \(Q\mid P\), \(Q<\sqrt D\), and \(Q\) is a saturated divisor of \(D\). The three outcomes are:

- **\(Q>1\)** gives the factor \(\gcd(Q,C)\). It is proper because \(Q<\sqrt D<C\), and it is nontrivial because \(N\) is prime and the unique symmetric state with \(Q=N\) is the starting state.
- **\(Q=1\), odd index** reaches \((s,1)\) and proves the candidate is on the principal cycle. The half-path produces a generator of norm \(-N\), giving the uniform branch \(Ca^2-Nb^2=1\). This is the only possible principal outcome for the literal input.
- **\(Q=1\), even index** produces a generator of norm \(+N\), and hence actual two-square coordinates. If \(p/q\) is the convergent of the starting quotient through the last step, the generator is \(Np-P_0q-q\sqrt D\), up to sign. Its norm gives \(N(p-(P_0/N)q)^2-Cq^2=1\), so \(c(p-(P_0/N)q)\) is a square root of \(-1\bmod C\). A Gaussian gcd recovers the coordinates. Only the convergents modulo \(C\) are needed.

For the literal start, the first transition is \((N,N)\to(N,2370^2)\). The next digit has 811 bits, and the resulting denominator is coprime to \(C\). These exact checks do not identify the opposite edge. The algorithm uses a constant number of \(O(\log D)\)-bit integers, with no claim that the literal number of steps is tractable.

### Standalone replay

Run `python3 -I -B check.py` in this directory.
