# Wave 274 · Independent A303656 audit for #787

| Result | Verified scope |
|---|---|
| #2310 | Clean Lean 4.28.0 build of primitive odd Gaussian denominator extraction, both false mutations rejected, and symbolic compatibility with the original \(D=13\) orientation. |
| #2313 | Two genuine fixed-\(d\) integer corrections under the actual transfer cap. One passes only \(P\), the other only \(Q\). The joint denial is exhaustive for their two literal numerators. |
| #2311 | Exact reciprocal 2-SAT and private-lift reconstruction for the three specified H91 rows. The witnessed integer progressions have a fixed odd inert valuation. |

## #2310 · Primitive odd Gaussian denominator support

I independently fetched the two imported sources from their immutable refs. The rebuild started in an empty directory and passed both published SHA-256 checks. D13.lean is pinned to #2271 at df79d5ce84903e20077ee32fe9f92de9cb771e84 and Descent.lean to #2300 at 9c7ce984a3a7fe999748846312f38d1018d781f9. The toolchain was Lean 4.28.0, commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, with Std only. Both deliberately false assertions, \(5=1\) and \(17\mid65\), failed at their intended targets. The theorem audit lists only \(\mathrm{propext}\), \(\mathrm{Classical.choice}\) and \(\mathrm{Quot.sound}\). [Lean receipt](receipts/2310-lean.txt)

Write \(z=u+iv\), \(N=u^2+v^2>0\), \(W=(s-Na+i(t-Nd))/(2\bar z)\), and use the original oriented \(P_-=2W(W+za+izd)\), \(P_+=2(W+za)(W+izd)\). With \(a,s\) rational, \(d,t\) integral and \(as=A\in\mathbb Z\), integral \(P_-\) makes the rational trace integral through \(N(P_-)=U^2-(A+dt)^2\). The square \((Na+s)^2=2NU-(Nd)^2-t^2+2NA\) is integral. The monic quadratic with this integral sum and product \(NA\) then gives \(Na,s\in\mathbb Z\). The second output uses the difference
\[
P_+-P_-=2iz^2ad=(-4uv+2i(u^2-v^2))ad.
\]
For primitive \(z\) with odd norm, the common divisor of \(N\) and \(2(u^2-v^2)\) is 1. It follows that \(\operatorname{den}(a)\mid\gcd(N,d,|s|)\). This conclusion uses neither positivity of \(a\), nor \(d\) being a unit, nor any parity assumption on \(d,t\). The integer condition on the second axis is retained. Even with a rational second axis the two coordinates of the difference still force \(2ad\) integral, since \(\gcd(-2uv,u^2-v^2)=1\). They then give no separate denominator support. The formalized rational-\(t\) example has denominator 17 outside \(N=65\), even though \(dt=18469\) is an integer coprime to 65. [Pinned proof](sources/2310/GaussianExtract.lean) · [Boundary fixtures](sources/2310/GaussianExtractControl.lean)

For integral \(a,s,d,t\) and odd \(N\), the precise center gate under integral \(P_-\) is \(d\equiv t\pmod2\). Indeed, \((2W+z(a+id))^2=2P_-+z^2(a+id)^2\) is Gaussian integral. The square-root lemma gives \(2W\) integral: the square's norm makes the root's rational norm integral, and both doubled coordinate squares are therefore integral, forcing each reduced denominator to be 1. The two coordinates of \(2W\) have the same parity from \(2P_-\). Because \(u,v\) have opposite parity, the imaginary coordinate of \(2\bar z W\), equal to \(t-Nd\), determines that common parity. Thus both coordinates of the center are strict half-integers when parity fails. With \(a>0\), \(\gcd(N,d)=1\) and the parity equality, the full equivalence recovers \(a\) as a positive divisor of \(A\) and integral \(W\). Lean symbolically identifies the center and both products at \(z=3-2i\), for arbitrary rational inputs, with #2300's original D13 formulas.

Independent Gaussian multiplication matched all five published controls, including denominator 5 attaining the bound at \(N=65,d=5,s=60\), the nonprimitive odd example and the half-integral center. Supplementary arithmetic tests used the primitive nonsquarefree norm 625, and an odd \(A=115\) with \(\gcd(N,dt)=5\) but \(\gcd(N,d)=1\). For the even norm \(N=2\) at \(z=1+i\), both directions of the stated parity equivalence can fail outside its odd-norm domain. With \((a,s,d,t)=(1,2,3,2)\) the center and both products are integral despite opposite parities. With \((1,2,2,2)\) both outputs are integral but \(W=(1-i)/2\) despite equal parities. The formal result extracts factors from supplied input and yields no new row or height bound. [Independent receipt](receipts/independent.txt)

## #2313 · Actual transfer cap and exact squared-prime marks

The pinned stock reconstructs the fixed-\(d\) middle pair from its cyclotomic packets. Denote by \(a,b\) the source pair, by \(u,v\) the reduced transfer and by \(K=B_{612}\) the actual numerator cap. The independent replay reconstructs \(a\) by a mixed-radix product and an exact sorted-product rank, then checks both \(u\mid b\) and \(v\mid a\). With \(P=956353,\ Q=5301533\), the exact results are:

