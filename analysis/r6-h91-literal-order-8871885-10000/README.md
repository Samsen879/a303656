# Close the literal H91 mixed order 8,871,885

We prove (10000\in J_m) for (m=8,871,885) with the frozen H91 E,S, g=600836544 and c_m=800287. By #2349 this gives H_m=1. Inside the order divisor lattice of 44,359,425, only 14,786,475 and 44,359,425 remain. This does not prove H_B=1 or a tenth witness.

The second trace is the same as the verified m=2,957,295 case #2366. Extending from m to 3m adds exactly eight primitive sectors with v_3(d)=2; for these, Ψ_d(T)=Ψ_(d/3)(D_3(T)). For every new primitive sector the two algebra norms and coefficient determinant jointly generate 1. The replay checks all eight scalar gcds, exact coordinate divisibility when reducing the Dickson index, the literal E,S and canonical inverse, and the largest primitive norm modulus of 33,525,930 bits. Multiplying these ideal identities into the previous (5=AL_m+Gf_2) identity yields (5in(L_{3m},f_2)). Squaring with N_R(T−2)=50000 gives the integer M=1,250,000 in J_(3m). The final exact carry (N_R(f_2)=390000+QM) gives (10000=(5+16Q)M-16N_R(f_2)).

Replay: `g++ -std=c++17 -O2 verify.cpp -lgmpxx -lgmp -o replay && ./replay both`. The root ran the complete replay with both literal orders and all added sectors, about 114 seconds. No prime-size limit is imposed; no old gate is changed. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
