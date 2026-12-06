# An all-plus row-73 obstruction at a real six-row D13 minus axis

**Row 73 is impossible at the literal mask-15 minus axis, for every positive divisor \(d'\mid S\).** This holds across all plus factor splittings and all ternary exponents. A distinct integer pair obtained by changing both axes passes row 73 and all structural checks. Its only passing row is 73. A joint move retaining the original six rows remains open.

### Exact obstruction and transfer rule

Write \(ab=A\), \(d't'=S\), and \(M=169a^2+b^2\). The original integer satisfies
\[
26U=M+169(d')^2+(t')^2.
\]
The seven original powers modulo 73 are \((1,8,1,8,1,8,1)\), so row 73 requires \(U\equiv\pm1\pmod{73}\).

At the mask-15 axes, \((a,b)\equiv(0,2)\), \(M\equiv4\), and \(S\equiv9\pmod{73}\). Every \(d'\mid S\) is a unit. Setting \(Y=(d')^2\), either sign would require
\[
169Y^2+(4-26\epsilon)Y+81=0,\qquad \epsilon\in\{1,-1\}.
\]
For \(\epsilon=1\), the discriminant is the nonsquare \(40\). For \(\epsilon=-1\), the two roots are \(29,30\), both nonsquares. This gives the all-divisor veto before any height or square-level test.

The same calculation gives a filter for **any** minus exchange. Since \(v_{73}(A)=1\), exactly one of \(a,b\) is a unit, so \(M\bmod73\) is a nonzero square. The only possible classes for row 73 are
\[
3,8,9,16,23,24,35,38,49,50,57,64,65,70.
\]
Classes \(35,38\) have eight possible residues of \(d'\bmod73\). Each other listed class has four. At fixed actual \(M\), every allowed residue has **69** exact row-73 lifts modulo \(73^2\). Indeed, the derivative of \(169(d')^2+S^2/(d')^2\) can vanish only when \((d')^2\equiv\pm S/13\), whose two values \(40,33\) are nonsquares. The four distinct odd-index target powers modulo \(73^2\) therefore forbid exactly four high digits. These counts describe local lifts of the plus coordinate. Divisibility by the literal \(S\) still has to be checked.

### Physical controls and six-row uniqueness

Starting from the actual mask-15 pair \((a,d)\), the following exchange gives a new physical point:
\[
a'=\frac{229a}{613},\qquad
d'=\frac{1981703105982814843334309489\,d}{193\cdot3^{52}}.
\]
Both divisions and both complementary divisions \(A/a'\), \(S/d'\) are exact. The exchange changes \((M\bmod73,d\bmod73)\) from \((4,19)\) to \((57,58)\). The new point has \(v_3(d')=21975\), \(U'\bmod2^{32}=400792091\), and \(U'\bmod73^2=4746\). Its row-73 valuations are exactly \((1,0,1,0,1,0,1)\). I checked the original \(3-2i\) integer coordinates, both signed Gaussian products and norm identities, both heads, ordinary height, all 49 row tests, and all 42 inert tests.

I also checked uniqueness of the old six-row point at fixed \(a\) in a separate **33-piece plus inventory**. It has 32 binary pieces and the piece \(17\) of capacity two. Its full-capacity product is \(S/3^{22610}\). Across its \(3\cdot2^{32}\) allocations and all 22,609 middle exponents, the only plus divisor preserving the six original rows is mask 15.

The proof joins the four necessary base root sets at \(1181,5501,956353,5301533\) and the physical orientation at 13. Raising \(d'=c3^\ell\) to the respective orders \(20,44,68,76,3\) removes \(\ell\). The projected menu sizes are \(2,2,4,4,1\). Exact half-lists of sizes 98,304 and 131,072 yield one core, with codes `(1074091286,1364201473)`. The exact ordinary-height interval at fixed \(a\) has endpoint ratio below 3, so the core has at most one height-compatible exponent. Its exponent is 22027, the verified mask-15 point. The all-divisor row-73 veto above is independent of this inventory.


Run `python3 -I -B verify_veto.py`. The independent root replay reproduced the exact all-plus modular rejection, two original integer controls, exact local menus, and the unique six-row plus core within the stated 33-piece inventory. The portable stock list was independently reconstructed from the source archive; the verifier checks its full actual binary factor product and exact multiplicities. The all-plus rejection does not rely on this inventory. Related #2374 and #2357. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. No seven-row result at the fixed mask or in a new branch is asserted.
