# Common-base projection in the large-pivot ordinary triple sector

Let \(r(k)\) count canonical pairs \(0\le x\le y\) with squared norm \(k\), including \(r(0)=1\), and let \(r(k)=0\) for \(k<0\). The original labels \((c,d)\) have shifts \(3^c+5^d\). Fix a triple whose numerical shifts, in increasing order, are \(s<u<t\). The witness map restores the input order, and either original label of a numerical shift gives its own labelled input. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

For an exact real cut \((L,U]\), put \(T^2=\lfloor U\rfloor-s\) when \(\lfloor U\rfloor\ge t\); otherwise the count is empty. Fix positive constants defining a large-pivot sector \(\|w\|\asymp T,\ |b|\asymp T^2\), where \(w\) is the signed primitive first difference and \(b\) the primitive determinant from the previous chart. The new chart enumerates this sector in \(O_\epsilon(T^{2+\epsilon})\) deterministic work, with \(O(T^2)\) representation-table space, by projecting the common base first. With the table already built each eligible pivot requires \(O_\epsilon(T^\epsilon)\) work. A single pivot can also be queried on demand in \(O_\epsilon(T^{1+\epsilon})\) work with constant auxiliary space beyond the output. These are exact enumeration bounds. A bulk main term or short-interval discrepancy estimate remains a separate question.

## From the translated quadratic band to a lattice circle

Write \(h_1=t-u,\ h_2=t-s\). Let the canonical base vector be \(V\), with \(U_1=V+g w\) and \(U_2=V+D_2\). If \(g\mid h_1\) and
\[
 u_0=(h_1/g-gA)/2\in\mathbb Z,\qquad A=\|w\|^2,
\]
the first norm equation is \(w\cdot V=u_0\). Otherwise this pivot is empty. Choose \(q\in\mathbb Z^2\) with \(\det(w,q)=1\). Set \(C=w\cdot q,\ D=\|q\|^2\), so that \(AD-C^2=1\). In particular \(C^{-1}\equiv-C\bmod A\) when \(A>1\).

For any vector \(Z\), consider its coordinates \((X,Y)=(w\cdot Z,\det(w,Z))\). The exact integrality class and inverse are
\[
 X\equiv CY\pmod A,\qquad Z=\frac{X-CY}{A}w+Yq.
\]
Indeed the coefficient of \(q\) in the unimodular basis \((w,q)\) is \(Y\), and the other coefficient is forced by \(w\cdot Z\). Also \(X^2+Y^2=A\|Z\|^2\). In Gaussian notation this is multiplication by \(\overline w=w_x-iw_y\); the image lattice is \(\overline w\,\mathbb Z[i]\), of index \(A\).

For the base set \(\rho=\det(w,V)\). The first equation and the inverse give the single class
\[
 \rho\equiv-Cu_0\bmod A,\qquad
 k=\|V\|^2=(u_0^2+\rho^2)/A.
\]
The inverse works also at \(A=1\) with a trivial congruence. Now write \(D_2=a w+b q\), \(\eta=Aa+bC=w\cdot D_2\). The exact band identity in the quadratic chart was
\[
 2b\rho=Ah_2+u_0^2-b^2-(\eta+u_0)^2.
\]
Set \((X,Y)=(\eta+u_0,b+\rho)\), the two projected coordinates of \(U_2\). Moving the cross term to the right-hand norm gives the joint circle and lattice condition
\[
 X^2+Y^2=A(k+h_2),\qquad X\equiv CY\bmod A .
\]
In particular the earlier band center in \(a\) is still \(-(bC+u_0)/A\), since \(X=Aa+bC+u_0\). The change of variables evaluates the circle at each actual \(\rho\) in the required congruence class.

Conversely, given the base and one point on that lattice circle, reconstruct
\[
 b=Y-\rho,\qquad a=(X-u_0-Cb)/A,\qquad U_2=(X-CY)w/A+Yq .
\]
The two lattice congruences imply \(a\in\mathbb Z\). Keep \(b\ne0\) and the requested determinant sector, and impose the three canonical wedges on \(V,V+gw,U_2\). The full old parity identity follows exactly:
\[
 h_2-\|D_2\|^2-2a u_0=2b(V\cdot q).
\]
It is therefore divisible by \(2b\) in both signs. Changing \(q\) to \(q+\ell w\) adds \(\ell A\) to \(C\), preserving the two lattice classes and shifting \(a\) by \(-\ell b\). These identities prove the equivalence with the old rank-two chart and preserve its exact parity.

## Exact projection cut and complexity

The base cut for \(k\) is the integer interval
\[
 K_-\le k\le K_+,\qquad
 K_-=\max(0,\lfloor L\rfloor-t+1),\quad K_+=\lfloor U\rfloor-t .
\]
Thus \(\rho\) lies between the exact integer square-root endpoints set by
\[
 A K_--u_0^2\le \rho^2\le A K_+-u_0^2 .
\]
After splitting signs, intersect these at most two intervals with the progression of stride \(A\). The zero atom is one point when present. For instance a cut ending at \(n=t\) allows \(k=0\), while making \(t\) the lower open endpoint removes it.