| \(U\bmod2^{32}\) | \(v\) | Row passed | \(U\bmod P^2\) | \(U\bmod Q^2\) |
|---:|---:|---:|---:|---:|
| 998199323 | 2029761836802313 | \(P\) | 328989257413 | 15877760961959 |
| 4009021531 | 159823905295313 | \(Q\) | 506990119068 | 17319933360410 |

The first point has \(P\)-valuation vector \((0,1,1,1,1,0,0)\) and \(Q\)-valuation vector identically zero. The second has \(P\)-valuation vector identically zero and \(Q\)-valuation vector \((1,1,0,1,0,0,1)\). Each vector is read from the literal difference \(U^2-3^{e_j}\bmod p^2\). The recomputed integral Gaussian factors meet all four original offset norms \(U-B,U-C,U+C,U+B\) after multiplying each factor norm by 2. The products give both original representations at \(25+U^2\). The ordinary-height inequality, both heads, orientation, and all 42 inert nondivisibilities pass for each point. [Pinned #2313](sources/2313/README.md) · [Independent exact checks](receipts/independent.txt)

The actual numerator sizes are 304 and 299 bits, both below the same 305-bit \(K\). Each contains 68477, whose exact base-3 order is \(1292=4\cdot17\cdot19\). Its full available order cofactor is 914 bits and exceeds \(K\). Hence any available order set covering either transfer exceeds #2309's cap. The elementary order test \(\gcd(u,3^{69768/19}-1)=1\) uses the original \(u\mid b\) and removed marker support. Every eligible prime order divides 69768, so that gcd is 1 precisely when none of the primes in \(u\) has order dividing \(69768/19\). There is no change to #2309's theorem for an available cofactor within its cap. [#2309 scope](sources/2309/README.md)

For a fixed literal numerator, ordinary height yields the exact denominator interval \([\lceil au/H\rceil,\lfloor au/L\rfloor]\). The orientation, dyadic head and two base rows give \(1\cdot4\cdot4\cdot4=64\) possible residues of \(v/u\) modulo \(13\cdot32PQ=2109176987485984\). Its span is less than four multiples of that modulus, so at most four candidates per word and at most 256 per numerator. At either marker, the derivative with respect to \(v/u\) is a unit: one term of the trace survives modulo \(p\), its coefficient is nonzero, and the base \(U\) is \(\pm1\). A full word step thus gives a unit slope for \(U^2\) after removing a factor \(p\). The four marked exponents forbid four distinct digits at the square level. The independent replay bypasses the affine formula and reads every candidate directly modulo \(P^2,Q^2\). The two lists have 98 and 4 base candidates. All of each list pass both mark checks, and none divides the source \(a\). This denies both rows jointly for exactly those two numerators. Other actual numerators and a sixth row remain open.

## #2311 · Reciprocal choices and private lifts

For each primary modulus, compare every row with a fixed deepest reader. Equal reduced prefixes suffice for all hard CRT congruences. A free valuation on a physical prime has just one owner. Its compatibility with the deepest prefix is a constraint on at most two signs, as is every hard comparison, so forbidding the inconsistent pairs produces 2-CNF. With a satisfying assignment, independently choose a finite accepting extension layer at each required prime and apply CRT. This covers conditions with finite accepting cylinders. The exact p-adic zero condition without such a cylinder is outside the rule. [Pinned #2311](sources/2311/README.md)

Independent matrix powering shows exact Pell step order \(229\cdot5039\) modulo \(5039^2\) and verifies the two inverse full reads. Their own \(W\) is a unit, equal to 500 modulo 5039. The two base-phase lists at 10079 and 161263 were found by traversing the complete prime-field periods. The finite differences on both lifted 161263 layers were units after division by the appropriate prime power, so the first digit is forced and the next has one excluded value for valuation 2. The independent generalized CRT checks include the same composite ladder \(t\equiv43494\bmod811\cdot1621\).

The unpinned solutions are \(+++\) and \(---\). The pins \(A+,C-\) are incompatible in the full panel although every pair remains feasible. Changing B's leading digit from 2760 to 9473 produces \(++-\) and \(--+\). Independent digit lifting reconstructs all three published representatives and verifies the common period \(397622200587208609104453811\) modulo the three specified prime powers. The separate arithmetic odd-XOR cycle is also impossible while each pair passes. Every witnessed H91 progression has \(v_{10079}(W)=1\), and its C row has exact \(v_{161263}(W)=2\). This establishes local/progression behavior for the specified rows and an inert obstruction on the attained progressions. A tenth integer remains unknown. [Independent CRT and valuation receipt](receipts/independent.txt)

## Reproduction and index

The source map verifies all 15 source blobs, including the two Lean dependencies and the exact stock. In this directory:

~~~sh
python3 -I -B verify.py
python3 -I -B verify.py --full --lean /path/to/lean-4.28.0-linux/bin/lean
~~~

The earliest verified onset remains #2219 at \(s=68\) and 224.202340770387 ppm. The \(s=67\) sufficient remainder of 125,842,296 ticks remains unpaid. Historical #367, #356, #693 and #765–774 and the #2060 asymptotic scope remain in place. Literal C/T and the global zero rate remain open. GitHub was read only.
