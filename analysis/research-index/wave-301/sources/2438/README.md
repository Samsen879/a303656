# Native cubing and an exact finite H91 sector-9 exclusion

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a uniform-in-origin conclusion for the four explicit physical order labels only. It is not an evaluation of the full sector or a tenth physical integer.

**I closed the complete native sector-9 slice with physical orders $9,117,38331,498303$.** The exact certificate excludes this slice for every positive origin $O$ with $\gcd(O,S)=g$, including the frozen $E$. It used no physical-prime scan. The full $G_9$ and $H_B$ remain unresolved. The nine positives, 47 negatives, and literal $e=73$ replayed unchanged.

## Cubic reduction with the native branch preserved

Keep $g=\gcd(E,S)$, $C=S/(657g)$, $L=gC$, and $T_j=\beta^j+\beta^{-j}$. The full sector modulus is $V=T_{3L}+1$. For the original $F(T)=T^2+356T+49284$, the exact identity
$
D_3(T)-a-bT=(T-356)F(T),
\qquad (a,b)=(17545104,77449)
$
gives the polynomial for the cubed traces,
$
F_3(U)=U^2-7518364U+119702367086724.
$

Modulo $V$, $\omega=\beta^{S/3}$ satisfies $\omega^2+\omega+1=0$. The three traces at $O+jS/3$, for $j=0,1,2$, are the roots of $D_3(t)-T_{3O}$. Multiplying their $F$-values therefore gives $F_3(T_{3O})$ modulo $V$. Their three gcds with $V$ are pairwise coprime. At $p\ne3$ dividing $V$, the traces are distinct since $\beta^O$ has order divisible by nine. Two of them cannot both be roots of $F$ because their cubings agree and $\gcd(V,b)=1$. At 3 their $F$-values are units.

The native gcd is recoverable at full depth:
$
H=\gcd(V,F_3(T_{3O})),\qquad
\gcd(V,F(T_O))=\gcd(H,T_{3O}-a-bT_O).
$
The extra factor $T_O-356$ is a unit on $H$. Indeed, a prime dividing both would divide $F_3(D_3(356))=b^2F(356)$, whereas the exact modular checks give $\gcd(V,bF(356))=1$.

**The branch read is necessary.** At $p=189377$, take $O=E+181S/1503$ and $O_j=O+jpS/3$. All three have the same full Pell pair for $\beta^{3O_j}$ modulo $p^2$, and common trace $23988891544$. Their $F(T_{O_j})$ residues are respectively $19246573887,\ 277789950,\ 16339432150$, giving gcds $(p,1,1)$ with $p^2$. At the actual frozen $E$, both the cubed and original gcds with $p^2$ are $1$.

## Evaluated slice

For $m\mid C$, put $V_m=T_{3gm}+1$ and
$
N_m=\operatorname{Norm}_{\mathbb Z[U]/(F_3)}(D_m(U)+1),
\qquad A_m=\gcd(N_m,V_m).
$
The whole cubic gcd $\gcd(V_m,F_3(T_{3O}))$ divides $A_m$ at every depth. In its quotient one can substitute $U=T_{3O}$, where $F_3(U)=0$ and
$D_m(U)=D_{O/g}(T_{3gm})=-1$.

The verified result is $A_{55367}=1$, with a 2,589,318-bit $N_{55367}$ and $55367=13\cdot4259\mid C$. This closes every physical order $9j$ with $j\mid55367$. The full replay checks the period residue by both Pell-pair and Dickson powering and verifies the extended-gcd identity. 
Compile with `g++ -O2 check.cpp -lgmpxx -lgmp -o check` and run `./check $(cat E.txt) $(cat S.txt)`. Expected output is `2589318 1`, the exact norm bit length and exact gcd. Root also separately reproduced the three branch residues modulo 189377 squared and the unit at the exceptional polynomial factor. Dependencies: #2400, #2403, #2413, #2420.
