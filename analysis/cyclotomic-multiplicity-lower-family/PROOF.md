# An explicit high-multiplicity family from two equal shifts

Let \(a(N)\) count the original A303656 labels \((u,v,c,d)\) with \(0\le u\le v\), \(c,d\ge0\), and
\[
u^2+v^2+3^c+5^d=N.
\]
For \(s\ge1\), set \(k=21^s\) and \(N_s=9^k+25^k+28\). Then
\[
\boxed{a(N_s)\ge 2^{(s+1)^2+1}.}
\]
The proof constructs that many different witness quadruples without factoring \(9^k+25^k\). The values increase strictly and are \(6\bmod8\). In particular they are disjoint from the family \(5^m+2\) with \(m\equiv1\pmod6\), whose inputs are \(7\bmod8\). [Public OEIS definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq)

## Two literal shifts and their exact contribution

For an integer \(k\ge1\), put \(R_k=9^k+25^k\) and \(N(k)=R_k+28\). The two ordered exponent labels
\[
(c,d)=(3,0),\quad(1,2)
\]
have the same numerical shift, since \(27+1=3+25=28\). Every canonical square pair of \(R_k\) gives one witness at each label. The labels are distinct even though their shifts agree.

The pair \((3^k,5^k)\) is primitive. For an odd prime \(p\equiv3\pmod4\), divisibility of a sum of two squares by \(p\) forces divisibility of both coordinates because \(-1\) is nonsquare modulo \(p\). Thus every odd prime of \(R_k\) is \(1\bmod4\). Also \(R_k\equiv2\pmod8\), while \(R_k/2\equiv2\pmod3\), so the factor of two has valuation one and \(R_k/2\) is not a square.

For completeness, the Gaussian integers are Euclidean by rounding the real and imaginary quotient coordinates. The prime \(2\) is a unit times \((1+i)^2\). For an odd prime \(p\equiv1\bmod4\), pairing inverse residues proves \((p-1)!\equiv-1\pmod p\). Pairing the two halves then gives \(((p-1)/2)!^2\equiv-1\pmod p\). If \(x^2\equiv-1\pmod p\), the product \((x+i)(x-i)\) is divisible by \(p\) in \(\mathbb Z[i]\), while its two factors are not. Unique factorization therefore splits \(p\) into two conjugate Gaussian primes, both of norm \(p\). The two primes are nonassociate because a Gaussian number associated to its own conjugate has a zero coordinate or equal absolute coordinates, giving a square or twice a square as norm.

If \(e_p=v_p(R_k)\) for each odd prime divisor, there are \(\prod_{p\text{ odd}}(e_p+1)\) Gaussian allocations up to units, since the \(e_p\) exponents can be divided between the two conjugate primes in \(e_p+1\) ways. The factor \(1+i\) occurs once. Conjugation complements each allocation. It fixes none because that would make all \(e_p\) even and \(R_k/2\) a square. Unit multiplication and conjugation give exactly one canonical pair \(0\le u\le v\) per orbit, by taking absolute coordinates and sorting them. Thus the exact combined contribution of the two specified shifts is
\[
\prod_{\substack{p\mid R_k\\p\ {\rm odd}}}(e_p+1).
\]
The formula concerns these two shifts. Other exponent labels can contribute additional witnesses.

## Many coprime groups of factors

Suppose now that every prime dividing \(k\) is \(3\bmod4\), allowing \(k=1\). In particular \(k\) is odd. For \(d\mid k\) let \(F_d=\Phi_{2d}(9,25)\), using the homogeneous cyclotomic polynomial. There is an integer factorization
\[
R_k=\prod_{d\mid k}F_d.
\]
Indeed, the roots of \(X^k+1\) have exact orders \(2d\) for \(d\mid k\). The primitive-root polynomials are monic over the integers by induction in the factorization of \(X^n-1\), since monic division preserves integrality. Homogenizing yields the displayed identity. All \(F_d>1\). For \(d=1\) the factor is \(34\). For \(d>1\) the primitive roots occur in complex-conjugate pairs, and each factor \(9-25\zeta\) has absolute value at least \(16\), giving a positive real product greater than one.

