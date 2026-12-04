# Valuation-aware unit addresses for a split plus prime power

## Normalize the literal stock before inverting

Fix a prime q and a physical plus label with positive fixed coefficients c,h. The actual integer axes are d=c e and t=h k, with positive e k=N. Write N=q^E N0, q not dividing N0. For a fixed unit stock core C dividing N0, every choice in the declared core stock has a unique form

    e=q^s C X,
    k=q^(E-s) (N0/C)/X,
    0<=s<=E, X a positive divisor of N0/C.

Conversely every such X produces an actual allocation. Thus 0<s<E is a literal split, and the complementary q valuation is E-s. A residue X in the following rules is a necessary local address until actual division and e k=N are checked.

At the fixed minus pair (a,b) and receiver U, put K=26U−169a²−b². Let

    alpha=v_q(13c)+s,     u=(13c/q^v_q(13c)) C,
    beta=v_q(h)+E−s,      v=(h/q^v_q(h))(N0/C).

Both u,v are units. Then 13d=q^alpha u X, t=q^beta v/X. The exact fixed-receiver plus trace modulo q^r becomes

    q^(2 alpha) u² X² + q^(2 beta) v² X^(-2) = K mod q^r.

Every inverse here is taken on a unit. In particular this statement does not invert either raw e or raw k if it has positive valuation.

## Exact forward and reciprocal trace rule

Put m=2 min(alpha,beta). If K is not divisible by q^min(r,m), the address set is empty. If r<=m and the divisibility test passes, all unit X are allowed at this trace precision. Otherwise put n=r−m and reduce precisely to depth n. On that reduced ring let

    A=q^(2 alpha−m)u²,  B=q^(2 beta−m)v²,  kappa=K/q^m.

Exactly the unit roots of A X^4−kappa X²+B=0 modulo q^n survive. They lift to all unit addresses with those first n digits at raw depth r. If alpha<beta the leading coefficient A is a unit and the direct rule applies. If alpha>beta, use Z=X^(-1) and solve B Z^4−kappa Z²+A=0, then invert each unit root. If alpha=beta both coefficients are units and both terms must be retained. The normalized kappa can still be zero modulo q because of cancellation. When the higher-valuation term vanishes at one precision, it must be restored at the first depth where its q power is visible.

Equivalently solve A Y²−kappa Y+B=0 with Y=X² and then lift all unit square roots of Y. In the unbalanced case the normalized kappa has to be a unit. With the leading coefficient put on the direct side, there is one possible Y modulo q, it has nonzero derivative there, and the subsequent square-root requirement still applies. In the balanced odd-prime case the discriminant form follows by completing the square. The implemented digit rule uses neither a division by 2 nor a simplicity assumption. If f(x)=0 modulo q^j, its next digits t satisfy

    f(x)/q^j + t f'(x) = 0 mod q.

A nonzero derivative gives one digit. A zero derivative gives either all q digits or none. This handles q=2 as well. The replay compares the quartic lift with either an independent normalized scalar reading or the squared-address route. Complexity depends on the number of intermediate lifted roots, and a singular cylinder can branch extensively.

## Exact backward rule for raw paired addresses

Forward at raw depth r,

    e_r = q^s C X mod q^r,
    k_r = q^(E−s) (N0/C) X^(-1) mod q^r.

If s>=r, require e_r=0 and read no unit digits. If s<r, e_r must have exactly the valuation s in this residue ring, and implies

    X = (e_r/q^s) C^(-1) mod q^(r−s).

The k coordinate behaves the same way at E−s, except that its readable unit gives

    X = (N0/C) (k_r/q^(E−s))^(-1) mod q^(r−(E−s)).

The raw pair and the declared owner are possible precisely when every saturated address is zero, every readable normalized coordinate is a unit, and the two X readings agree at the smaller readable depth. The deeper reading is then the single compatible local cylinder. With no readable digits all units remain. From raw d,t instead, include the known valuations and unit parts of c,h in the same formulas. Intersect a backward cylinder with a trace cylinder by comparing residues at the smaller depth. This is sufficiency for local addresses, with literal X | N0/C and the ordinary height and orientation still required for an original integer point.

