# Close native H91 mixed order 14786475 by cyclic primitive scalar reduction

The literal E,S and the same second trace as #2366 give exact (10000\in J_{14786475}). Begin with (5in(L_{2957295},f_2)); the eight newly added primitive sectors have v5(d)=2 and are obtained via Ψ_d(T)=Ψ_(d/5)(D_5(T)). They contribute one scalar 5 (d=25) and seven scalar 1. Scalar ideal multiplication gives (25in(L_m,f_2)), so the usual squaring and N_R(T−2)=50000 gives M=31,250,000 in J_m. The literal norm residue is 19,140,000, and the exact integer carry gives 10000.

The independent root replay reduces seven primitive quotient rings to one modular coordinate when gcd(A,B)=1 for the linear-in-T primitive element A+BT. In that case B is a unit modulo the norm, because the norm is congruent to A² modulo B. Substitution T=−A/B mod N identifies the quotient exactly; the one remaining sector uses the two-norm/determinant method. All eight results agree, peak 55,876,549 bits. Run `g++ -std=c++17 -O2 verify.cpp -lgmpxx -lgmp -o replay && ./replay` (roughly 210 sec in the independent run). Only the top 44,359,425 order remains inside the recovered sublattice; full B and tenth still UNKNOWN. #2349, #2366, #2371.

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
