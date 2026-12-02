# Literal full-modulus bit length and earlier exact L20 onset

The exact full modulus clears the $250\cdot2^{22}$ gate. With the same adaptive Stepanov tail, both strict scalers passed for **every real $X\ge 2^{1\,047\,990\,034}$**.

| Scaler | Strict ceiling on the A303656 exception fraction in $(X,2X]$ |
|---|---:|
| Physical moment | **7.3500360690373099%** |
| Safe moment | 7.3532908954712705% |

This lowers $\log_2 X_0$ by $4{,}780{,}270$ from the preceding onset and by $585{,}966$ past the requested gate. The preceding physical ceiling of $7.3256942266275122\%$ still applies from its later onset.

### Exact modulus and the next barrier

I computed the literal $Q=\operatorname{lcm}(q_Z,L_3(27225),L_5(10000))$, with $Z=2^{26}$. The reservoir construction below uses exact cyclotomic division and integer LCM.

| Integer | Bit length |
|---|---:|
| $q_Z$ | 96,817,986 |
| $L_3(27225)$ | 357,097,712 |
| $L_5(10000)$ | 70,580,784 |
| $\operatorname{lcm}(q_Z,L_3(27225))$ | 453,562,528 |
| $Q$ | **523,994,786** |

The reservoir identity $L_b(H)=\prod_{j\le H}\Phi_j(b)$ accounts for repeated prime powers exactly. For $p\nmid b$, the identity
$
v_p(b^r-1)=\sum_{k\ge1}\mathbf1_{\operatorname{ord}_{p^k}(b)\mid r}
$
and divisor inversion show that $v_p(\Phi_j(b))$ counts the $k$ whose order is exactly $j$. Summing over $j\le H$ gives the maximum valuation among $b^r-1$ for $r\le H$. The $p\mid b$ valuations vanish.

With $B=\operatorname{bitlength}(Q)$ and $\ell=2(B+231)$, the required lattice guard follows directly:
$
\log(\sqrt X/Q)-230\log2>\log2
\qquad(X\ge 2^\ell).
$
This replaces the additive log bound only in the lattice guard. The independent reservoir and Euler-capacity estimates are still charged as before. The AP reserve at the new point is exactly
$
\ell/8192-(4\cdot25820+400)=99321737/4096>0.
$
The signed scan recomputed the two low payments as $56893936708614$ and $36677918196458$ in units of $10^{-18}$. The full omitted-tail payment remains $303400698639514451$ in units of $10^{-24}$. Both scalers retain $Q_I$, the endpoints $X-\sigma,2X-\sigma$, all label multiplicities, and the denominator $\lfloor2X\rfloor-\lfloor X\rfloor$.

At $X=2^{249\cdot2^{22}}$, the actual modulus satisfies $Q/\sqrt X>2^{1\,803\,937}$. Thus the current full-period lattice condition fails there even with zero reserve. Keeping the 230-bit reserve would require removing more than $1{,}804{,}167$ bits of modulus and paying the newly omitted terms, or replacing the full-period transfer with a bound on the physical discrepancy of the individual conductors. This is a barrier for the present transfer, independent of slack in its upper bounds.



### Reproduce

With exact #2584 head 790918fb93e40cd8e42f7fdbad2f5449f56daa8a and its frozen dependencies, install system GMP and run `python3 -I -B a303656-stage-L20-ranked/replay_L20_exact_full_q.py . full hex`. The verifier constructs the original full Q exactly, computes the lattice guard from its bit length, then runs both strict rational scalers. The separate capacities and physical endpoints retain their prior accounting.
