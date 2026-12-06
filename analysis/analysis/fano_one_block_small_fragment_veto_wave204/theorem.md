**A five-row witness in any of the seven remaining cases cannot come from a single block split with a small fragment.** More precisely, suppose the plus divisor splits exactly one block of the 20-block catalogue, and that block comes from \(\Phi_m(3)\). Then **both fragments must be at least \(m\cdot81{,}394{,}436{,}149\)**. The threshold ranges from \(22{,}139{,}286{,}632{,}528\) to \(11{,}357{,}454{,}042{,}486{,}864\), depending on the block.

The exact check left **14** height-and-row-compatible fragment proposals. Every proposed fragment was coprime to the block it would have to divide. The obstruction applies before the prime-square and inert filters. Multiple proper splits and single splits with two larger fragments remain open. No new five-row or sixth-row witness was found. Fixed \(\Xi\) is outside this result.

### How the split certificate works

The first seven blocks are primes, including the block \(17\) whose exponent can already vary from zero to two. Each of the other 13 blocks \(K\) has catalogue exponent one, divides its listed \(\Phi_m(3)\), and satisfies \(\gcd(K,m)=1\). Every prime \(r\mid K\) therefore has \(\operatorname{ord}_r(3)=m\). Indeed, \(X^m-1\) is separable modulo \(r\), so a root of \(\Phi_m\) cannot have smaller order. Consequently each fragment of \(K\) is \(1\bmod m\).

Orient the smaller fragment \(u\) into either \(d\) or \(S/d\), writing that divisor as \(wu\). The factor \(w\) consists of whole blocks and the \(3\)-head endpoint \(1\) or \(C\). The exact height interval gives an interval for \(u\), intersected with
\[
m+1\le u\le\min\bigl(\lfloor\sqrt K\rfloor,\ mN-1\bigr),
\qquad N=13\cdot5301533\cdot1181=81394436149.
\]
The three ports \(13,5301533,1181\) are common to all seven cases. For each possible combined address \(v\bmod N\) of the oriented divisor \(wu\), there is at most one fragment in that interval:
\[
u=1+m\bigl[(v/w-1)m^{-1}\bmod N\bigr].
\]
Thus the certificate enumerates whole-block products in an exact interval and derives fragment values from the ports. It never sweeps candidate fragment sizes or factors the large blocks.

There were \(48{,}899\) whole-block allocations counted across the cases, orientations and endpoints. They gave \(172{,}474\) candidates after the three-port and height tests. The other base rows reduced these to 14. For example, moves \((0,4,6,8)\) at depth \(13056\) admit the formal fragment \(9206556167841\) for \(m=272\). Its gcd with that block is 1.

A genuine split control checks the distinction. On the coarser catalogue, the literal divisor with address `15060395714` splits \(443713=577\cdot769\) from \(\Phi_{48}(3)\), taking exactly \(577\). At moves \((2,4,6,7)\), depth \(16048\), this gives \(U\equiv2930169179\bmod2^{32}\) with ordinary height, both heads, both exact norm coordinates, all six inert checks and physical row \(29\). Both factors are already individual blocks in the 20-block catalogue.

### Standalone replay

Run `python3 -I -B check.py`. Root exact controls passed; independent audit pending. Uses seven replacement cases from #1953. Larger and multiple splits are open.
