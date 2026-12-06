# A common split prime and a torsion-free Kloosterman eigenvalue group

Exact arithmetic follow-up to #2568. For p=1009, let the twelve arguments be the nonzero values of alpha times an ordered difference in {0,1,3,4}, for alpha=303,606. For each argument t, let T_t be the usual signed Kloosterman trace over the p-th cyclotomic field and let the two roots of X^2 - T_t X + p be included among the generators, together with p.

At a place above p, T_t reduces to 1: each cyclotomic term reduces to 1 and the signed sum of p-1 copies gives 1. The roots are therefore a p-adic unit u_t congruent to 1 and p/u_t. Every group element is a product of a power of p and powers of the u_t. Any torsion element necessarily has valuation zero, so its reduction is 1. Torsion reducing to 1 in a p-adic field has p-power order.

The companion replay verifies that the single prime l=326964431 is -1 mod p, that the p-th root chosen over its quadratic residue extension has conjugate inverse, and that all twelve quadratic discriminants are nonzero squares in F_l for this common choice. Hensel lifting gives a common embedding of the real cyclotomic trace field and of all the quadratic roots into Q_l. The latter field contains no primitive p-th root since p does not divide l-1. This rules out all nontrivial p-power torsion, and proves the arithmetic group is torsion-free.

This certificate alone does not identify the eigenvalues of the original nearby-cycle or global middle stalk with these generators. It does not establish the existence of any rank-three constituent, its confinement, or the required signed eigenvalue absence at w=1.

Replay: `python3 -I -B check.py`.