There are \(O(1+T/\|w\|)\) base ordinates, since the allowed \(\rho\) lie in \([-\sqrt A\,T,\sqrt A\,T]\). This is \(O(1)\) for every large primitive pivot. For each recovered canonical base and its canonical \(U_1\), the lattice circle can be enumerated by dividing by \(\overline w\) before searching. Each point then corresponds to an ordinary integral pair of squared norm \(k+h_2\le T^2\). Enumerating just the canonical pairs of this norm immediately applies the third wedge. Project each back to obtain its \(b\) and test the determinant range. This avoids evaluating the quadratic root problem separately at every \(|b|\le 2T\|w\|\).

Here are the deterministic work bounds, with polynomial factors in \(\log T\) absorbed by \(\epsilon\).

- A direct-address table contains each canonical representation at a norm at most \(T^2\). It can be built in \(O(T^2)\) loop iterations and stored in \(O(T^2)\) space. The code builds only the third-norm interval \([K_-+h_2,K_++h_2]\).
- For a narrower interval containing \(M=K_+-K_-+1\) norms, scan the second coordinate \(y\) up to \(T\). For a given \(y\), integer square roots give the first-coordinate interval with \(0\le x\le y\), so the build costs \(O_\epsilon(T+M T^\epsilon)\). This is a count of the actual interval representations, since each norm \(m>0\) has at most \(4\tau(m)\) signed representations, by Gaussian factorization. The origin contributes one representation.
- For a query without the table, scan \(0\le x\le\sqrt{(k+h_2)/2}\) and use one integer square root to test the corresponding \(y\). This costs \(O_\epsilon(T^{1+\epsilon})\) for the bounded number of base ordinates.
- For the complete large-pivot scan there are \(O(T^2)\) possible \(w\), and \(g\le2T/\|w\|\) is bounded, since \(\|gw\|\le2T\). Testing \(g\mid h_1\), parity, and the cut leaves at most \(O(1)\) base ordinates per pivot. Each third-norm lookup has \(O_\epsilon(T^\epsilon)\) candidates. This proves \(O_\epsilon(T^{2+\epsilon})\) total work. The pivot–determinant scan instead has a range of order \(T^2\) in \(b\) per pivot in this sector, giving a \(T^4\)-scale search envelope before filtering.

All arithmetic uses integers of \(O(\log T)\) bits with the Bezout companion chosen by the Euclidean algorithm. The rank-two output itself is \(O_\epsilon(T^{2+\epsilon})\) by this enumeration. The estimate does not give a main term for the count at scale \(T^2\).

## The fixed congruence class matters on the native circle

Use native shifts \(2,28,86\) at \(n=102\). The middle shift can be either \((1,2)\) or \((3,0)\); the other labels are \((0,0),(4,1)\). For the canonical vectors \(V=(0,4)\), \(U_1=(5,7)\), \(U_2=(0,10)\), take
\[
 w=(5,3),\quad g=1,\quad q=(3,2),\quad A=34,\quad C=21.
\]
Then \(T^2=100,\ u_0=12,\ \rho=20,\ a=-18,\ b=30\). The physical cut \((101,102]\) gives the single base ordinate in the progression and two canonical third-norm candidates. The pivot and determinant have sizes \(\sqrt{34}/T\) and \(30/T^2\) relative to the large-sector scale, respectively.

The circle \(X^2+Y^2=3400\) has 24 signed integer points. Exactly 12 satisfy \(X\equiv21Y\bmod34\). The true point \((30,50)\) corresponds to \(U_2=(0,10)\). The point \((30,-50)\) lies on the same circle and has \(|Y-\rho|=70\), within the relaxed difference disk, yet it fails the fixed congruence already before the canonical wedge test. Thus even with the base fixed, replacing the lattice circle by an unweighted norm circle changes the candidates in the large-determinant range. The discrepancy is attached to the fixed pivot's chosen lattice.

More generally, for odd squarefree \(A\) of split primes coprime to a represented \(M>0\), the full signed circle of norm \(AM\) has \(2^{\omega(A)}\) times as many points as the circle in this chosen pivot lattice. Each split Gaussian prime permits either conjugate in the unrestricted circle; multiplication by \(\overline w\) selects one at each prime. This identity concerns the whole signed circle and makes no assertion about how the counts divide after imposing an angular sector or the physical cut.

## Replay

The deterministic control compares the projection and the direct canonical norm enumeration on both original cuts from \(X=107/4\) and \(X=409/4\), with every original label order restored. It also checks inclusive and open endpoint cuts, both labels of shift \(28\), the exact parity identity, and invariance under replacing the Bezout companion. The larger fixed-pivot example uses only the cut \((101,102]\) and the modest circle of norm \(3400\).

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The reusable interfaces are `pivot_points` for one primitive pivot and `large_sector` for a direct-address enumeration with specified lower pivot and determinant bounds.
