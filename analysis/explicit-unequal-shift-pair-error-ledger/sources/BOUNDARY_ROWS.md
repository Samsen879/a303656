# Exact canonical ties and A=1 charts in the mod-60 unequal-shift proof

The omitted boundary records have a direct canonical description. For an even shift gap \(h>0\), the only possible maximal ties are the zero-vector atom and an even-chart diagonal pair. The strict \(A=1\) records are even-chart axis pairs and odd-chart diagonal pairs. Positive divisor pairs enumerate all of these cases, with no sweep of the physical window or determinant pivots.

## Exact chart and endpoint conventions

For two ordered originally labeled shifts, let \(s<t\) be their numerical values and put \(h=t-s=2H>0\). In the canonical sum write \(u,v\) for the sorted nonnegative vectors of squared norms \(n-s,n-t\), respectively. Thus \(n\ge t\) and \(u\ne0\). Denote the sum and difference by \(S=u+v\), \(D=u-v\). The two coordinates of \(D\) have the same parity because the gap is even, and the corresponding coordinates of \(S\) have the same parities as \(D\). In the pinned determinant charts write the matrix as \(M=(a,b;c,d)\). The exact entries and determinant are
\[
\begin{array}{c|c|c}
 & (a,b,c,d) & \det M\\
\hline
 E &(D_1/2,D_2/2,-S_2/2,S_1/2)& h/4\\
 O &((D_1+D_2)/2,(D_1-D_2)/2,(S_2-S_1)/2,(S_1+S_2)/2)& h/2 .
\end{array}
\]
Chart \(E\) requires both differences even, so it is empty for \(h\equiv2\bmod4\). Chart \(O\) requires both odd. At fixed chart and shifts this is an injective description of the actual canonical vectors, by the inverse \((u,v)=((S+D)/2,(S-D)/2)\). No signed multiplicity is applied to their finite count. These are the charts in the bundled pair proof.

For either physical window, set
\[
 (L,U)=(0,\lfloor X\rfloor)\quad\text{or}\quad
             (\lfloor X\rfloor,\lfloor2X\rfloor),
 \qquad W=U-L .
\]
A record at \(n\) is included exactly when \(L<n\le U,\ n\equiv j\bmod m\), with \(j=8,m=60\) in the original class. The same convention with real endpoints applies to a reduced norm variable. In particular an atom at \(t\) enters at the right endpoint and is absent at the left one. Equal numerical shifts are outside the unequal-shift theorem. Distinct occurrences of a label with a repeated shift are retained when paired with a different shift. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

## Canonical classification of all global ties

Write \(u=(u_1,u_2),v=(v_1,v_2)\). In chart \(E\),
\[
 -c=(u_2+v_2)/2,\quad d=(u_1+v_1)/2,\quad
 |a|\le d\le-c,\quad |b|=|u_2-v_2|/2\le-c.
\]
The largest magnitude is \(-c>0\). Equality \(d=-c\) means that both vectors are diagonal, since \(u_2-u_1,v_2-v_1\ge0\). Equality \(|b|=-c\) means \(v_2=0\), since \(u_2>0\), and that means \(v=0\). A tie from \(|a|=-c\) already forces \(d=-c\). Therefore \(E\) has a maximal tie exactly when \(v=0\) or both vectors are diagonal.

In chart \(O\), put \(U_+=u_1+u_2,\ V_+=v_1+v_2\), and \(U_-=u_2-u_1,\ V_-=v_2-v_1\). Then
\[
 d=(U_++V_+)/2,\quad |a|=|U_+-V_+|/2,\quad
 c=(U_-+V_-)/2,\quad |b|=|V_--U_-|/2\le c.
\]
Here \(c<d\), because equality would require \(u_1=v_1=0\) and so an even first coordinate of \(D\). Also \(|a|=d\) precisely when \(v=0\), since \(u\ne0\). Thus the only global tie in \(O\) is the zero-vector atom.

Consequently the combined tie list, without any sector overcount, is the following.

- At \(n=t\), take every canonical representation of \(h\) for \(u\) and set \(v=0\). The coordinates of \(u\) have equal parity. Even coordinates give \(E\), odd ones \(O\). This includes opposite-corner zero products as well as nonzero signed products in the determinant matrix.
- For \(n>t\), let \(u=(x,x),v=(y,y)\) with \(x>y>0\) and \(x-y\) even. Solve \((x-y)(x+y)=H\) by a positive factor pair \(p<q\) of \(H\), both even. Then \(x=(q+p)/2,\ y=(q-p)/2\) and \(n=t+2y^2\). These are exactly the remaining \(E\) ties.