The \(F_d\) are pairwise coprime at these exponents. The first block \(F_1=34\) contains the only factor of two. If an odd prime \(p\) divided distinct \(F_d,F_e\), it would divide \(R_k\), hence would be \(1\bmod4\). So \(p\nmid k\), and \(p\ne5\) because \(9^k\) is a unit modulo \(5\). The value \(9/25\bmod p\) would then be a common root of two factors of \(X^k+1\) in the field, contradicting squarefreeness. A root of \(X^k+1\) is nonzero, and its derivative value \(kX^{k-1}\) is nonzero.

Each block consequently contributes at least one new odd prime of \(R_k\). If \(3\mid k\), the block \(F_3=9^2-9\cdot25+25^2=481=13\cdot37\) can be split into two coprime blocks. There are
\[
b(k)=\tau(k)+\mathbf1_{3\mid k}
\]
blocks after this split, including \(34\), where \(\tau(k)\) is the number of positive divisors of \(k\). The exact two-shift contribution is at least \(2^{b(k)}\). For \(k=21^s\) there are \(\tau(k)=(s+1)^2\) divisors and the split applies for \(s\ge1\), yielding the stated bound. Since \(\log N_s=21^s\log25+O(1)\), this bound also gives
\[
\liminf_{s\to\infty}\frac{\log a(N_s)}{(\log\log N_s)^2}
   \ \ge\ \frac{\log2}{(\log21)^2}.
\]

## Explicit witnesses from Gaussian gcds

The coprime blocks can be calculated by exact integer division, without finding their prime factors. In order of increasing \(d\mid k\), divide \(9^d+25^d\) by the already computed factors \(F_e\) with \(e\mid d\) and \(e<d\). Split the block \(481\) as above. Keep \(34\) first.

Take \(z=3^k+i5^k\). For each rational block \(B_j\) take \(g_j=\gcd_{\mathbb Z[i]}(z,B_j)\). The gcd can be computed by Euclidean division with integer rounding. Its norm is exactly \(B_j\). For an odd split \(p^e\) in \(B_j\), the full exponent \(e\) lies in just one of the conjugate Gaussian primes in \(z\). In fact a common divisor of \(z\) and \(\overline z\) divides \(2\) by the integer coprimality of \(3^k,5^k\). The rational \(B_j\) contains both conjugate primes at exponent \(e\), so the gcd extracts the full allocation in \(z\). For the factor of two in \(34\), \(z\) contains \(1+i\) exactly once and the rational block contains it twice, so the gcd extracts it once.

Fix \(g_1\) at the block \(34\). At each other block independently choose \(g_j\) or \(\overline{g_j}\), multiply all choices, and take the absolute and sorted coordinate pair. Distinct choices cannot be associates: at a switched block an odd split factor changes orientation, and no other block contains its rational prime. They cannot be conjugate associates either, since the orientation of \(17\) in the first block was held fixed. Thus the construction generates \(2^{b(k)-1}\) distinct canonical square pairs. Appending each of the two literal shift labels produces \(2^{b(k)}\) distinct witnesses.

The restriction on the exponent primes is used in the coprimality proof. For instance at \(k=17\), which lies outside that restriction, \(F_1\) and \(F_{17}\) share exactly \(17\). The quotient \((9^{17}+25^{17})/(9+25)\) is odd, and its seventeen alternating terms each reduce to \(25^{16}\pmod{17}\) using \(9\equiv-25\pmod{17}\).

## Finite checks and scope

- At \(k=1\), \(N=62\) has exactly two witnesses from the selected shifts and six total by direct enumeration. For example \((0,6,0,2)\) is an additional witness at another shift.
- At \(k=3\), \(N=16382\) has exactly eight witnesses from the selected shifts and 31 total. Both direct enumeration and a separate small factorization verify the selected-shift count.
- At \(k=21\) and \(k=441\), the checker verifies every constructed quadruple and its distinctness, giving 32 and 1024 witnesses, respectively. These steps do not factor the large residuals.

The growing bound counts literal distinct quadruples on the single specified sequence of ordinary inputs. It uses two exponent labels. The exact product formula also applies there to any additional square pairs at those two labels. Contributions from the other feasible exponent labels are outside the construction.

## Local replay

Use Python 3 from the extracted directory.

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    python3 -B verify.py --s 2
    sha256sum -c SHA256SUMS

The optional argument reports the certified construction size from the norm blocks. The default replay explicitly generates and checks all the displayed finite witnesses.
