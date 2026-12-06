# Exact reduced-order covering exclusion in both true H91 full blocks

Extends #2583 and #2588. The numeric proof concerns the original capped supports in the three signed ninth-phase slices, not formal stock alone.

**Both literal H91 blocks have no signed support at selected reduced orders $r\le655$.** All 378 covering-norm gcds with the complete literal signed period are 1. On the frozen stock this forces $r\ge689$ and $\varphi(r)\ge624$. A prime reduced order must be at least $739$.

### Finite covering modulus

For a literal slice $(m,u)$, use its original signed word $W=x^uy^\epsilon$ and the norm
$
J_{m,u}(h)=\operatorname{Nm}_{R}\!\left(
D_{umh}(T)-D_{11h}(-356-T)\right).
$
At a prime in the slice, if $\operatorname{ord}_p(W)\mid h$, this norm contains the entire original capped prime power. The other sign and swapped trace are units.

I chose the cutoff from an independent $2^{20}$-bit budget. Since both outer reciprocal moduli are below 224,
$
\operatorname{bitlength} J_{m,u}(h)\le4+16\max(um,11)h.
$
The largest $\max(um,11)$ is 100, giving a uniform cutoff of 655. There are 71 stock divisors through that cutoff, with 63 maximal under divisibility. The lcm of the 63 norms is a complete covering modulus for each slice. Its intersection with $V=D_{15gd}(38)-1$ can be computed without expanding the lcm:
$
\gcd\!\left(V,\operatorname{lcm}_h J_{m,u}(h)\right)
=\operatorname{lcm}_h \gcd\!\left(V,J_{m,u}(h)\right)=1.
$

The largest norm actually used was **1,002,361 bits**. An independent Pell-multiplication kernel reproduced the $m=25,u=4,h=559$ gcd. At the native signed prime $8566145281$, the actual native folds give capped gcds $1,1,p$ at $h=29,37,1073$, respectively. That depth-one positive control lies outside this cutoff and uses different raw folds from the literal blocks. The nine positives, 47 negative gates, and literal $e=73$ replayed. **$H_B$ remains unknown.**



Replay: `python3 -I -B native.py --emit | python3 -B generate.py > IN.txt`. Check its pinned SHA then build `g++ -O3 check.cpp -lgmpxx -lgmp -o /tmp/a303656-h91-cover655`. For each m in 5,25 and u in 1,2,4 execute `/tmp/a303656-h91-cover655 m u < IN.txt` and compare with the exact 63-row archived ledger. The compact cross-computer package independently checks all 378 literal gcd rows; separate native fold controls are described in the text, not attributed to this driver.
