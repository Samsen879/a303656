**No ninth uniform norm is possible in a branched class with genuinely new torus poles.** The class consists of degree-two rational maps with two distinct rational poles and opposite nonzero rational branch values, with a rational hit at the original half-power parameter. The result covers every shift in \([0,44]\). For shifts \(9\) and \(19\), the obstruction also works when the opposite branch values are irrational.

### The cover and its literal hit

Write \(\beta=9+4\sqrt5\), \(m=R+Mk\), and
\[
y+w\sqrt5=\beta^{m/2},\qquad H_k=\frac{w}{y+1}.
\]
The base function is
\[
F(s)=500Z(s)^4+180Z(s)^2,\qquad
Z(s)=\frac{4s(1+5s^2)}{5(1-5s^2)^2}.
\]
Thus \(F(H_k)\) is the original integer \(t\). The hit condition below is \(s=\pm H_k\) for some \(k\ge0\).

Sending the two rational poles to \(0,\infty\) puts the cover in the form
\[
s=\phi_\kappa(x)=x+\frac{\kappa}{4x},\qquad \kappa\in\mathbb Q^\times.
\]
The opposite branch values are \(\pm\sqrt\kappa\), so the rational-branch class is exactly \(\kappa=a^2\), \(a\in\mathbb Q^\times\). For a genuine positive control, take \(a=3H_k/5\) and \(x=9H_k/10\). This is an unramified rational hit. Each of the old torus boundary values \(s=\pm1/\sqrt5\) has two distinct preimages because \(a^2\ne1/5\). The pulled-back torus coordinate therefore has two zeros and two poles. The eight identities pull back, and at the hit their coordinates and all 47 negatives are those of the unchanged integer target.

### The local obstruction

The fiber at \(s\) is governed by \(\Delta(s)=s^2-\kappa\). Fix an inert prime \(p\equiv3\bmod4\) at which the literal half-parameter is integral, and a unit \(s_0\) with \(v_p(F(s_0)+o)=1\). If \(\Delta(s_0)\) is a nonzero square in \(\mathbb Q_p\), this fiber supplies a valuation-one obstruction to a rational-function norm. Squarehood and the valuation persist on a neighborhood, so a specialization can avoid the finitely many poles of proposed coordinates.

This gives three necessary conditions.

- If \(v_p(\kappa)<0\), the hit forces \(-\kappa\) to be a square in \(\mathbb Q_p\). Then \(s_0^2-\kappa\) is square too, giving the obstruction.
- If \(v_p(\kappa)>0\), \(s_0^2-\kappa\) is a square because \(s_0\) is a unit.
- Consequently \(\kappa\) must be a unit. The hit requires \(H_k^2-\kappa\bmod p\) to be square or zero, and every witness requires \(s_0^2-\kappa\bmod p\) to be nonsquare or zero.

The replay certifies **28 missing shifts at the literal targets themselves**, including ten extra valuation-one obstructions beyond the integer-shift requirements and the two existing controls. A rational norm formula would specialize at the rational hit. A pole there cannot cancel in a sum of two real squares.

Eight of the nine remaining shifts have a unit witness at a prime where \(H_k\equiv0\bmod p\) for every \(k\). The unit condition then requires \(\kappa\bmod p\) to be nonsquare, excluding \(\kappa=a^2\). The full character test at \(p=83\) eliminates the last shift, \(19\), for arbitrary \(\kappa\). It also eliminates \(9\) at \(p=31\) for arbitrary \(\kappa\). The exact surviving shifts for the rational-branch class are
\[
0,4,5,16,17,18,26,29.
\]
The proof applies to hits at \(\pm H_k\). It leaves covers hitting only the reciprocal half-parameter, covers with other branch configurations, and isolated extra representations open.


### Replay

Run `python opposite_branch.py`. The conclusion concerns the stated degree-two branched class and sign choices of the literal half-parameter, not all rational maps or isolated extra norms.
