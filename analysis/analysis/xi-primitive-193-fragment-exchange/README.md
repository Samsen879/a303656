# Isolate primitive slope prime 193 and join exact fragment exchanges

Actual prime 193 appears in complementary plus slope, distinct from fixed Xi residual. Complete one-delete/one-add menu on both axes, both 3-exponents and both norm-13 orientations yields 1377×137 bounded choices and exactly the accepted five-row witness. No sixth. Full root replay passed.

I isolated **\(193\) as a genuine primitive prime in the complementary plus-side slope factor**, using only gcds of literal cyclotomic fragments. I then checked a complete fragment-exchange family around the accepted slope. It allows one deletion and one addition on **each** axis, both \(3\)-exponents free, and both norm-\(13\) orientations.

After the exact height bounds, there were **1,377 left choices and 137 right choices**. An additive CRT join for both heads and the five base rows left just one pair. Its complete \(p^2\) reads and integer coordinates reproduce the accepted target \(U\bmod2^{32}=174009051\). **No sixth row occurs in this exchange family.** The prime \(193\) is in the slope reservoir; it is not a claimed factor of a fixed-\(\Xi\) residual.

### What the calculation covers

Let \(A=(b^2-c^2)/2,\ S=(b^2+c^2)/2\) at the original exponents. For each axis, intersect every literal cyclotomic word with the accepted prime-to-\(3\) factor and with its complement. Keep those whole fragments. Also gcd-refine them into pairwise coprime blocks, and allow every power of one refined block that divides the relevant reservoir. The exchange family takes one deletion and one addition from these menus, with \(1\) allowed, then tries every possible \(3\)-power on each axis.

The refinement isolates \(193\) without factoring a large word. The outside fragment from \(\Phi_{16}(3)\) is \(3281=17\cdot193\), and its gcd with the outside fragment from \(\Phi_{272}(3)\) is \(17\). The replay verifies \(v_{193}(S/b_0)=1\) and \(3^8\equiv-1\bmod193\), so the order is exactly \(16\).

For a norm-\(13\) direction, let the two slope factors be \(a\mid A,\ d\mid S\), with \(s=A/a,\ t=S/d\). The actual coordinate formula gives
\[
 26U=\underbrace{169a^2+s^2}_{\text{left}}
       +\underbrace{169d^2+t^2}_{\text{right}}.
\]
This separates the two axes. Positivity gives exact individual height bounds before joining, and the heads and five base rows give 32 allowed residues for the sum. Hashing the left terms therefore covers the complete exchange family without testing its Cartesian product as full-size integer targets.

The sole survivor was also replayed with a **shared integer coordinate**. For its reduced slope \(m/n=d/a\), set \(p=nS/m,\ q=mA/n\). The replay constructs the integer \(w\) and verifies the two original remainders as \(w^2+(p-q)^2\) and \(w^2+(p+q)^2\), independently of the original norm-\(13\) coordinates.

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
isolated primitive prime 193
pools (34, 40, 64, 1355)
pools (8, 15, 18, 120)
height term boxes 1377 137
shared coordinate bits 146416 146412 146416
CRT-to-coordinates stages [1, 1, 1, 1, 1, 0]
verified five-or-more [(True, True, -2, 174009051, (73, 1181, 29, 5501, 53))]
```
