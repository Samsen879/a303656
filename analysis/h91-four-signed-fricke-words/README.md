# Four signed Fricke words for one projected H91 stock fibre

Scope: the two literal assigned-trace blocks with \(m=5,25\), projected fibre \((4,10)\pmod{d/13}\). This certificate does not cover other stock fibres or certify a new global rank bound. It checks the four necessary words on the assigned trace; no additional swapped-trace or catalogue-wide claim is required to use the panel there.

Keep the assigned trace and the original \(x=\alpha^m=H^a,\ y=\beta^{11}=H^b\). In particular, the \(m=5\) calculation uses \(x=\alpha^5\). Each row tests \(ua+vb=c\bmod N/13\), where \(N=9d\).

| \((u,v,c)\) | Exact ninth signatures \((a_9,b_9)\) |
|---|---|
| \((3,-1,2)\) | \((1,1),(4,1),(7,1)\) |
| \((7,-3,-2)\) | \((4,1),(4,4),(4,7)\) |
| \((1,-1,-6)\) | \((1,7),(4,1),(7,4)\) |
| \((2,-1,-2)\) | \((1,4),(4,1),(7,7)\) |

Every row satisfies \(4u+10v=c\), so it holds on the pinned stock part. In the ninth coordinates \(\bigl((a_9-4)/3,(b_9-10)/3\bigr)\), the rows are the four lines through the origin of \(\mathbb F_3^2\). The first three cover the phases \(a+b=2,8\bmod9\), one signature apiece. The fourth covers all of phase \(5\). Removing any row leaves two signatures uncovered by the panel.

A hit forces \(H^{-13c}x^{13u}y^{13v}=1\) through the original cap. The pinned stock pair fixes the relative signs because \(\epsilon\,4u+\eta\,10v=c\) holds only for \(\epsilon=\eta=1\). All eight exact Fricke-norm gcds with the literal signed \(V\) are **1**. The four norm sizes are 314,312, 314,312, 942,936, and 314,312 bits in each block. This excludes 432 formal address completions per original phase.


Replay with `python3 -IB check_cover.py`, then `g++ -O3 panel.cpp -lgmpxx -lgmp -o panel && ./panel | diff -u ROOT_REPLAY.txt -`. The trace triple relation is necessary because for (A,B) units and (C=AB), their traces (r,s,t) satisfy (r^2+s^2+t^2-rst-4=0), by expansion; inverses give the same traces. The exact gcd one rules out sharing a prime divisor with the native signed ordinate at every lift depth.

