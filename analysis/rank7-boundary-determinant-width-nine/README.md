**The literal rank‑7 \(C\) has no shared target prime between two inequivalent coordinate sum/difference lines in any nonbacktracking window of at most nine reflections.** This holds at every location and for every primitive three-square witness of \(C\). The new step is a boundary-only determinant check. At depth nine it reduced 78,254,847 full line pairs to 12,090,790 boundary comparisons. I also verified a control whose first possible collision width is exactly three.

This result concerns **shared prime support**. It leaves individual line hits and the ordinary two-square status of \(C\) unresolved. **\(C\) remains UNKNOWN.**

### Boundary-only check

Pull the two even coordinates at each vertex back to the start of the window, clearing denominators by a power of \(3\). Each sum/difference line has a record of the two vertices used to form it. Divide out its integer content and identify proportional lines.

For two inequivalent lines with primitive covectors \(a,b\), use
\[
\Delta(a,b)=\|a\times b\|^2.
\]
Writing \(a\times b=d\,n\) with \(n\) primitive, the previous bound gives \(\gcd(C,a\cdot v,b\cdot v)\mid d\|n\|^2\). This integer has the same prime support as \(\Delta\), so the verifier can check \(\gcd(C,\Delta)=1\) directly. It checks removed contents separately.

After all shorter windows pass, a new pair must use **both endpoints between its two line records**. Otherwise its records fit in a shorter prefix or suffix. Rebasing a suffix uses an orthogonal matrix integral and invertible at every \(p\mid C\), since the denominators are powers of \(3\). This preserves the prime-support check, including the test for removed contents. Consequently only two kinds of pairs are needed:

- A line using the first vertex paired with a line using the last.
- A line using both endpoints paired with any line.

For a fixed word of length \(r\), there are \(O(r)\) lines incident to each endpoint and at most eight lines directly joining both endpoints. This leaves \(O(r^2)\) comparisons per word, versus \(O(r^4)\) for all pairs. Sign changes normalize the first normal, and swapping the even axes and reversing the word remove further duplicates. The verifier includes every nonbacktracking normal word up to those symmetries, regardless of whether that word occurs on a particular integer witness.

| Width | Canonical words | Boundary comparisons | Full line pairs |
|---:|---:|---:|---:|
| 7 | 196 | 839,202 | 3,405,151 |
| 8 | 574 | 3,236,288 | 16,786,105 |
| 9 | 1,681 | 12,090,790 | 78,254,847 |

The depth-nine check found 7,832,705 distinct nonzero determinants in its boundary comparisons. Every one was coprime to \(C\).

### Controls

- **A genuine width-three collision.** On \(v=(37233,83728,86384)\), take normal word \((1,1,1),(1,1,-1),(1,1,1)\). All three reflections are integral. The lines \(a=(0,1,1)\) and \(b=(1,-26,-5)\) have \(\Delta=443\) and evaluate to \(170112,-2571615\), both divisible by \(443\). The target \(D=15858869729\) has \(D\bmod443^2=184288=443\cdot416\). Thus the common saturated block is \(443\), an exact ordinary two-square negative certificate. The full width-two check passes for this same \(D\).
- **A single-line hit despite the pair exclusion.** For \(v=(9,4,1360)\), \(D=1849697=311^2+1324^2\). The nonzero line \(y-z\) has saturated block \(113\), yet the full width-two pair exclusion passes. This is a true norm control.

### Standalone replay

Run `python3 -u -I -S -B verify.py`.

The last literal receipt is `9 1681 12090790 78254847 7832705`. No width beyond nine was certified.