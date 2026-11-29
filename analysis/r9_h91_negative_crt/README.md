# Exact H=91 negative conditions and a conditional completion

This follows #184's full sixteen-positive, forty-seven-negative gate, not the easier task of omitting selected boundary sources. Let $A$ be the 16 required half-source offsets. The 47 negative expressions are $t+e$ for each even predecessor offset of an excluded even target, and $2t+o$ for each odd source offset in the full hull that is 1 modulo 4.

## Verified real near miss

At $t=1682346754368$ every $t+a$ for $a\in A$ is a norm, and every one of the three even target holes really is empty. This gives 43 even targets. It is **not** an actual counterexample: there are eight valid odd sources when the full 123-source hull is included. The complete inner-source/target counts are 19 and 74. The supplied independent arithmetic replays the source table and the exact checksum; as a positive boundary example, $2t-31=743113^2+1677044^2$ produces an odd target inside the window by adding 34.

## A CRT tool, and exactly where a conjecture is used

For each negative form $ct+b$, choose a different inert prime $p>127$ at which $c$ is a unit and $ca\ne b\bmod p$ for every $a\in A$. This is possible because each signed offset difference is a nonzero integer. Set $ct+b=p\bmod p^2$. Every such form then has odd valuation exactly one at its assigned prime over the full resulting progression, and the assigned prime divides none of the positive forms. The deterministic checker selects and certifies all 47 assignments.

Use initial phases $t=64\bmod256$, $t=63\bmod243$, and $t=p^2\bmod p^3$ for $p=5,7,11,13,19,23$. After all CRT conditions are joined, write $t=t_0+Mv$. For each positive form factor out $g_a=\gcd(t_0+a,M)$. The checker verifies that every $g_a$ is itself a norm and that each deflated form
$$
(t_0+a+Mv)/g_a
$$
equals 1 modulo 4 identically. Indeed all inert factors of $g_a$ have even exponent, and all remaining prime factors of $g_a$ are split or 2. At every prime dividing $M$, each deflated slope is zero modulo that prime and its constant nonzero; outside $M$ the prime is at least 17, and at most 16 distinct linear forms are each excluding at most one residue. The tuple is thus admissible.

Under the [Dickson linear prime-tuple conjecture](https://www.cambridge.org/core/journals/journal-of-the-london-mathematical-society/article/abs/on-primes-and-powers-of-a-fixed-integer/13D0F25F270AFC4657C0F948D8A2FD12), all sixteen deflated forms are simultaneously prime for infinitely many positive $v$. Their primes are split, so multiplying back by $g_a$ realizes every needed norm. Then $B_{\rm in}=16$ and $U=43$ (a strict improvement over $35/13$ at length 91). This conditional completion is not an unconditional existence proof; no complete actual $t$ is provided. Even the generator's certified unconditional negative classes do not settle the sixteen simultaneous norm requirements.

Run `python3 crt_negative.py` and `python3 partial.py`, both standard library. The latter factors only the small fixed actual window; it is not an unbounded search or probabilistic test.
