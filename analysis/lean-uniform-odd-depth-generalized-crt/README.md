# Uniform odd-depth progressions with exact generalized CRT

Lean 4.28.0 Std. The uniform arithmetic API takes a finite list of integer shifts with certified local residue locks. It has no Pell or original-menu hypotheses. The exact-depth and two-square obstruction are reused from the pinned proofs.

## Uniform progression

A lock records a shift s, an ordinary prime p≡3 mod 4, odd depth e, and a canonical residue ρ modulo p^(e+1) with that exact depth. Its condition on x is (x−s) mod p^(e+1)=ρ. `lockAt` constructs the canonical lock from one signed exact-depth witness.

Given a simultaneous seed b, the explicit step D is the lcm of every lock modulus, with step 1 for the empty list. Put L=max(1,lower,1+s for each shift s). The first retained value is L+((b−L) mod D), in the interval [L,L+D). `all_fits_iff` characterizes the full signed intersection by one congruence modulo D. `tail_iff_progression` proves that above L the entire intersection is exactly the indicated progression with a nonnegative integer index. The literal residuals stay fixed modulo each p^(e+1), and the positive tail gives their exact odd depths and excludes two integer squares for each listed shift.

## Generalized CRT route

`CongruenceJoin` imports only Std. It constructs extended Euclidean coefficients and proves that two congruences are compatible exactly when gcd(m,n) divides the signed difference of the residues. A successful join retains the entire solution class modulo lcm(m,n). The finite solver repeats those exact joins and returns none exactly when the system is incompatible. `UniformLockJoin` translates the residual locks into this solver, supplies the seed on success and proves that the returned modulus equals the uniform step.

The solver checks compatibility of supplied residue locks. It does not supply an odd-depth lock for every shift or claim failure of an original full menu.

## Controls

The shifts 28 and 10 give exact residual classes 3 modulo 9 and 21 modulo 49. With lower bound 32, the certified progression is x=472+441t for every integer t≥0. At x=22, the shift-28 residual is −6 and still has residue 3 modulo 9 and exact depth one. At x=25 the residual is −3 and has depth one but a different residue. At x=28 the residual is zero, represented by (0,0), and has no finite exact depth. Two incompatible locks at shift 28 produce no CRT solution. The moduli 9 and 15 control joins at modulus 45 and shows that requiring congruence modulo their product 135 would miss a genuine solution.

## Replay

Run `bash replay.sh` with official Lean 4.28.0 and the two pinned input ZIPs in the parent directory, or pass their paths in norm, freshness order. Set LEAN_BIN for a direct Lean installation. The replay checks hashes, compiles from a fresh directory, and compares the declaration-level output. The audited dependencies use at most `propext`, `Classical.choice` and `Quot.sound`.


Public source directories can also be passed as `bash replay.sh NORM FRESHNESS`:
- [Norm obstruction](https://github.com/Samsen879/a303656/tree/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion)
- [Reflected freshness](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)