Each candidate is tested in the original interval and residue. The \(v=0\) branch is separate from the positive-\(y\) branch, which avoids duplicate diagonal atoms at \(n=t\). In particular there is no need to apply a divisor bound to a zero product.

## Classification of the exceptional A=1 chart

For a unique positive maximal pivot, write it \(a'=gA\), with \(g=\gcd(a',b')\) the positive gcd of its first row. Strict maximality gives \(|b'|<a'\), so \(A=1\) is equivalent to \(b'=0\). In chart \(E\), the unique maximal entry has to be \(c<0\). The pinned signed row rotation gives \((a',b',c',d')=(-c,-d,a,b)\). Hence \(A=1\) is equivalent to \(u_1=v_1=0\). In chart \(O\), the unique maximal entry has to be \(d>0\). The signed row and column rotation gives \((d,-c,-b,a)\), so \(A=1\) is equivalent to both vectors being diagonal. These rotations preserve determinant and the Frobenius norm.

This gives two new, disjoint rows of the boundary enumeration.

- In \(E\), use \(u=(0,x), v=(0,y)\) with \(x>y>0\) and even \(p=x-y,\ q=x+y\) satisfying \(pq=h\). The represented value is \(n=t+y^2\).
- In \(O\), use \(u=(x,x),v=(y,y)\) with \(x>y>0\) and odd \(p=x-y,\ q=x+y\) satisfying \(pq=H\). The represented value is \(n=t+2y^2\).

In both cases the positive \(y\) makes the relevant maximal entry unique. The parity condition implements the chart exactly. In normalized determinant coordinates the same description has \(b'=0,\ d'=J/a'\), so \(a'\mid J\), where \(J=\det M>0\). The divisor and norm descriptions agree, and no regular chart remains in this list.

## Explicit constants and a bounded enumeration

Let \(C(z)\) be the number of positive factor pairs \(p<q\) of \(z\). It is \(\lfloor\tau(z)/2\rfloor\), and \(C(z)\le\lfloor\sqrt z\rfloor\). The even diagonal ties and odd diagonal exceptions use disjoint parity subsets among the factor pairs of \(H\). The axis exceptions use factor pairs of \(h\). Therefore the total number \(B_{s,t}\) of omitted actual boundary records on a fixed cut satisfies
\[
 B_{s,t}
 \le \mathbf1_{\{L<t\le U,\ t\equiv j\ (m)\}}\,(1+\lfloor\sqrt H\rfloor)
      +C(H)+C(h)
 \ \le\ 1+3\sqrt h .
\]
The zero-atom bound follows by trying the smaller square root \(0\le u_1\le\lfloor\sqrt H\rfloor\) and testing whether \(h-u_1^2\) is an integer square. The factor-pair enumeration needs only the divisibility tests \(p\le\lfloor\sqrt H\rfloor\) and \(p\le\lfloor\sqrt h\rfloor\), and the zero-atom scan is skipped unless its endpoint and residue qualify. One pass through \(H\) handles both parity classes. The resulting work is at most \(1+2\lfloor\sqrt H\rfloor+\lfloor\sqrt h\rfloor\) candidate checks, with exact square roots and integer remainder tests. A preexisting factorization can give the same rows directly. These bounds are uniform in the cut, shift, and residue, without constants hidden in divisor estimates.

For an independent determinant description of the edge cases, after rotation a tied row or column with \(|b|=a\) or \(|c|=a\) forces \(a\mid J\), leaving one affine integer row. An opposite-corner tie requires \(d=a\) for \(J>0\); \(d=-a\) would give \(J=-a^2-bc\le0\). Then \(bc=a^2-J\) gives signed divisor rows for a nonzero product, or the two axis rows for zero product. The canonical classification above counts their admissible points without running the determinant-row sweep or multiplying by the number of rotations.

## The exact inherited norm reductions

