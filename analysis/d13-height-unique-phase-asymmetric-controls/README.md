# Unique physical phase for a fixed native axis core

Base: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a height and orientation tool with two finite native controls, not a third seven-row point.

Write $B=3^{92378}$, $C=3^{22610}$, $A=(B-C)/2$, $S=(B+C)/2$, and $V=\lfloor\sqrt{2B^2+25}\rfloor$. For any positive physical axes $(a,b,d,t)$ with $ab=A,dt=S$, native height implies
$$
169a^2+b^2+169d^2+t^2\le 26V.
$$
For either chosen product $X=A$ or $S$ and the other product $Y$, the complementary pair contributes at least $26Y$ by AM–GM. Thus a physical coordinate $x$ satisfies $169x^2+(X/x)^2\le26(V-Y)$. If this interval is nonempty, its ratio of endpoints is $c+\sqrt{c^2-1}$, for $c=(V-Y)/X\ge1$, by solving the quadratic in $x^2$. Since $V<10B/7$ and $B>25C$, for either product $c<53/28=(7/2+2/7)/2$, so the ratio is strictly less than $7/2$.

Fix $a\mid A$ and a positive 3-free core $d_*$. Allow all nonnegative $\ell$ with $d=d_*3^\ell\mid S$. The signed axis orientation requires $3b+2t\equiv0\pmod{13}$. Here $13\nmid S$; hence $13\nmid t$, and if $13\mid b$ there is no admissible phase. Otherwise $d\equiv-2S(3b)^{-1}\pmod{13}$. When it is soluble this equation pins $\ell$ modulo 3, because 3 has order 3 modulo 13. Different admissible exponents in that class differ by at least 3, giving a ratio at least 27, impossible under the height bound. This proves **at most one physical phase** per fixed $(a,d_*)$, independently of the factor exchange size.

## Native controls

Run `python3 -I -B replay.py`. The pinned stock has both previously known positive seven-row controls. The new physical control has tag 4193723995, phase (22610, 21284), and exactly the marked rows 73, 29, 53, 956353. The companion tag 267103771 has rows 73, 29, 956353, and cell 6 in the otherwise correct mod-53 row vanishes modulo 53 squared. The formal phase correction repairs that square residue but is not a new physical point, by the height/orientation theorem.

Both replays use $z=3-2i$, both original oriented Gaussian products, both heads, ordinary height, all 49 marked valuation cells and all 42 inert gates. This PR makes no exhaustive exchange count claim.

Evidence pointers: #1912, #2339, #2408, #2412, #2416.
