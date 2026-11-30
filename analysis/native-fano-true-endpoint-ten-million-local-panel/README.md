# Actual Fano target with a true endpoint and a complete 10,000,000 local panel

This constructs an actual ordinary-height target on the original seven-label Fano address (#1536, #1543), not a solution of the remaining six global norm gates.

Keep c=(20748,45220,13260,184756,15708,20020,12540), b=3^46189, H=25+b^4, U=b²+2k², n=25+U². Start k at the verified odd top-label residue 8732953510580026147810689787569370037240378698023 modulo twice the product of the seven split-prime squares. For each inert prime p through 101399 in increasing order, choose the least 0≤s≤14 for which b²+2s² does not equal any ±3^(c_j/2) modulo p; impose k≡s modulo p. The first five controls p=3,7,11,19,23 are 1,1,2,1,2. For p≥31 the first 15 squares are distinct and there are at most 14 prohibited signed residues. Use the least resulting CRT representative.

The CRT modulus is 73,201 bits and k has 73,200 bits. Direct integer arithmetic gives k<b/20, H<n<2H, and n−H=(2kb)^2+(2k²)^2. Every one of the 49 original split-prime valuations holds. At 2 all seven residuals have valuation three and odd part 1 mod 4. A full independent finite sieve checks that the seven actual residuals are units at all 332,398 inert primes through 10,000,000. This is not a factorization above the cutoff.

## Any prescribed finite inert panel after common exponent scaling

For a fixed finite panel, require the positive scaling t to be congruent to 1 modulo all orders of 3 at the selected odd primes other than 3, at the seven original split-prime squares, and at modulus 64, and require t odd. Replace every c_j by t c_j; take b=3^(t·46189). All specified residues and the top-label k selection remain valid, including mod 3 by positivity of the exponents. Repeat the deterministic finite CRT construction (including all five small controls if desired) and use its fixed representative k. Increasing t in this arithmetic progression makes b exceed 20k. This proves ordinary height with one true endpoint and every prescribed local norm gate. At odd inert primes, units are local norms from the unramified Gaussian quadratic extension. At 2 the same 1 mod 4 odd unit test holds; the split-prime valuations remain exactly those prescribed. No claim is made for the six other global norms.

Run `python3 -I -B verify.py` for the unscaled 10-million instance. The exact proof of the scaling lemma is independent of that experiment.
