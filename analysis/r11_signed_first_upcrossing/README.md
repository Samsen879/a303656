# Signed first-upcrossing certificate for the free-phase covering cost

Let finitely many distinct primes p>3 with p=3 mod 4 each contribute one arbitrary congruence class. If their union covers J consecutive integers and P is their product, then
- log P > 3.08 J for log J >= 10^39;
- log P > 3.0811 J for log J >= 10^49.

This improves the eventual 2.964697 J bound of [#201](https://github.com/Samsen879/a303656/pull/201) in the stated free-phase model. It is not an all-prime result, a claim about a specified finite native 3/5 address, or a pointwise theorem. Natural logarithms are used throughout. The enormous explicit thresholds are sufficient rather than estimated minimal.

The portable tool is a signed tree bound. Within each finite-support prime-product tree, the normalized tail phase is constant except at identified upward edges. Charge an envelope only beneath the first such edges, which have disjoint descendant subtrees. This retains genuinely negative root terms while controlling positive tails from arbitrarily far beyond the finite root list. The proof also tracks two weighted moments to transfer the full-support coefficient to a finite cover. The verifier includes a real counterexample to extending the prime-start reciprocal-log constant to all real starts, and a negative tail whose descendant actually turns positive. The full coefficient is strictly above 3.081222362460 before the finite loss.

Read [PROOF.md](PROOF.md) for the construction, exact quantifiers, and analytic inputs. Run `python3 -u verify_signed_cost.py` with assertions enabled. It uses standard-library Python only, checks the finite kernels and root certificates with integers/rational enclosures, and prints its explicit deductions from the proved analytic tails. The root replay obtained cost lower bounds 3.080088176460 and 3.081171764260 at the two displayed thresholds.
