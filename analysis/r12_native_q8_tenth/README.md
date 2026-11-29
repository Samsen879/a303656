# All eleven specified native q=8 parents die at precision 11^10

Scope: native index 76, twist 1, constants (1740,1722,1688,1362), gauge x_0=1, and the eleven literal parents indexed by q=beta-3 alpha=8 modulo 11 in the pinned chart. Indices are zero based. This is a statement about the original 33 residual equations on these mod-121 parents. It is not a statement about all native local roots, all q=4 parents, or the integer representation conjecture.

The ninth-layer result in [#325](https://github.com/Samsen879/a303656/pull/325) leaves exactly 2*11^32 genuine roots modulo 11^9 per parent, all rank zero in the reduced chart. At the tenth layer none lifts.

## Exact precision and pivot transport

Put p=11. The 25 unit equations give a unique p-adic graph over the seven free coordinates in each fixed literal parent. Substitute X_free+p^2*t in the remaining original residuals and divide by p^4. The packet modulo p^6 has total degree at most four: the degree-d term in the original graph has a factor p^(2d) before division, so all degree at least five vanish and cubic and quartic coefficients have the claimed factors p^2 and p^4. The graph is valid over Z_p by the unit minor and the residue at the specified parent. The reduced packet is recovered from exactly 330 Newton nodes; factorials through 4 are units.

In each rank-zero coarse chart use t+p*z and solve the unit pivot, retaining the original row identities. On the pivot tangent frame the leading quadratic vanishes, so the first pivot correction modulo p is affine on the frame. In the remaining packet f modulo p^4, each coefficient of degree d=2,3,4 has p^(d-1) as a factor. The zero affine rank makes f/p=H well defined coefficientwise. Its cubic and quartic terms have factors p and p^2; H comprises the corresponding original rows after division by p^7.

For an eighth-layer plane Y(w)=b+Dw, the ninth layer is C(w)+M(w)v=0. The only active rows are 15, 26 and 27, and only row 26 of M varies. A fixed minor is nonzero with constant determinant; solving with its polynomial inverse gives v(w,u), with three unconstrained digits u. The verifier substitutes this v back into all rows and checks the resulting polynomial identities coefficientwise. Expanding H(Y+p*v+p^2*h) and dividing by p^2 shows that in the remaining rows the obstruction is

    H_j(Y)/p^2 + (DH_j(Y)/p)*v + Q_j(v)  mod p,

where Q_j is the leading homogeneous quadratic of H_j modulo p. The row's next-digit coefficient is zero. The carried quotients in these rows are coefficientwise defined; the verifier reconstructs the degree-four carry and degree-two slope and transports all terms before testing the row.

The surviving planes yield row 29 equal to (L(w)+c)^2+delta, independent of u, with delta=4 or 5; both negatives are nonsquares modulo 11. In each parent eleven rank-zero coarse charts contribute eight planes per chart blocked at layer nine and two per chart blocked at layer ten, one of each delta. The count 22*p^(2+3+26)=2*p^32 at the ninth layer is preserved. In the original evaluator, a full q=8 coordinate witness from the ninth layer has nonzero carries 7 and 9 in rows 28 and 29 and an inconsistent full original lift equation. The q=4 control passes the same evaluator at layer ten. Higher precision implies precision ten, so the exclusions persist in these parents.

## Replay

Set BASE to the checked out directory `analysis/r11_seventh_native_rankzero` at [the pinned evaluator and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero). Run from this directory:

    PYTHONPATH="$BASE" python3 -B q8_tenth.py "$BASE/frozen"

The former ninth-layer checker is included with only its entry point guarded. The checker validates hashes of the frozen catalog and original evaluator. Independent replay log is included. The exact canonical ledger digest is `903e20e3417e6e4f8c5689e238cc9b740c69746a39e6d92384a4a23d697736e5`.
