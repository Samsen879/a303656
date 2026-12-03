# Exact variable pullback of an accepted integer certificate

The two power-two certificates in the final chain were derived from the accepted
F3682 and G3680 certificates without another lattice reduction.  This
is a transformation of explicit integer data, not a claim that a
previous phase bound can be applied outside its stated domain.

Let the old depth base be r0 and K=10r0, with degree-four P and support
q^i z^j satisfying j+3i<=6.  For delta=2 put

    r0_new = r0-delta,
    K_new = K-10delta,
    z_old = z_new/3^(2delta).

Every coefficient P_j and every displayed row coefficient R_ij is
exactly divisible by 3^(2delta*j); these are checked ordinary integer
divisions.  Divide them accordingly, recompute c from the actual
stock, and recompute both endpoints of the new w box from t0,t1.
The variable q and its original integer bound are unchanged.

The new certificate is accepted only after all of these independent
checks, with the new modulus 3^K_new:

1. P_new(z)^2(104U-4c_new^2 z)=a0^2 coefficientwise modulo 3^K_new.
2. Every Taylor layer of R_new(P_new(z)+v,z) has the required
   divisibility by 3^((s-h)K_new).
3. The full signed-q/positive-w box norm is strictly below 3^(sK_new).
4. Since the original w is odd, R_new(q,w^2) is odd for both q
   residues modulo 2.

Dividing coefficients by powers of 3 preserves the last parity check.
The first three conditions are actually checked, rather than inferred
from an unchecked transformation formula.  In particular, the entire
polynomial identity is rechecked; a generic truncation need not survive
a precision-changing substitution automatically.

The resulting intervals are:

| Branch | Original source r0 | New interval | New K | Strict binary margin |
|---|---:|---:|---:|---:|
| F | 3682 | 3680..3709 | 36800 | 16 |
| G | 3680 | 3678..3707 | 36780 | 12 |

Margin k means exactly norm*2^k < 3^(sK), using integer arithmetic.
Both new certificates passed the independently written standalone
replay.  The original source certificates are retained under
`exploration/original_certificates/`.

## A concrete failed extension

For the same rows, delta=3 still gives integral transformed
coefficients, but the full-box norm is too large:

| Branch/new r0 | Norm bit length | Modulus-power bit length |
|---|---:|---:|
| F3679 | 116637 | 116622 |
| G3677 | 116578 | 116559 |

Thus these two transformed rows do not prove those next intervals.
This is a failure of these particular certificates and bounds.  It is
not evidence for an original integer point and not an impossibility
theorem for other lattice supports or height bounds.

An additional exact expansion around the centers of all four possible
q intervals and of the true w^2 interval reduces the norm by only
2..5 bits in these examples; all four boxes still fail at delta=3.
This experiment is recorded separately and is not used in the proof.

## Later accepted power-three extension

The power-two failure layers above were subsequently covered by genuinely new
power-three rows.  They are historical failures, not the final remaining bound.

The G row at r0=3578, K=35780 was first transported to F at the same r0:

    P_F(z) = P_G(z/169) modulo 3^K,
    R_F(q,z) = 169^9 R_G(q,z/169).

All 22 ordinary integer row coefficients and all P coefficients were compared
against this formula.  This is a transport of an auxiliary polynomial
certificate, not of an original stock point: w_F/13 need not be an integer.
The F box norm was independently recomputed from both original endpoints.

Then the exact coefficient pullback described above was applied with delta=5
for F and delta=7 for G, lowering K by 10delta.  Both resulting certificates
were accepted by the unchanged standalone independent verifier:

| Branch | New interval | New K | Power | Strict binary margin |
|---|---|---:|---:|---:|
| F | 3573..3679 | 35730 | 3 | 32 |
| G | 3571..3679 | 35710 | 3 | 25 |

Both parity polynomials are 1+q^2+q^3, identically 1 for q=0,1 modulo 2.
The final necessary bounds are therefore F r<=3572 and G r<=3570.

The next fixed-row attempts, F delta=6 and G delta=8, have respectively
norm/modulus bit lengths 169860/169845 and 169772/169750.  Both fail.  Exact
centering in all four original q boxes and the actual w^2 box still admits odd
modulus multiples.  This gives a reproducible threshold for these fixed rows,
not a statement that no other certificate can work.

See POWER3_TRANSPORT_INDEPENDENT_AUDIT.md and the independent scripts
power3_pullback_threshold_audit.py and reuse_power3_rows_interval_audit.py.
