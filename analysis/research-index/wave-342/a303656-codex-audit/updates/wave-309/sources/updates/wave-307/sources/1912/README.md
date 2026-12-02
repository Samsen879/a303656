# Exclude six literal Xi rows in a 71-block exact meet-in-the-middle panel

Exact modular product joining excludes both six-row extensions across 157,440,805,199,872 distinct bounded divisor assignments with fixed plus divisor and D=13. Ordinary-height five-row control replays actual integer coordinates. Larger moves, other plus divisors and internal block splits remain open. Root compiled and completed all branches.

The accepted \(D=13\) chart still has five verified rows. I built a different exact search that holds the accepted plus-axis divisor fixed and inverts the six row conditions into a product join over actual minus-axis factors. It ruled out both extensions of the accepted five rows in a family of **157,440,805,199,872 distinct divisor assignments**. Neither extension reached a common residue even modulo the six primes.

The family allows every one of 71 actual coprime blocks to move, with a total exponent-change budget of six in each of two halves. The dyadic, 3-adic and three marked-prime allocations are taken separately. The scope is fixed \(D=13\), fixed plus divisor, and the stated block budgets. Other plus divisors, internal decompositions of the coprime blocks, and larger movements remain open.

| Required base rows | Budget per half | Full residue matches | Verified ordinary-height targets |
|---|---:|---:|---:|
| Accepted five | 4 | 399 | 1, the accepted target |
| Accepted five + 956353 | 6 | 0 | 0 |
| Accepted five + 5301533 | 6 | 0 | 0 |

### Exact inverse and physical lift

Write \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\), and \(S=(B+C)/2\). Fix the accepted divisor \(d\mid S\), put \(t=S/d\), and set \(R=169d^2+t^2\). For \(a\mid A\), the chart gives \(26U=169a^2+(A/a)^2+R\). The ordinary interval is \(B<U\le\lfloor\sqrt{2B^2+25}\rfloor\). The replay verifies both integer norm coordinates directly for the control \(U\equiv174009051\bmod2^{32}\).

Strip \(a=K u\), where \(K\) contains the powers of \(2,3,13,73,956353,5301533\). The heads and coordinate integrality leave 32 choices of \(K\). At 2 the checker exhausts the odd residues modulo 128 and obtains \(v_2(a)\in\{1,3\}\). At 3, both \(d,t\) vanish and \(U\equiv2\) forces one of \(a,A/a\) to be a unit, so \(v_3(a)\in\{0,22610\}\). At 13, \(t\) is a unit and \(A\) vanishes, so the coordinate numerator forces \(13\mid a\). The three remaining primes each occur once in \(A\) and may go on either side.

For any required row prime \(p\), put \(w=u^2\), \(g=169K^2\), and \(h=(A/K)^2\). The literal label pattern gives the base condition \(U=\pm1\bmod p\). The exact inverse menu consists of the nonzero square solutions of
\[
g w^2+(R\mp26)w+h=0\pmod p.
\]
There are 64 CRT addresses per branch for the five rows and **128** for either six-row panel. The missing prime alone has two addresses per branch. For each of those addresses and each left product \(x\), the right product must equal \(w/x\) modulo the missing prime. A bucket lookup finds those right products, and a full six-prime product check retains every simultaneous match. The two six-row runs each made 156,866,048 bucket probes and checked 658,504,646 and 118,809,910 projected pairs, respectively. Every operation is exact.

For the physical lift, let \(N(w)=gw+h/w+R\) modulo \(p^2\). Replacing \(w\) by \(w+py\) changes \(N(w)^2\) by
\[
py\cdot 2N(w)(g-h/w^2)\pmod{p^2}.
\]
For each base-hit label this forbids one next digit when the multiplier is nonzero. When the multiplier is zero, the label forbids every digit or none according to its initial squared gap modulo \(p^2\). On the accepted allocation at \(p=73\), the base root is 50, the forbidden digits are \(7,15,46,68\), and the actual digit is 58. The same exact checker verifies four forbidden digits at each of the two base roots of each missing prime. These are local controls. The five-row positive control also passes the original six inert reads, the height condition and both integer norm identities.

### Standalone replay

Save the two blocks as `join.cpp` and `replay.py`. Run `g++ -O3 -std=c++17 join.cpp -o join` and `python3 replay.py ./join`.