For \(v_2(h)=1\) the original mod-\(60\) odd determinant chart is used directly. For \(v_2(h)\ge2\), let \(r=(j-t)\bmod4\). Denote by \(P_k\) the count in the mod-\(15\) class \(n\equiv j\bmod15\) with \(2^k\mid n-t\), for \(k=0,1,2\). In the pinned identity the original mod-\(60\) count is
\[
 P_2,\quad P_0-P_1,\quad P_1-P_2,\quad0
 \qquad\text{for }r=0,1,2,3,\ \text{respectively}.
\]
For odd residuals both norms must be \(1\bmod4\) when representable. The class identities follow by this fact and simple divisibility subtraction. Set \(n'=(n-t)/2^k\) in \(P_k\). The shifts become \(-h/2^k,0\), the cut becomes
\[
 (L-t)/2^k < n' \le (U-t)/2^k,
 \qquad n'\equiv (j-t)(2^k)^{-1}\pmod{15}.
\]
Both norms reduce bijectively by \(r(2u)=r(u)\), including the zero representation. If the reduced gap is odd, double the transformed norm arguments and both endpoints, and double the transformed residue mod \(15\). For the doubled even gap, any representation pair has both norms even, because an odd pair would have norms \(1\bmod4\) with difference \(2\bmod4\). Thus odd transformed integers add no records. These are exact steps on the subtracted cuts, including zero count below the upper shift.

Each resulting even gap is at most the original \(h\), since doubling can only occur for \(k\ge1\). There are at most two signed components. Apply the same exact boundary enumeration in each component with its own endpoints and residue. Its boundary categories may differ from those in the original chart because halving changes the coordinates. For the inherited estimates one charges the sum of their absolute omission bounds. In particular the actual omitted records, for every eligible \(h\), cost at most \(2+6\sqrt h\) per original pair. The one-component bound or the exact finite counts can also be used.

With the frozen signed score and ordered label tags \(x,y\), the cost of any omitted pair count enters with \(|S_{xy}|/(WN^2)\), \(N=\#\{(c,d):3^c+5^d\le U\}\). Both \(W\) and \(N\) remain the original ones through the transformations. For example the actual-record boundary contribution alone is at most \(\max|S_{xy}|\,(2+6\sqrt U)/W\) after summing the original unequal pairs, since \(h\le U\) and there are at most \(N^2\) ordered pairs.

## Exceptional arithmetic main-weight bookkeeping

The previous totient pricing removes the arithmetic \(A=1\) cell explicitly. Its aggregate magnitude can be checked separately. At \(A=1\), \(\varphi(q)=1,D=1,E=15\), so in a fixed sector each mod-\(15\) reduced class contributes rectangle density \(g\gamma/225\). There are at most \(225\) such classes with \(A_0=1\), because \(B,c\) may be prescribed and \(d\) is forced by the determinant. In the refined odd chart \(A\equiv1\bmod4\) leaves at most four prescribed mod-\(4\) classes, from the two even choices of each of \(B,c\) and the forced \(d\). The pinned mod-\(4\) density factor \(1/4\) pays for these four choices exactly. The total exceptional arithmetic density in a sector is therefore at most \(g\gamma\). The area is at most \(4\), so across the at most eight sectors and \(g\mid J,g\le T\) its magnitude is bounded by
\[
 32\gamma\sum_{\substack{g\mid J\\g\le T}}g
 \le 32T\tau(J),
\]
where \(T\) bounds the pivot within that chart. This prices the optional separate main-weight term. If the deletion was already included in the totient error, it is charged once. The actual exceptional count is the previous native divisor-row count.

## Native controls

The offline verifier independently enumerates the canonical pairs in small physical windows, reconstructs their unrotated charts and checks actual maximum ties and strict \(A=1\) pivots. It compares the resulting set with the direct row list. It also verifies the inherited signed components against the exact full correlation before checking their individual omission caps.

Native class-\(8\bmod60\) controls include the following.

| Shifts | Represented integer | Boundary |
|---|---:|---|
| \(4,8\) | \(8\) | \(E\) zero-vector tie |
| \(6,8\) | \(8\) | \(O\) zero-vector tie with opposite signed product zero |
| \(6,128\) | \(128\) | \(O\) opposite tie with product \(-25\) |
| \(6,86\) | \(248\) | \(E\) two nonzero diagonals, tied |
| \(4,32\) | \(68\) | \(E\) two nonzero axes, strict \(A=1\) |
| \(6,128\) | \(1928\) | \(O\) two nonzero diagonals, strict \(A=1\) |

For each control with displayed integer \(n\), \(X=n+3/4\) includes it in the initial upper endpoint and excludes it at the dyadic lower endpoint. The choice \(X=n/2+1/4\) includes it at the dyadic upper endpoint as well. The widths remain \(n,n+1,n/2\), respectively. Pairing the two separate labels of \(28\) with the label of \(128\) gives four labeled boundary atoms at \(128\), since the two canonical norms of \(100\) each occur for both labels.

This prices the omitted ties, the actual strict \(A=1\) records, and their arithmetic main-weight bookkeeping. The rectangle, geometric and totient estimates stay frozen. The bundle leaves the combined all-stage pair constant and finite onset for a separate audit.

## Offline replay

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
