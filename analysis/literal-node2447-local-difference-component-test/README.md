# A literal thickness-two node determines the local difference image at 2447

**At the bad prime \(2447\), the local difference image is exactly the anti-invariant subgroup with trivial component class.** The literal \(T\) passes this test. The literal torsion class \(\tau\), and hence \(T+\tau\), fail it. I also verified that the ambient norm-one square-class equation is solvable locally at \(3,7,11,2447\). That ambient result neither computes the Selmer preimage nor establishes global Mordell–Weil membership. **Literal \(C\) and global \(T\) remain UNKNOWN.**

### Exact difference image at \(2447\)

Put \(p=2447\), \(L=\mathbb Q_p(i)\), and \(g(z)=G(t+z)\). The special fiber of \(y^2=-zg(z)J(z)\) has exactly one double branch root, at \(z=1075\bmod p\). The corresponding simple roots \(\alpha\) of \(g\) and \(\beta\) of \(J\) have lifts
\[
\alpha\equiv407277,\qquad
\beta\equiv4674845\pmod{p^2},\qquad
(\beta-\alpha)/p\equiv1744\pmod p.
\]
The tangent unit is \(-2\bmod p\), a nonsquare. It becomes square over the unramified quadratic \(L\).

Near the node, divide \(y\) by the square root of the unit multiplying \((z-\alpha)(z-\beta)\). With center \((\alpha+\beta)/2\), the local equation has the form \(ab=((\alpha-\beta)/2)^2\) after taking the sum and difference of the recentered coordinate and normalized ordinate, and has thickness 2. Resolution gives the genus-15 normalization and one exceptional component joined at two points. The component group is therefore \(\mathbb Z/2\), by the intersection-matrix quotient, and conjugation acts trivially on it. [Raynaud component-group description](https://arxiv.org/abs/2009.10284)

Writing \(A=\operatorname{Jac}(H_-)\) and \(c\) for the component map, the exact result is
\[
(1-\sigma)A(L)
=\{Y\in A(L):\sigma Y=-Y,\ c(Y)=0\}.
\]
Necessity follows from the trivial action on components. For sufficiency, the connected special fiber is semiabelian. The map \(1-\pi\) is surjective on its geometric points by Lang’s theorem. A preimage of an anti-invariant point is fixed by \(\pi^2\), so it lies over \(\mathbb F_{p^2}\). Lift that preimage by smoothness. The remaining anti-invariant error is in the formal kernel, where multiplication by 2 is invertible, and half the error corrects the difference.

Both \(B\) and \(I_+\) meet the main component, so \(c(T)=0\). Of the six \(J\)-branch sections in \(\tau\), exactly the section at \(\beta\) meets the exceptional component. Thus \(c(\tau)=1\). In particular, the local quotient \(A(L)^-/(1-\sigma)A(L)\) has order two, with representative \(\tau\).

**A computable descent coordinate.** On the linear \(G\)-branch at \(\alpha\), use the ordinary Kummer coordinate for \(u-\theta_\alpha\), where \(\theta_\alpha=-F_0/\alpha\). Its valuation parity kills differences because conjugation fixes valuation. On \(\tau\), exactly one factor, \(\theta_\beta-\theta_\alpha\), has valuation 1. Thus, **on actual local anti-invariant classes**, this single coordinate’s valuation parity equals the component obstruction. For \(T\), the coordinate is represented by the unit \(-\theta_\alpha\), with \(\theta_\alpha\equiv1862\bmod p\). For \(T+\tau\), the parity is odd. This gives literal passing and failing controls.

### Ambient descent scope

Let \(a=-F_0\) and \(F=gJ\). The monic odd model in coordinate \(u=a/z\) has polynomial discriminant
\[
a^{992}\operatorname{disc}(g)\operatorname{disc}(J)
\operatorname{Res}(g,J)^2.
\]
Thus an explicit support set for the global étale descent is the primes over the divisors of \(2a\,\operatorname{disc}(g)\operatorname{disc}(J)\operatorname{Res}(g,J)\). Away from this set the actual Kummer image is unramified, so component valuations of representative square classes are even. This is a support bound using this presentation. It gives good reduction at 11 and 863. The named primes \(2,3,5,7,13,17,2447,39929\) occur in the support bound. At an odd inert good prime the same connected reduction and formal argument shows that the entire anti-invariant subgroup is a local difference image. At split places the two completions are exchanged, and the difference equation for a pair of anti-invariant targets is immediate.

The **ambient norm-one** difference equation for \([\theta]\) passes at \(3,7,11,2447\). At 3 and 7, \(F_0\) has valuation 18. The nonzero branch depths are \(2,8,8/3\), coming respectively from the near \(G\)-root, rational \(J\)-root, and cubic \(J\)-factor. The corresponding integer-normalized valuations of \(\theta\) are \(16,10,46\), all even. All other branch valuations of \(\theta\) are even as well. At 11 and 2447 all branch values of \(\theta\) are units. In each factor, adjoining \(i\) is split or unramified quadratic, so these \(\theta\)-values are norms. Hilbert 90 then gives \(b/\sigma b=\theta v^2\) in the étale algebra. To impose the norm-one square-class condition, divide \(b\) by its étale norm \(n\): the étale degree is 33, and \(n/\sigma n\) is square because the étale norm of \(\theta\) is square.

That last argument concerns ambient square classes. At 2447 the component proof supplies the stronger **actual local** conclusion. A full global computation still needs the supported square-class generators in the two branch fields, including their localized class-group \(2\)-torsion, and the local Kummer restrictions. This audit gives no new dyadic descent computation and no global preimage.


### Reproduce

Run `python3 -I -B verify.py` with SymPy. Its independent exact replay checks the literal unique node, the lifts and angular unit, the relevant discriminants and full stated support table. The component group is the degree-zero quotient of the two-vertex two-edge graph (Raynaud), with its explicit nontrivial section. The actual local result is at 2447 only; the 3,7,11 ambient statements do not compute global descent.
