# Shift 2 in the first open band of the native LCM tower

Use the actual modulus \(M_B\) of
[#3569, pinned draft head d60451eee997c05a936afb636c46af5f9a0eefb5](https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md).
For even \(B\ge10\), its full matrix order is
\(k=2\operatorname{lcm}(1,\ldots,B)\). The index condition below is
always \(j\in k\mathbb Z_{\ge0}\), so \(T^j=I\bmod M_B\).

## Exact criterion

Let \(q\) and \(p\) be odd primes, \(p=2q^a+1\), \(a\ge1\),
\(B<h=q^a<2B\), \((15/p)=1\), and
\(\operatorname{ord}(\lambda^2\bmod p)=h\), where
\(\lambda=4+\sqrt{15}\). These are the first-band candidates for
\(2B-1<p<4B-1\) in #3569.
Write \(\lambda^h=x_h+y_h\sqrt{15}\) and \(w=v_p(y_h)\).
Define integer sequences
\[
 c_0=2,\quad c_1=-16,\quad c_{m+2}=-16c_{m+1}-49c_m,\qquad
 t_m=\lambda^m+\lambda^{-m},\quad K_m=c_m-7^m t_m.
\]
Put \(b=v_p(K_q)\), which is finite since \(c_q<0<t_q\) for odd \(q\).

**Residue gate.** A return with \(p\mid n_j-2\) exists exactly when
\(b>0\). There is one accessible phase if \(a\ge2\) and two if \(a=1\).
With \(b>0\), the set of finite valuations on each accessible phase is

| Exponent | Condition | All attainable depths |
|---|---|---|
| \(a\ge2\) | \(b<w\) | only \(b\) |
| \(a\ge2\) | \(b\ge w\) | every integer \(\ge w\) |
| \(a=1\) | \(b<2w\) | only \(b/2\), with \(b\) necessarily even |
| \(a=1\) | \(b\ge2w\) | every integer \(\ge w\) |

Thus an odd attainable valuation is decided even when \(w>1\).
Every such valuation can be locked on an infinite progression of full
native returns. The original residual \(n_j-2=70u_j^2+2\) is strictly
positive there.

### Proof of the residue gate

From the original matrix,
\(5u_j+\sqrt{15}v_j=(5+\sqrt{15})\lambda^j\).
Squaring this identity and its conjugate gives
\(n_j-2=16+7(Y_j+Y_j^{-1})\) for \(Y_j=\lambda^{2j+1}\).
The two trace roots are
\(\beta=(-8+\sqrt{15})/7\) and \(\beta^{-1}\).
Use either split coordinate mod \(p\), choosing that square root
of 15. The norm-one coordinates are inverses, so there is no lost
independent sign or extra root. The two roots are distinct
because \(p\nmid 210\).

The inequalities for \(h\) give \(v_q(k)=a-1\):
\(q^{a-1}<B\) and \(q^a>B\). Therefore \(Y_j\) runs over exactly
\(\lambda\mu_q\) on the full returns, where \(\mu_q\) is the subgroup
of \(q\)-th roots of unity in the split coordinate. In particular
the accessible group has size \(q\), even when \(h=q^a\) is much larger.
Put \(\eta_\pm=\beta^{\pm1}/\lambda\). Direct multiplication gives
\[
 K_q=-7^q\lambda^q(\eta_+^q-1)(\eta_-^q-1).
\]
Since \(p\nmid7\), this proves the residue gate.
If both roots hit, \(\eta_+\eta_-=\lambda^{-2}\in\mu_q\), which
forces \(h\mid q\); thus this is impossible for \(a\ge2\).
For \(a=1\), \(\lambda\mu_q\) is inversion-stable, so one accessible
root forces the other. Each root corresponds to a single residue
of \(j\) mod \(h\), hence a single phase on the native progression.

### Proof of the depth test

Lift the chosen square root of 15 to the \(p\)-adic integers, which
is possible uniquely along the chosen residue since the derivative
\(2\sqrt{15}\) is a unit. In this coordinate
\(\lambda^{2h}-1=2\lambda^h\sqrt{15}\,y_h\), so \(w\) is its exact
valuation. It is also the entry depth of \(T^{2h}-I\).
Since \(h\mid jq\) for every return, \(Y_j^q\equiv\lambda^q\bmod p^w\).
On a branch for \(\beta^{\pm1}\), factor the original residual as
\(7(Y_j-\beta)(Y_j-\beta^{-1})/Y_j\). The other root is a unit
distance away. Raising to power \(q\) does not change the valuation
of the root difference, since \(q\) is a unit and the two inputs
agree mod \(p\). Hence the branch depth, truncated at \(w\), equals
\[
 \min\{w,v_p(\eta_\pm^q-1)\}.
\]
For \(a\ge2\) the other factor in the product for \(K_q\) is a unit.
For \(a=1\), \(\lambda^q\equiv\epsilon\bmod p^w\)
with \(\epsilon=\pm1\). The truncated valuations of
\(\beta^q-\epsilon\) and \(\beta^{-q}-\epsilon\) agree by inversion.
Therefore either both depths reach \(w\), or they are equal below
\(w\) and sum to \(b\). Reading \(v_p(K_q)\) directly as a residual
depth for \(a=1\) would lose the parity information.

At and above \(w\), take \(L=\operatorname{lcm}(k,h)=qk\) and write
the branch as \(j=j_0+Lz\) with \(z\ge0\).
Since \(p>B\), \(L/h\) is prime to \(p\). Binomial lifting gives
\(v_p(\lambda^{2L(z-z')}-1)=w+v_p(z-z')\) for \(z\ne z'\).
The identity
\[
 R_j-R_{j'}=7(Y_j-Y_{j'})(1-(Y_jY_{j'})^{-1}),\qquad R_j=n_j-2,
\]
has second factor a unit on a branch since \(\beta^2\ne1\bmod p\).
Thus \(R_j/p^w\) from the \(p^m\) choices \(z\bmod p^m\)
runs bijectively over all residues mod \(p^m\). This proves
attainability of every depth at least \(w\).
To lock a chosen exact depth \(d\ge w\), increase the branch step
to \(Lp^{d-w+1}\); below \(w\) it already stays fixed.
Every step is a multiple of the full native return order \(k\).

## Structural exclusions and a conditional fresh class

- **All \(q=3\) candidates are excluded.** The recurrence gives
  \(K_3=-2^3\,3^6\,29\). No candidate prime \(p=2\cdot3^a+1\)
  divides it. In addition, for any fixed \(q\) there are only finitely
  many possible witness primes, since they must divide this fixed
  nonzero integer \(K_q\).
- **For \(q\ne3\), \(p\bmod7\in\{1,2,4\}\) is necessary.**
  Since \(p\) is prime and \(q\ne3\), \(q^a\equiv2\bmod3\).
  Thus \(p\equiv11\bmod12\) and \((3/p)=1\).
  In the split coordinate
  \(\lambda=(3+\sqrt{15})^2/6\) and
  \(\beta=(1-\sqrt{15})^2/(-14)\).
  The ratio \(\beta/\lambda\) has quadratic character
  \((-21/p)=(-7/p)=(p/7)\). All elements of \(\mu_q\) are
  squares. This also excludes all \(q\equiv1\bmod7\), for
  which \(p\equiv3\bmod7\). The same character holds for the
  reciprocal branch.
- **For \(a=1\) that quadratic gate is sufficient for membership.**
  Here \(\mu_q\) is the entire group of squares in \(\mathbb F_p^*\).
  Moreover if \(p=2q+1\) is split in \(\mathbb Q(\sqrt{15})\),
  its scalar order is automatically \(q\), since \(q\) is prime
  and \(T\bmod p\) is not scalar.
  Thus for a prime pair \(p=2q+1\), with \((15/p)=1\),
  \(p\bmod7\in\{1,2,4\}\), and \(T^{2q}\ne I\bmod p^2\),
  each even \(B\) with \(B<q<2B\) has a genuine exact-depth-one
  shift-2 witness at this \(p\). This is conditional on the stated
  arithmetic hypotheses. Since \(p>B\), it avoids any prescribed
  forbidden support contained in the primes at most \(B\).
  No infinitude or existence in every band is implied.

## Controls and scope

Run `python3 -I -O -B replay.py | cmp - REPLAY.txt`.
For \(B=60,p=179,q=89\), the script reconstructs the actual \(M_B\)
from the pinned tower formula, verifies the complete matrix returns,
and obtains exact depths 1 and 3 on the same residue phase.
Here \(K_{89}\) has depth 2.
For \(B=10000,p=39367,q=3,a=9\), it checks the first-band shape
and exact scalar order. The quadratic gate passes and the two
unrestricted original roots at indices 3056 and 16626 both have
exact depth 1. Neither is reachable at a full native return.
The all-\(a\) exclusion follows from \(K_3\), not a finite search.

This covers shift 2 alone in the first band. It does not assert
that the other hard shifts synchronize, that the whole band always
contains an eligible prime, or that the original menu fails.
