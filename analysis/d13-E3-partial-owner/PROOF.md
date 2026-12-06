# The E3 partial-owner gate on the two D13 branches

We use the complete receiver \(U\) of tag 1694572635, frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d\), and the pinned source
receipt at [#3570](https://github.com/Samsen879/a303656/tree/10735c66c4be74b6ab104a4b3ae01f8bc9554864).
The five exact input blobs and byte hashes are in `sources.json`.

## Whole domain and actual proper factors

Put \(j=3^{22609}\), \(g=3j\), \(B=3^{92378}\), \(A=(B-g)/2\),
\(S=(B+g)/2\), \(A_0=A/g\), \(F=f_{34}\), \(G=f_{36}\), and
\(N=S/(gFG)\). Preserve ordinary positive integer axes and stocks,
literal \(ab=A,\ dt=S,\ ek=N\), the original signed roots
\(L=b-13a,\ M=b+13a,\ T=t-13d,\ V=t+13d\), both directed cuts,
and the original Gaussian inverse. The fixed complete \(U\) retains
ordinary height, both heads, 49 exact valuations, and 42 inert checks.

As in the inverse quotient, \(r=q/(2F)\mid A_0N\). Write
\(\alpha=\gcd(A_0,r),\,z=\gcd(N,r),\,\beta=A_0/\alpha,\,K=N/z\).
The factor \(K\) always attaches to \(G\).

| Slot | Literal axes \((a,b,d,t)\) | Literal stocks \((e,k)\) |
|---|---|---|
| \(F,\tau=0\) | \((j\alpha,3\beta,gFz,GK)\) | \((z,K)\) |
| \(G,\tau=22610\) | \((3\beta,j\alpha,GK,gFz)\) | \((K,z)\) |

For \(F\) also retain \(K\equiv1\bmod96\). The known necessary
\(K\bmod27\) classes are 16 for \(F\) with its head,
and 5 or 22 for \(G\).

Choose the real shallow owner
\[
 E_3=\Phi_{48}(3)=43{,}040{,}161=97\cdot577\cdot769.
\]
The replay checks primality, exact once-only occurrence of each prime
in \(N\), and coprimality with \(26AgFG\). Thus \(p\Vert S\) and \(p\nmid A\)
for every \(p\mid E_3\). A proper partial owner means
\(1<\gcd(K,E_3)<E_3\), with no restriction on the allocation of
the other true stocks.

## Exact two-square condition on an owner address

Fix one actual \(p\mid E_3\), and consider the unit plus coordinate
before reflection from \(F\) to \(G\).

- If \(p\mid K\), the unit coordinate before reflection is
  \(d_F=gFz\). Its residue is
  \(y=gF(N/p)(K/p)^{-1}\bmod p\).
  The owner address reads \(K/p\bmod p\) after the exact division,
  equivalently it reads \(K\bmod p^2\).
- If \(p\nmid K\), the unit coordinate before reflection is
  \(t_F=GK\). Its residue is \(y=GK\bmod p\).

If \(p\mid K\), the active signal \(x\) in the plus energy is \(13y\)
on \(F\) and \(y\) on \(G\). If \(p\nmid K\), it is \(y\) on \(F\)
and \(13y\) on \(G\). This is the original \(169d^2+t^2\) term
modulo \(p\), with the other coordinate vanishing.

For the fixed receiver, both literal roots require
\[
 L^2\equiv 26(U-A)-x^2,\qquad
 M^2\equiv 26(U+A)-x^2\pmod p .
\]
These tests are exact for a free local minus pair modulo \(p\).
For the reverse, choose roots \(L,M\), and set
\(a=(M-L)/26,\ b=(M+L)/2\) in the field. The difference of the
two squares gives \(ab=A\), so both reconstructed axes are units.
Expansion gives the original energy with the actual active plus
signal. The replay also compares this table against all independent
minus energies \(169a^2+(A/a)^2\bmod p\).

The corresponding requirement on the **actual fixed quotient owner**
\(\beta=A_0/\alpha\) is
\[
 \beta\equiv (M+L)/6\bmod p\quad(F),\qquad
 \beta\equiv (M-L)/78\bmod p\quad(G).
\]
Each passing signal below has four distinct possible beta addresses,
by the four root sign pairs. For a fixed \(K\) there are at most 64
beta classes across the three primes in either slot. An ordinary
beta from the inverse quotient must pass this additional address test.

The original second norm also distinguishes the owner sign.
Let \(H_\pm=at\pm bd\), and let \(\sigma=1\) on \(F\) and \(-1\) on \(G\).
For \(p\mid K\) the required sign is \(-\sigma\), and for \(p\nmid K\)
it is \(\sigma\). Calling that sign \(\epsilon\), one has
\[
 v_p(H_--\epsilon H_+)=1,\qquad
 v_p(H_-+\epsilon H_+)=0.
\]
Indeed the first difference is twice the product involving the
vanishing plus coordinate, and that coordinate has exact depth one.
This agrees with \(H_+^2-H_-^2=4AS\). The replay checks both valuations
with the actual directed controls.

## Uniform proper-owner CRT sieve

The exact signal table gives the following counts.

| \(p\) | Unit signals allowed | Unit \(y\) allowed for both \(y\) and \(13y\) | Singular allowed |
|---:|---:|---:|---:|
| 97 | 20 | 6 | 0 |
| 577 | 144 | 42 | 0 |
| 769 | 202 | 58 | 0 |

For any given proper nontrivial part \(m=\gcd(K,E_3)\), set \(K=mn\)
with \(\gcd(n,E_3)=1\). At each prime of \(E_3\), the map from
\(n\bmod p\) to \(y\bmod p\) is a bijection. It is multiplication
by a unit for a prime outside \(m\), and inversion followed by
multiplication by a unit for a prime in \(m\). Thus the sieve applies
uniformly to all six proper partial allocations, including arbitrary
unknown factor splits outside \(E_3\). The two phase classes, the
\(F\) head, and the real endpoints remain separate checks.

For a fixed \(m\), of the 42,467,328 unit CRT addresses for \(n\),
581,760 survive a specified label, 14,616 survive both tests, and
1,148,904 survive at least one test. These are residue counts.
The physical \(K\) boxes for the two labels are disjoint, and the
calculation does not assume that true divisors are uniformly distributed.

There are two explicit nonempty proper-owner exclusions.

- If \(m=769\) and \(K/769\equiv322\bmod769\), the two branch
  signals at 769 are 114 and 482. The required upper square is
  a nonsquare in each branch.
- If \(m=97\) and \(K/97\equiv56\bmod97\), the two signals at
  97 are 18 and 76. Neither branch has the required pair of squares.

The replay reconstructs a true \(F\) paired stock in the first
family and a true \(G\) paired stock in the second. Each has the
literal quotient owners, exact \(ek=N\), both original outer cuts,
Gaussian integrality, and the required \(K\bmod27\) address.
Their other receivers have 64-heads 11 and 17, respectively.
The failures above use the fixed receiver \(U\), and they hold
for every minus allocation at those same plus-owner addresses.

## Full local lifts and limits

All allowed signals have both squares nonzero modulo their prime.
For fixed literal plus stocks, the two integer radicands lift
independently by the simple-root form of Hensel's lemma.
From the lifted \(L,M\), the same formulas recover a pair
in \(\mathbf Z_p\) with \(ab=A\), the lower circle, and the
two square differences. Thus lifting at these same three primes
cannot shrink the passing **plus-only** classes with free local
minus axes. The actual ordinary inverse-owner address and the
real endpoints are additional gates.

The replay includes one literal paired control per label whose plus
stock passes all three local tests. It checks one lift to \(p^2\) at
each prime with the actual fixed plus axes. In each such control,
the selected ordinary beta misses the allowed beta addresses at
all three primes. The original zero-phase slots remain open.

## Offline replay

Use the five byte-pinned inputs in `sources.json`.

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt | cmp - receipt.json

Only Python's standard library is required. It enumerates the three
small finite fields for the sieve and checks four exact stock controls.
The proof and replay do not factor unknown stocks or enumerate
ordinary candidate divisors.
