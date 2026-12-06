# Sharp expansion through length 90 and the gate for length 91

Use the ordinary-window definitions and real source boundary in #180: $I=[x+1,x+H]$, $J=[x-1,x+H-34]$, nine shifts $S=\{2,4,6,8,10,14,26,28,34\}$, $B_{\rm in}$ the number of **true** two-square sources in $J$, and $U$ the number of actual targets in $I$ using any allowed source. Fix an integer $x\ge34$.

For all $33\le H\le90$,

$$
U\ge\lceil35 B_{\rm in}/13\rceil.
$$

This uniform coefficient is sharp: #180 certifies an actual window at $H=73$ with 13 inner sources and 35 targets, including the boundary sources. For $H=91$ the program below certifies, without any upper bound on $x$, the only way a strictly smaller ratio can occur. It does **not** prove that the smaller ratio is attained.

## Small finite arithmetic proof

All shifts are even, so treat the two disjoint parity outputs separately. An even norm $2r$ has $r$ also a norm. Its allowed normalized residues modulo 64 are generated from sums of two squares, and residues 3 and 6 modulo 9 are forbidden. For $H\le90$, $J$ contains at most 58 integers, so the possible even-source half-interval embeds in 29 consecutive positions. Enumerate the CRT phases mod 576, and for each of the distinct allowed masks test every nonempty subset using **ordinary integer** images with shifts $S/2$ (no wraparound). The smallest ratio in these finite models is $35/13$.

An odd norm is 1 mod 4 and avoids 3 and 6 mod 9. There are at most 15 candidate positions in its mod-4 progression. All nine starts mod 9 are tested. For any actual subset the odd target count is at least $7/2$ times its size. At both parities, every shift of an inner source lies in $I$ by definition, and outer sources cannot remove targets. Thus the bound is true for the actual window.

## Length 91

A strictly smaller ratio requires 30 available consecutive half-positions, so $x=2t+1$. Exhausting the one-longer even masks leaves exactly one subset
$$
A=\{0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29\}
$$
in normalized offset coordinates. Its 16 sources have 43 images. All residues in $t+A$ can be allowed mod 576 only for $t\equiv0\bmod576$. Likewise an odd valuation at 7 is forbidden, yielding $t\equiv0\bmod49$ and hence $28224\mid t$. The even deficit in $13U-35B_{\rm in}$ is only 1. Any odd inner source repairs it by the odd model, and any extra target repairs it as well. Thus a failure must have exactly 16 inner sources, no other target beyond the 43 existing even ones, and the three exact half-target holes $41,44,45$.

The criterion is now finite and exact for a proposed $t$: verify that all $t+A$ are norms; for each of the three missing half-targets $h$, all $t+h-s$ with $s\in S/2$ must be nonnorms; and all possible odd source offsets that are 1 mod 4 in the full hull must be nonnorms. The script prints these two negative lists, including every boundary source capable of reaching a missing target. Necessity is evident from the nine-shift predecessor rule. For sufficiency, the witnesses give the 16 named inner sources and 43 targets; all missing targets are excluded; the same finite masks prevent a 17th even inner source, and no odd inner source can remain because it would produce targets. Proof of existence or impossibility for such a $t$ remains open here.

Run `python3 short_bound.py` and `python3 h91_gate.py` (standard library only). The code's local masks are necessary conditions, not declarations of true norms.
