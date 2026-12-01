# Native D=13: exact moving-minus quotient counts

The 38-residue \(Q=5301533\) filter now has an exact count over all **32 minus-endpoint anchor cases** in the authenticated 168-factor minus stock. It also gives a **558,056-entry table** that counts the compatible moving-minus classes for any specified colliding plus endpoint, including the original orientation and modulo-64 head.

Two actual colliding-plus points pass ordinary height, the exact \(Q\) row, both signed Gaussian identities, both heads, and all 42 inert tests. They establish a limit to the veto.

| \(v_3(d)\) | \(v_3(a)\) | \(U\bmod 2^{32}\) | \(U\bmod Q\) | \(U\bmod P\), \(P=956353\) |
|---:|---:|---:|---:|---:|
| 0 | 17 | `2248739291` | 1 | 307867 |
| 22610 | 8 | `1555109659` | 1 | 120886 |

The exact marked-row set is `{5301533}` at each point. The two pinned minus traces \(4011147\) and \(1241798\) still veto the entire colliding-plus family.

### What the counts cover

**Fixed minus endpoint.** The exact number of labelled core–endpoint cases passing the 38-residue test is
\[
257449892046993635891550370922171398194486567802
\]
out of \(32\cdot3\cdot2^{167}\), about \(1.43355\times10^{-5}\). This count precedes orientation, the modulo-64 head, and height. Since \(38\mid22610\), each core gives the same trace at both minus endpoints. Since \(22610\equiv2\pmod4\), at most one of those endpoints can pass the modulo-64 head. Thus **half the displayed count** is an exact upper bound after that head.

**Fixed colliding plus endpoint.** Put \(M=169a^2+b^2\bmod Q\) and \(\xi=\log_4 M\). Give \(\xi\) the sign \(\sigma=+1\) when \(Q\mid b\) and \(\sigma=-1\) when \(Q\mid a\). Let \(\eta=\log_2(a/13\bmod13)\) and let \(\omega\) be the log of the odd part of \(a\) modulo 16 up to sign, with generator 3. The three invariants of the common phase are
\[
\left(\sigma\xi\bmod69757,\quad \eta\bmod4,\quad
\sigma\xi-\omega\bmod2\right).
\]
Their kernel has size 228, exactly the order of the phase generator. Therefore each match gives one minus phase modulo 228. For fixed \(d\), query the table with each nonzero target \(M=26s-(169d^2+(S/d)^2)\pmod Q\), \(s=\pm1\), with the required orientation and dyadic head. The two controls above yield these exact all-stock counts:

```text
v3(d) =     0   32181236505874204486443796365273475542572310827
v3(d) = 22610   32181236505874204486443796365271930307003424612
```

These count modular classes before height and prime-square tests. Each class contains 99 or 100 literal middle exponents. The quotient criterion applies to arbitrary native minus cores. The numerical counts use the authenticated stock and its capacities. The unrestricted two-axis problem remains open.


## Replay

From this directory run `python3 -I -B replay.py .` with Python 3.10+. The four inputs are SHA-256 pinned by the verifier. The packed histogram root replay uses approximately 60 MB per largest row before intermediates. The two controls are genuine points passing the listed conditions and exactly one marked row, not new native seven-row witnesses. The script's introductory output also reruns the two separately known seven-row witnesses as fixture checks; they are not new to this result. The unrestricted moving-minus/moving-plus problem and the joint P row remain open.