The raw modular check e_r k_r=N modulo q^r alone can be strictly weaker. With both factors nonunits it sees their normalized product only at depth max(0,r−E); agreement of readable cylinders can require more digits. The native adverse below also passes the trace at the raw modulus, so adding that trace does not fix this mistake.

## Original 17² stock at both P6 receivers

Use frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d and the two literal axes at #2339 head 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24. At both, J=f34, d=c e and t=h k are reconstructed from the authentic source and c h N=S. The compact stock's index 0 is exactly 289, with all other entries units at 17. Both real axes satisfy v17(e)=v17(k)=1. Their fixed-plus trace valuations are respectively 2 and 3. Since c and h are 17-units, either unsplit owner gives trace valuation zero; hence it fails already modulo 17 at either fixed receiver, independently of the other unit choices and height. In the second receiver the balanced unit terms cancel at the first normalized digit. Rejecting its normalized nonunit trace would lose a known seven-row point.

The checker exercises depths 1 through 5 at each published receiver and all three ownerships. It verifies the true backward address of both published axes at every depth. It also runs a separate synthetic singular binary case as a check of the digit-lift implementation.

At receiver 337744603 retain the original signed F return phase tau=1431, a,b fixed, and the true 21 whole unit owners from compact stock indices 1 through 21. All other factors are frozen except for the declared 17 power. For the balanced branch with the authentic core C, depth 4 means that X has depth 2. The four unit roots are 72, 86, 203, 217 modulo 289. Joining the original mod-13 Gaussian direction gives exactly 86, 203, 1373, 2673 modulo 3757. The actual split inventory represented at that joined address contains 2,567 assignments. Exact directed endpoint certificates put 2,292 below and 268 above the physical product cut. Seven actual plus axes are reconstructed. The optional scalar audit compares every compatible assignment and its surviving word. Only the existing receiver 337744603 matches the trace at depth 5 among those seven, and it alone satisfies the original fixed-U square equations. Each reconstructed physical point is checked at its own receiver for ordinary height, both heads, the original signed Gaussian norms and row/inert data.

Two further literal integer controls in this same declared stock have unsplit ownerships s=0 and s=2. Their own receiver tags are 3629494363 and 2069244635. They retain both exact directed windows, both signed Gaussian norms, the heads and e k=N. Each has a different receiver from 337744603. Their own trace lifts exercise the direct and reciprocal branches, including the first exposed depth 5 of the term divisible by 17^4. The s=2 control also passes all 42 inert checks at its own receiver.

Finally use the actual second anchor e,k and replace only k by k+26*17^3. Both raw product and raw trace still agree modulo 17^4, the proposed t is in the original directed window, and the Gaussian coordinate congruence is unchanged. But the two readable X prefixes at depth 3 differ. This proposed pair has neither a simultaneous backward lift with that normalized stock choice nor literal e k=N. Its role is to test the modular check, not to claim an original point.

## Offline replay

The two predecessor source files and three original inputs are named and pinned in sources.json. No input archive or generated stock inventory is included.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py --audit AXES PHASE STOCK LAZY_REPLAY RETURN_REPLAY | cmp - receipt.json
~~~

This exact graph count concerns the declared 21-unit-owner balanced chart. The unsplit obstruction at the two pinned receivers is independent of that chart. No claim is made about varying both axes or arbitrary D=13 receivers.

Published exact predecessor proof packages: [signed stock graph #3627](https://github.com/Samsen879/a303656/tree/b1be82df3e37e8655ea8526294af8b499e71e541/analysis/d13-lazy-signed-stock-certificates) and [other receiver #3633](https://github.com/Samsen879/a303656/tree/a9431974d3505bf81a8e2d9e889744dc542e5fa8/analysis/d13-return-plus-stock-provenance).
