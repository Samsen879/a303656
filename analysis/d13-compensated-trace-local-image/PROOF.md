# When a minus prime-power split obstructs every plus allocation

## Fixed receiver and the forced plus trace

Keep the original B=3^92378, g=3^22610, A=(B−g)/2 and S=(B+g)/2. For a literal minus allocation ab=A put K=26U−169a²−b². Any original plus allocation satisfies d t=S and 169d²+t²=K. In this proof use x=13d, y=t and C=13S, so the question is a trace with prescribed product,

    xy=C,    x²+y²=K.

For a prime q, a declared minus split v_q(a)=s and v_q(b)=E−s, where E=v_q(A), forces the minus contribution to be divisible by q^m for

    m=2 min(s+v_q(13), E−s).

Therefore all choices in that split require the plus trace K=26U modulo q^m. If the trace relation at that depth has no local solution, no plus allocation can work, regardless of its inventory, signs or height. If the minus units determine a deeper exact congruence for K, that deeper trace class may be tested in the same way. Conversely, local trace solvability makes no assertion about actual divisors or the original endpoint cuts.

## Exact odd-prime criterion and ramification

For an odd prime q and depth r, the product-trace equations modulo q^r are solvable exactly when both K+2C and K−2C are square residues modulo q^r. Necessity comes from squaring x+y and x−y. For sufficiency choose square roots P,Q and take x=(P+Q)/2, y=(P−Q)/2. If C is a q-unit, both coordinates are automatically units. If C is a nonunit and the plus owner prescribes its own valuations, impose the declared valuations on these reconstructed coordinates, capped at r. A division by an additional fixed q-power in the physical coordinates consumes that many digits. The negative trace test itself is valid even if these additional constraints are omitted.

Here is the square test, including degenerate cases. If a trace factor is zero modulo q^r, its square test passes at the stated precision. Otherwise v_q(K±2C)=j<r is known. It must be even, and the unit after division by q^j must be a quadratic residue modulo q. For odd q a square unit lifts at every remaining depth by the nonzero derivative of its square root. These statements also give the exact local obstruction when one factor is ramified. If q does not divide 2C, at most one of the two factors is ramified.

The discriminant D=(K+2C)(K−2C) is only a preliminary square test. Two nonsquare units can have a square product. Likewise, a vanishing discriminant at the first digit does not decide whether its ramified factor lifts. The two square factors and their normalized depths are the exact tests.

At an inert prime q occurring in the original inert list and dividing A, suppose q does not divide 2*13*g. Then S=g modulo q. For a genuine minus split where m>0, K=26U modulo q. Ramification of a trace factor would give U=±S=±g modulo q. This is already forbidden by the original inert check at E_2=45220, since g²=3^45220. Thus at such an inert prime, any allowed first-digit trace solution has two square unit factors and all their future lifts exist. There is no hidden higher ramified trace obstruction there. For q=19 at the two fixed published receivers the discriminant is the nonsquare 8, so their split is already impossible at the first digit.

Two short odd-prime controls use the actual unchanged S. For the energy class U=3 modulo 19, K=26U has trace factors 8 and 15, both nonsquares, while its discriminant is the square 6. An explicit U in this congruence class and the original ordinary height is obtained by adding a multiple of 192 times all marked prime squares and all other inert primes to the first anchor U. It passes the two original heads, all 49 exact marked cells and all 42 inert tests. The energy value is not claimed to have original axes. It shows the discriminant-only error even within an allowed energy class. On the ramified class U=−S modulo 19, the representative U=−S+19 passes the first digit and fails the next because K+2C has valuation 1. The representative U=−S+19² has valuation 2 with square unit, and the second factor is a square unit. Their common class modulo 19 is excluded by the original inert condition. These diagnostics keep the real source S and distinguish finite saturation from an actual square lift.

## Exact binary rule and the native image at every depth

Division by 2 in the odd-prime reconstruction cannot be used modulo 2^r. For odd C, any solution has x,y odd and K even. Put k=K/2 as an integer and Y=x². Then

    Y²−KY+C²=0 mod 2^r
    iff (Y−k)²=k²−C² mod 2^r.

An odd Y is a square at that depth exactly when Y=1 modulo 2^min(r,3). Thus the discriminant root Z=Y−k must also obey the prefix Z=1−k modulo 2^min(r,3). This is an exact finite criterion, including a zero discriminant. It reconstructs y=C/x once a unit square root of Y is chosen.

