# Literal H91: exact scalar 10000 membership for m=4,032,675

With the original Pell constants E,S, put g=gcd(E,S), B=S/g, and m=4,032,675=3²·5²·17923. This is a literal divisor of B and its canonical inverse is c_m=800287. In the trace ring R=Z[T]/(T²+356T+49284), put f_1=D_m(T)−2 and f_2=D_(c_m)(T)−T_g, using Dickson traces and the original g. This draft proves **10000 belongs to (f_1,f_2)** exactly, not just modulo a diagnostic modulus. By #2349, H_m=1. This excludes every good physical-prime order dividing m in the original protected orbit, regardless of prime size. The complete B has other prime labels. H_B and the tenth witness remain UNKNOWN.

Set j=(m−1)/2 and L=(D_(j+1)−D_j)/(T−2). The even/odd Dickson formulas prove f_1=(T−2)L². The divisor (T−2) has norm 50000, so its division can be implemented by conjugation and two exact integer divisions. The root checker exactly computes L and N_R(L), which has 31,432,305 bits. It evaluates f_2 modulo N_R(L), using the exact original T_g computed by powering T_1=2X_2. This reduction is legitimate: N_R(L) already belongs to (L), and the norm and determinant gcds are invariant under changing the lift by N_R(L) times a ring element.

Write L=a_L+b_LT and f_2=a_2+b_2T. The norms of L and f_2 have integer gcd 625, and including b_L a_2−b_2 a_L gives gcd 25. Each of the two norms is in (L,f_2) by conjugation; the determinant is b_L f_2−b_2 L. Therefore integer extended gcd yields actual ring A,G with 25=A L+G f_2. Squaring and multiplying by 50000 now yields the original two-trace identity
```
31250000 = A² conjugate(T−2) f_1 + 50000(2AGL+G²f_2)f_2.
```
Independently N_R(f_2) belongs to (f_2). Its residue modulo 31,250,000 is 19,140,000, and −373·31,250,000+609·19,140,000=10000. The omitted multiple of 31,250,000 can be absorbed as an exact integer coefficient, proving membership without expanding T_g or printing enormous coefficients.

Replay: `g++ -O2 verify.cpp -lgmpxx -lgmp -o replay && ./replay`. Requires GMP. Root's independent binary Dickson implementation ran successfully, about 38 seconds. Source parameters are in frozen.inc and pinned by their original fixture; frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. No alteration of the existing nine positives, 47 negatives, or e=73 gates.
