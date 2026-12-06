# Phase-sensitive trace pruning on the even 709 cofinal slice

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t,\ n_j=70u_j^2+4\).
Put \(\lambda=4+\sqrt{15}\), \(\beta=(-6+\sqrt{-13})/7\).
Then \(R_6(j)=n_j-6=12+7(Y+Y^{-1})\) at
\(Y=\lambda^{2j+1}\), so the shift-6 roots are
\(Y=\beta,\beta^{-1}\). Use good inert primes
\(p\equiv3\bmod4\) away from \(2,3,5,7,11,13\).
At a root the signs \((15/p)\), \((-13/p)\)
must agree, by Frobenius and distinctness of the roots.
Write their common value \(\epsilon\).
Both units then lie in the cyclic split or norm-one
torus of order \(N=p-\epsilon\).

## 1. The literal forced index and the two marked orders

Work on actual full matrix returns with
\[
 2\cdot3\cdot47\cdot89\cdot709\mid k,\qquad
 9\nmid k,\quad11\nmid k,\quad53\nmid k .
\]
Here \(k=\operatorname{ord}_M(T)\).
The unchanged shift-2 and shift-10 menus force
\[
   j\equiv56\bmod106,\qquad j\equiv21\bmod297,
   \qquad\text{equivalently }j\equiv20514\bmod31482.
\]
In detail, 89 blocks 179, and \(2\mid k\) excludes
the reflected 211 phase 49. The shift-10 options
107 and 283 are blocked by 3 and 47, respectively,
and the reflected 1187 phase is excluded by 3.
These two surviving locks can be held modulo the
witness prime squares by \(j=0\bmod211,1187\).
In particular
\[
 v_3(j)=1,\qquad j=-1\bmod11,\qquad j=3\bmod53.
\]

