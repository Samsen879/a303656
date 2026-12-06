**Four of the eleven \(X=3\) ninth-layer subfibres have no tenth-layer lifts.** A uniform original row-30 carry excludes all their ninth-layer roots. A different subfibre, \((s,r,y)=(0,6,2)\), contains a verified full original-coordinate root modulo \(11^{10}\).

### Exact scope

This uses the frozen index-1, twist-one, \(x_2=1\) rank-one chart with \(X=3\) and the literal unreduced \(10X+28\) section. Here \(y\) is the eighth-layer quadratic’s derivative in the preceding replay. Set \(p=11\).

| Subfibre \((s,r,y)\) | Original row-30 carry \(F_{30}/p^9\bmod p\) | Tenth-layer result |
|---|---:|---|
| \((6,2,8)\) | \(10\) | Zero roots |
| \((8,0,5)\) | \(8\) | Zero roots |
| \((8,5,8)\) | \(7\) | Zero roots |
| \((9,5,0)\) | \(8\) | Zero roots |
| \((0,6,2)\) | \(0\) | One full root verified. Total open. |

Row 30 vanishes throughout the earlier sections of the other six subfibres, \((0,2,0),(5,4,1),(6,0,4),(6,8,2),(7,10,0),(9,7,0)\). Their full tenth-layer status remains open.

### Why the veto covers a whole subfibre

The **420 weighted Newton nodes** recover original row 30 modulo \(p^{10}\), with weights \((1,2,2,2,2,2)\) in \((s,v)\). The recovered coefficients are divisible by \(p^7\), and the raw values match the ninth-layer evaluator at these nodes.

Write \(v=v_0+pw+p^2z+\cdots\) in the predecessor’s chart. For \(A=F_{30}/p^7\), the expansion modulo \(p^3\) retains the first derivative on \(z\) and the second-order term on \(w\). At every literal first digit \(v_0\) under consideration, the replay verifies that \(DA\bmod p\) annihilates all three free tangent directions \(T,R,E\). Thus any free change in \(z\), including the ninth-layer row-28 tangent correction, preserves the carry. Later digits vanish at this precision.

At fixed \((s,r,y,j)\), the head-solved \(w\)-section is affine in its two free digits \(l,m\). The next two head pivots give a \(z\)-section of degree at most two in \(l,m\). The divided row-30 carry therefore has degree at most two in \(l,m\). Six Newton nodes certify its constant value for each physical \(j\). This covers the entire subfibre, including the zero-derivative case.

### Original controls and replay

The new tenth-layer root has literal section `v=(1354486,2169579,17,0,1346024)` and original free coordinates `(163894306,262523668,2736,33,162869025)`. The replay evaluates all 33 original equations at it. It also constructs ninth-layer roots in the vetoed simple case \((6,2,8)\) and zero-derivative case \((9,5,0)\), then verifies that both full original next-digit systems are inconsistent.

Run `python3 -B x3rankone10.py x3rankone9.py rankone8.py rankone7.py rankone56.py seed.py FROZEN_DIR` with `verify.py` from [#617](https://github.com/Samsen879/a303656/pull/617/files), [#608](https://github.com/Samsen879/a303656/pull/608/files), [#605](https://github.com/Samsen879/a303656/pull/605/files), [#602](https://github.com/Samsen879/a303656/pull/602/files), and [#598](https://github.com/Samsen879/a303656/pull/598/files) respectively, plus the four frozen inputs listed in #598. Use this PR's `replay.py` as `x3rankone10.py`. I ran the incremental check against the frozen local files. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
