# Two literal D=1 representations in Lean

Lean 4.28.0 checked both Gaussian norm identities for the literal \(D=1\) target \(N=25+U^2\). With the original construction’s \(a,b,d,e\) and \(R=(b^2+d^2-a^2-e^2)/2\), `LiteralGeometry.both_representations` proves
\[
\begin{aligned}
N &= R^2+(be-ad)^2+3^{184756}+5^2,\\
N &= R^2+(be+ad)^2+3^{45220}+5^2.
\end{aligned}
\]
The theorem uses natural-number coordinates obtained by taking absolute values. The underlying reusable lemma works over signed integers.

The fresh `Std`-only replay checked that \(R\) is integral and reused the existing head and height checks, including \(U\equiv27\pmod{64}\), \(U\equiv2\pmod3\), and \(H<N\le2H\) for \(H=25+3^{184756}\). Lean verified that \(be-ad<0\) and rejected using that coordinate with \(c=45220\) at the same target. The original Python replay independently confirmed both identities. The representation theorem reports `propext`, `Classical.choice`, and `Quot.sound`. The numerical parity, sign, head, and height checks report no axiom dependencies.

This proves two representations for the fixed target. The 42 inert-residue checks were replayed in Python. No GitHub writes were made.


Copy the files in this directory beside the [pinned prior literal replay](https://github.com/Samsen879/a303656/tree/b903914f5120be4b8b58143d221d12e69020d4ed/analysis/native-d1-literal-u-independence-lean) and run `sh replay-geometry.sh` with Lean 4.28.0 or `python3 -B geometry_check.py` for the independent signed-coordinate replay. The latter also tests every inert residue. This draft does not claim the inert checks are already Lean-formalized, nor that the conjecture is solved.