At a putative shift-6 root choose the sign of
\(\beta\) to agree with \(Y\). Set
\(\eta=\beta/\lambda\), \(\eta'=\beta^{-1}/\lambda\),
\(h=\operatorname{ord}(\lambda^2)\),
\(m=\operatorname{ord}(\eta)\) and
\(m'=\operatorname{ord}(\eta')\) in the residue torus.
Then \(\eta=\lambda^{2j},\ \eta'=\lambda^{-2(j+1)}\).
The cofinal finite-menu reduction of the predecessor
applies on this even slice: any finite repair of the
entire slice must contain a compatible actual mark
with \(m=3^A11^B53^C>1\).
Indeed one can pay all clocks outside these three
primes for a proposed finite list, by adjoining their
maximum powers to \(k\). The resulting even order
is realized by \(M=y_{k/2}\) with
\(\lambda^d=x_d+y_d\sqrt{15}\).
For \(d\ge2\) this modulus has full order \(2d\):
the norm identity gives that return, proper smaller
orders would be \(\le d\), strict monotonicity of
\(y_d\) rules out those below \(d\), and
\(3y_d<x_d-1<4y_d\) rules out \(d\).
At a paid clock the selected residue order has zero
exponent. The order 1 cannot occur at a good inert
shift-6 root since \(R_6(0)=68\).

For a compatible mark its exact primary relations are
\[
\begin{array}{c|c|c}
 \ell&v_\ell(h)&v_\ell(m')\\ \hline
 3&A+1\ (A>0),\ \text{at most }1\ (A=0)&v_3(h)\\
 11&B&\le\max(B-1,0)\\
 53&C&C .
\end{array}
\]
These follow from \(m=h/\gcd(h,j)\) and
\(m'=h/\gcd(h,j+1)\). In particular neither 11 nor
53 can be included as a paid cofactor of \(h/m\)
while the old phases are fixed.

## 2. Infinite no-reuse rule for the raw trace

Define
\[
 C_d=7^d(\lambda^d+\lambda^{-d}-\beta^d-\beta^{-d})
     =(7\lambda)^d(\eta^d-1)(\eta'^d-1).
\]
It is a nonzero integer by the two trace recurrences
with roots \(7\lambda,7\lambda^{-1}\) and \(7\beta,
7\beta^{-1}\), product 49 and traces 56 and \(-12\).
Neither ratio can be a root of unity because then
\(\beta\) and its inverse would be integral units,
contradicting their nonintegral rational trace.
At a compatible good prime, exactly
\[
             p\mid C_d\quad\Longleftrightarrow\quad
                     m\mid d\ \text{or}\ m'\mid d.
\]

Consequently a candidate of label \(3^A11^B53^C\)
cannot be obtained from any \(C_d\) with
\(v_3(d)<A\) or \(v_{53}(d)<C\), even if the search
allows the opposite marked branch. When \(A>0\),
for *every* \(d\) with \(v_3(d)=A\) the raw trace
has the exact rule \(p\mid C_d\iff m\mid d\).
In particular no prime supporting such a compatible
label can appear in a raw trace at a proper divisor
of \(m\). The 11-clock differs: when \(B>0\)
a trace hit with \(v_{11}(d)<B\) must use the
opposite branch and therefore needs
\(v_3(d)\ge v_3(h)\), \(v_{53}(d)\ge C\).
This excludes infinite families of candidate
transfers independently of trace factorization.

An equivalent practical phase filter avoids full
discrete logs. Once the actual target is in the
scalar orbit (equivalently \(m\mid h\), since the
ambient torus is cyclic), put \(F=31482\),
\(g=\gcd(h,F)\), \(J=20514\). Then it hits the
old phases if and only if
\[
              \eta^{h/g}=(\lambda^2)^{Jh/g}.
\]
Indeed both ratios are in the order-\(h\) group,
and this tests equality of the exponents modulo
\(g\). One can combine the actual return congruence
with \(J\bmod F\) before applying the same rule.
This is a test modulo \(p\); it has no lifting
implication on its own.

## 3. A sparsity bound for all surviving smooth labels

Let \(P(X)\) count eligible rational primes \(p\le X\)
admitting such a compatible scalar mark with any
\(m=3^A11^B53^C>1\). The following bound includes
all of them, and does not assume a finite candidate
list:
\[
                   P(X)=O\bigl(\sqrt X(1+\log X)^{3/2}\bigr).
\]
To prove it, \(m\mid N=p-\epsilon\), and the 3-depth
rule even gives \(D\mid N\) for
\(D=m\,3^{\mathbf 1_{A>0}}\). Since \(p=3\bmod4\)
and \(D\) is odd, the two possible prime
progressions are
\[
 p\equiv 1+2D\bmod4D\quad(\epsilon=+1),
 \qquad p\equiv-1\bmod4D\quad(\epsilon=-1).
\]
This bounds the count for each \(m\) by
\(2(1+X/(4D))\). Independently each prime of that
label divides \(C_m\) and is at least \(m-1\).
The elementary archimedean bound
\(|C_m|\le4\cdot56^m\) follows from \(\lambda<8\)
and \(|\beta|=1\). Thus its count is at most
\((\log4+m\log56)/\log(m-1)\).

In a dyadic interval \(2^j\le m<2^{j+1}\) there are
at most
\[
 D_j=(1+\lfloor (j+1)\log2/\log3\rfloor)
     (1+\lfloor (j+1)\log2/\log11\rfloor)
\]
smooth labels: after fixing the 3- and 11-exponents
there is at most one 53-exponent in that ratio-2
interval. A finite upper bound for \(X\ge2\) is
therefore the sum, over \(1\le j\le\lfloor\log_2(X+1)\rfloor\),
of
\[
 D_j\min\left\{
 \frac{\log4+2^{j+1}\log56}{\log(\max(2,2^j-1))},
 \ 2\left(1+\frac{X}{4\cdot2^j}\right)\right\}.
\]
For intervals up to a boundary \(Y\), the first
term sums to \(O(Y(1+\log Y))\).
The second above \(Y\) sums to
\(O(X(1+\log Y)^2/Y+(1+\log X)^3)\).
Take \(Y\) of order \(\sqrt{X(1+\log X)}\).
In particular the surviving prime family has relative
density zero among the rational primes. The elementary
lower bound \(\pi(X)\gg X/\log X\) suffices: take
the central binomial coefficient at \(2n\le X\),
bounded below by \(4^n/(2n+1)\), whose valuation
at each prime is at most \(\lfloor\log_p(2n)\rfloor\)
by the factorial formula. This prime-count estimate
does not decide existence or density on the original
sequence or on full return orders.

## 4. Complete mixed-label 33 exclusion and native controls

The \(A=B=1,C=0\) phase condition requires \(9\mid h\)
and \(11\mid h\). To isolate only primitive label 33,
use
\[
 P_{33}=\frac{C_{33}C_1}{C_3C_{11}}
       =82434799802637225263484460938465121
       =67\cdot24368996952367\cdot50489158364333516389 .
\]
Indeed the expression equals
\((7\lambda)^{20}\Phi_{33}(\eta)\Phi_{33}(\eta')\)
by the cyclotomic identity. It is integral and
captures any exact mark of order 33 at a good prime.
The replay gives complete Lucas primality
certificates for the two large factors. The last is
\(1\bmod4\). At each remaining factor the torus is
split and \(v_3(p-1)=1\), so neither can have the
required \(9\)-clock. This exhausts label 33,
including any unfixed 2-part or external cofactor.

Both inert factors really do have primitive order-33
shift-6 marks. Their exact scalar orders, phases,
and original depth-one controls are:

| Prime \(p\) | \(h\) | Phase of order 33 | Even index of depth one | Unit mod \(p\) |
|---:|---:|---:|---:|---:|
| 67 | 33 | 29 | 2240 | 58 |
| 24368996952367 | 12184498476183 | 1846136132755 | 296924006232225728671107916 | 20140764505422 |

The even indices are literal full returns modulo 2.
The phase sets modulo the shared 33-clock are
\(\{3,29\}\) and \(\{13,19\}\); neither contains 21.
This directly checks the original lock failure
rather than inferring it from raw trace support.
The new complete mixed-label test was selected by
the exact \(9\)-clock requirement, with no broad
prime scan. No compatible witness on the requested
slice has been established. Other smooth labels
and the original unrestricted conjecture remain open.

## Replay and source

Run python3 -I -B -O replay.py. It verifies the
mixed-label factorization and flags the precise
native obstruction. It checks both exact odd-depth
controls and the trace mask on the two marked branches.
Predecessor JR3_709_cylinder_uniform_repairs.zip,
SHA-256 a303c8b12bf03d0b788f59e066c49c316e012b3bfcdb66ed94e13ce3a4720d77.
For standard finite-field facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Public immutable predecessor: [#3665 repaired finite panel and even cofinal slice](https://github.com/Samsen879/a303656/blob/9cf60a051188e4f2abd9511df1a614888743fa93/analysis/jr3-isolated-11891-and-709-cylinder-repairs/PROOF.md).