For the prefix lift, if the discriminant vanishes at depth r, require Z divisible by 2^ceil(r/2) and intersect this cylinder with its prefix. Otherwise its valuation must be even, say 2v. Divide the readable prefix on Z accordingly and test the resulting odd root. Without a unit prefix beyond parity, the square image of odd units is 1 modulo 8 at full depth, with the projected condition at low precision. With a fixed odd prefix u0 modulo 2^j for j>=2, the square image is exactly u0² modulo 2^(j+1), and all higher digits are free. Indeed (u0+2^j z)^2 equals u0² plus 2^(j+1) times u0 z+2^(j−1)z², whose derivative is odd and which is bijective by binary digit lifting. This proves the stated prefix test through degenerate depths without enumerating a singular root class.

There is a simpler complete native image. The actual S is 25 modulo 64, so C=13S is 5 modulo 64. For odd x,y with xy=C over the 2-adics, x²−C is 4 modulo 8, hence v2(x−y)=2. Consequently K−2C=(x−y)² is 16 modulo 128 and K is 26 modulo 128. This condition is also sufficient at every depth. If K−2C is 16 modulo 128 then (K−2C)/16 is a square unit, and (K+2C)/4=C+(K−2C)/4 is 1 modulo 8 and also a square unit. Let their square roots be Z and V. The odd pair V+2Z,V−2Z has product C and trace K. Therefore the exact image of all possible odd plus residues at depth r is

    K = 26 mod 2^min(r,7).

In particular no binary trace lift alone can further refine this complete local image beyond depth 7. Literal plus stock and orientation are separate tests.

For the original U=27 modulo 64 and v2(A)=4, a split s=2 forces minus energy 32 modulo 128, hence K=30 modulo 128. Its plus trace already fails at r=3, independently of both minus units and all plus stock. The remaining possible original integral allocations have s=1 or s=3. Inspection of their exact unit squares modulo 32 gives the familiar allowed classes a/2=±7 modulo 16 for s=1 and a/8=±1 modulo 16 for s=3. The second equivalence uses A/16=5 modulo 16. Here the full binary image theorem explains both why the unit classes are necessary and why a deeper binary trace test cannot strengthen them. For the common prime 3, any simultaneous interior ternary split on both axes would force 26U=0 modulo 3, contrary to its fixed head. This last obstruction only concerns simultaneous interior splits.

## Literal native controls

The immutable #2339 axes at 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24 supply both complete receivers and the compact minus inventory. The base is 21ca85cc4eb2058ea165ceedabeb60425532a54d. All controls use the original signed Gaussian orientation. Each nominally new minus axis uses exact reciprocal transfers from the published stock while holding the original integer d,t and literal e k=N fixed. With that T fixed the proof recomputes W=floor(sqrt(26(Vmax−B)−T²)), the directed interval −W<=L<=−1 and its two exact inverse a endpoints, including the neighboring rejected integers. The control meets these cuts, both norm identities at its own U, and ordinary height.

- At fixed receiver 1694572635, move 41 and 647 into a and move 37 and 757 out. At fixed receiver 337744603, move 109 and 137 in and move 37 and 457 out. These actual dyadic unit changes have other own receivers, with own 64-head 59. In each case the fixed target requires K=90 modulo 128. It passes the exact trace test through r=6, but (K−2C)/16 is 5 modulo 8 at r=7. No original plus allocation can supply a square with that normalized digit. Thus this is a native higher-lift failure without changing either fixed receiver or claiming these controls as seven-row points.
- The additional literal exchange at receiver 1694572635 moves 54163 in, and 2 and 27361 out. Its actual v2(a),v2(b) are 2,2, and its own 64-head is 17. It passes the original orientation and ordinary-height window but exhibits the forced binary failure at r=3 for the fixed receiver.

The certificate rebuilds the actual original anchors, checks the all-depth binary image at nine finite depths, and compares the exact odd and binary algorithms with exhaustive small residue rings. No paired allocation chart is replayed. Findings beyond the local obstruction are restricted to the exact listed controls.

## Offline replay

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES PHASE RETURN_REPLAY MINUS_STOCK | cmp - receipt.json
~~~

Public predecessor for the original plus axis: [#3633](https://github.com/Samsen879/a303656/tree/a9431974d3505bf81a8e2d9e889744dc542e5fa8/analysis/d13-return-plus-stock-provenance).
