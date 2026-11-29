# Eighth-level transport on a fixed mod p^3 parent

This is a reusable coefficient-precision and root-counting rule, not a whole-chart result. It extends the local interface of #236 and counts all eighth-level lifts of the single positive mod 1331 parent selected in #217. #219 obtained an eighth-level result on a narrower parent.

## Coefficient contract

For an odd prime p, take a polynomial map F over the p-local integers and fix a parent x modulo p^3, with F(x) divisible by p^3. Let J and Q be its linear and homogeneous quadratic Hasse terms at x. Taylor expansion, divided by p^3, gives

    p^(-3) F(x + p^3 v) = c + J v + p^3 Q(v)  (mod p^5)

where c = F(x)/p^3. The three source precisions are F(x) mod p^8, J mod p^5, and Q mod p^2. The terms p^7, p^4 X and p X^2 at x=0 within the fixed parent separately show that the next lower source precisions do not suffice in general.

Keep invertible Smith frames U,V with UJV = D_0 mod p^3 and keep the matrix carry T=(UJV-D_0)/p^3 mod p^2. Write z=V^(-1)v, c'=Uc, and S(z)=Tz+UQ(Vz). Suppose the old low pivots are p^a with a <= 2, there are d free coordinates, and the old divisibility checks pass (c'_i divisible by the pivot on the low rows, and by p^3 on the high rows). For free input s mod p^2 set l(s)=((-c'_i/p^a)_low,s). The low equations determine z_low mod p^2 as l_low + p sigma with sigma_i=-S_i(l) mod p for a=2 and zero for a<2: divide the low row by p^a and substitute l mod p. Substitution into the divided high rows now gives the exact gate

    G(s) = c'_high/p^3 + S_high(l(s))
           + p D_low S_high(l(s)) sigma(s)  (mod p^2).

For completeness each low solution extends uniquely mod p^(5-a) for fixed high s: after dividing the pivot, the correction map is a contraction modulo p since p^(3-a) is divisible by p. The other a low digits are free. The high equation reads only s mod p^2, leaving 3 unused digits in each high coordinate. Thus each passing s represents p^E full points, E=sum(a)+3d. The correction in G can be genuinely cubic: in (p^2 X+Y^2,XY) it produces -p s^3 mod p^2, changing the precise eighth-level count.

## What the extra precision changes

If the full seventh-level coefficient contract is fixed, the next source changes have shape (Delta F, Delta J, Delta Q)=(p^7 A,p^4 B,p C). The low data modulo p^2 are unchanged, as are G mod p and its Jacobian. At any old root u, the eighth-level carry changes by the high projection of U[A+Bv_*(u)+C(v_*(u))] mod p, with v_*(u)=V(l_low mod p,u) mod p. The next-digit equation has the same Jacobian M(u) and weight p^(E+d-rank M(u)) if compatible, otherwise zero. This follows by substituting s=u+p t and reducing the quotient by p.

For an affine family v_*=b+D zeta and fixed combined projection Pi onto the left-kernel obstruction, the change is constant exactly when the projected linear part Pi(B+D_C(b))D and homogeneous quadratic part Pi C(D zeta) vanish. Here D_C is the derivative of C and D is the direction matrix. If the left projection varies with u, a constant source change can still alter the obstruction nonconstantly: the old gate (uv,v) from (XY,p^3Y) has left relation (1,-u) on v=0, so adding p^7 to the second source row adds -u. Equal seventh-level root sets without a full coefficient contract do not imply equal Jacobian ranks, as X^2 versus p^3 X illustrates at p=3 and p=5.

## Native control and replay

The entire #217 fixed mod 1331 parent with leading coordinates (1,370,749,721) has (N6,N7,N8)=(11^21,11^27,2*11^31). The check rebuilds the original eighth-level evaluator's quadratic gate and the four-dimensional translation kernel of its old reduction. It tests carry coefficients on each of 121 quotient roots: 119 are blocked by a projected constant and two have identically zero projected carry and rank 1. Each of those two contributes 11^4 times 11^6 times 11^21. The checker verifies an original-coordinate witness from each group, not just the reduced gate.

The #202 positive-sixth child covered by #236 starts with (1,997,23,72) and already has no seventh-level solutions, so no eighth-level solution there. It is a separate parent from the two surviving groups above.

Run with Python 3 standard library. From this directory, copy the checker into a temporary directory containing the frozen dependency files, obtainable from these exact upstream Git objects:

~~~sh
here="$PWD"
tmp="$(mktemp -d)"
git archive 8efc05583b5128af699a9a5e2e4b63e417edf0ac analysis/r11_seventh_native_rankzero |
  tar -x -C "$tmp" --strip-components=2
git show 1e540aa0d8d5b344e9da94a7fadb301ee5cb3005:analysis/r11_eighth_one_parent/eighth_one_parent.py >"$tmp/eighth_one_parent.py"
cp "$here/audit_eighth_fixed_p3.py" "$tmp"
(cd "$tmp" && python3 -B audit_eighth_fixed_p3.py frozen)
~~~

These objects are the #217 and #219 heads; if absent in a local clone, fetch the respective PR heads first. The printed toy counts include the cubic-carry test and the same-old-root-set counterexample. The coefficient and witness hashes are asserted. Nothing here claims a chart-wide result, infinite lifting, or integer realizability.
