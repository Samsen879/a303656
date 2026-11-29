The two-prime reserve test rules out **every certificate using two physical primes \(\ge 11\)** at \(H=268=3^5+5^2\) and modulus cap \(M=3{,}415{,}104\). The test needs eight forcing shifts, 13 retained small-prime states, and seven residue buckets obtained from pair differences. Together with the zero- and one-prime checks, it proves that only \(2,3,7,11\) can occur as useful primes at this cap, and recovers the exact minimum modulus.

The product charge is essential in this example. One of the 13 states can be completed geometrically by 19 and 31, and actual prime-square rows realize that completion on the forcing set. Their modulus product with the head is \(11{,}101{,}472\), above the cap. A separate \(H=128\) control has a true two-prime completion of its fixed head.

### Exact two-prime test

A certificate chooses at most one row \(a\bmod p^e\) per physical prime. Each row keeps \(a-H\) locally representable as two squares. The rows collectively reject every earlier numerical shift \(h=3^c+5^d<H\), with rejection meaning that \(a-h\) is locally impossible as two squares. The certificate cost is the product of the prime-power moduli. A useful odd prime is \(3\bmod4\), costs at least \(p^2\), and can reject only shifts in the single class \(a\bmod p\).

Fix a set \(F\) of earlier shifts and a reserve \(P\) of odd inert primes. Let \(p_0<p_1<p_2\) be its three smallest primes. If \((p_0p_1p_2)^2>M\), at most two reserved primes occur. To test the branch with two, tabulate the masks \(A\subseteq F\) covered by the other primes at cost at most \(\lfloor M/(p_0p_1)^2\rfloor\). Retain the cheapest cost \(m\) per mask and discard a state when a superset costs no more. This is safe because a larger covered set leaves a smaller residue-cover problem.

For \(D=F\setminus A\), compute the minimum product \(b(D)=pq\) of **distinct** reserved primes whose two residue classes cover \(D\).

- If \(|D|\le2\), use \(p_0p_1\).
- Otherwise one class covers at least two members of \(D\). Every possible prime for that class divides a difference of two forcing shifts. Factor those differences once to build the buckets \((p,r)\mapsto\{h\in F:h\equiv r\bmod p\}\) with at least two members.
- For each bucket that hits at least two members of \(D\), remove its entire class from \(D\), leaving \(E\). If \(|E|\le1\), the cheapest second prime is the smallest member of \(P\) other than \(p\). Otherwise it is the smallest such prime dividing \(\gcd_{h\in E}(h-h_0)\), where \(h_0\in E\). Take the minimum product over these bucket choices.

Every two-class cover appears in this procedure, and every returned pair admits the indicated class cover. Thus \(b(D)\) is exact **for the residue-class relaxation**. A true two-row extension necessarily satisfies \(m\,b(D)^2\le M\). This inequality charges the two actual prime bases. It leaves all deeper digits and endpoint legality at the reserved primes to any subsequent test.

### Native proof and controls

For \(H=268\), take \(P=\{p\ge11:p\equiv3\bmod4,\ p\text{ prime}\}\) and the forcing set
\[
F=\{8,26,28,52,134,152,244,248\}.
\]
The two-prime head budget is 78. Every retained state leaves at least three forcing shifts. Only one state even admits two residue classes, with \(m=32\), \(D=\{28,134,152,248\}\), and \(b(D)=19\cdot31\). The partition is \(\{134,248\}\bmod19\) and \(\{28,152\}\bmod31\).

The dyadic row \(0\bmod32\) realizes this head. Both odd rows are individually affordable with it, and the cheapest pair price \(32(11\cdot19)^2\) also fits. The only geometrically viable pair costs \(32(19\cdot31)^2>M\). The rows \(0\bmod32,\ 1\bmod361,\ 59\bmod961\) actually reject all eight forcing shifts at \(n=3{,}572{,}096=268+212^2+1878^2\). This control concerns the forcing set.

On all 21 distinct earlier shifts, the zero-reserve check fails. The one-reserve check leaves one possible state, with \(m=28{,}224\), \(D=\{6\}\), and \(p=11\). Its lower cost is already \(28{,}224\cdot121=M\). The rows \(48\bmod64,\ 2\bmod9,\ 0\bmod49,\ 17\bmod121\) attain it at \(544{,}880=268+54^2+736^2\).

For the positive two-reserve control, \(H=128=3+5^3\). The fixed head \(1\bmod4,\ 7\bmod9\) leaves exactly \(\{8,32,52\}\). Their difference gcd is 4, so a single reserved row cannot finish this head. The row \(19\bmod121\) rejects 8 and 52, and \(13\bmod361\) rejects 32. Both rows hold at \(2{,}226{,}661=128+322^2+1457^2\). The modulus is \(36(11\cdot19)^2=1{,}572{,}516\), the cheapest possible two-reserve cost for that fixed head.

These are statements about certificate moduli and the displayed witnesses. They give no bound on the least witness integer or on witness height for a prescribed target.

### Standalone replay

Run with `--oracle` to check the two-prime exclusion by a separate literal residue-bucket calculation. The head catalogue at budget 78 is also checked against all residues at every affordable head power.

The reduced head generator retains every undominated mask. At 2, a lift to \(2^e\) adds a rejection only at \(a=h+3\cdot 2^{e-2}\). At an odd inert prime, a lift adds a rejection only at even \(e\), above a prefix \(a\equiv h\bmod p^{e-1}\). Among its top digits, it suffices to test those read by the shifts or endpoint plus one unused digit. All unused digits behave identically. Any lift adding no rejection has a cheaper projection that keeps the endpoint legal.

The independent `--oracle` run matched both the cost obstruction and the literal two-reserve control.
