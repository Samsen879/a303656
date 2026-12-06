# Separate the dual kernel from the covering square class

Let C/K be a smooth projective geometrically integral genus-one curve, char K≠2. Two separable degree-two maps from C to genus-zero curves, with K-rational fiber divisor classes D₁,D₂, have involutions ι₁,ι₂. In Abel–Jacobi coordinates over an algebraic closure, ιᵢ(P)=Dᵢ−P because P+ιᵢ(P) is a fiber. Thus ι₁ι₂ is translation by T=[D₁−D₂]∈Jac(C)(K), independently of the chosen origin.

If div(f)=2(D₁−D₂) and T≠0, K(C)(√f) gives a geometrically connected unramified double cover. The pulled-back half divisor becomes principal, so the kernel of pullback on Jacobians is exactly {0,T} (pullback is the degree-two dual of the induced map on Jacobians). Certifying a proposed pushout for a specified isogeny ψ therefore requires comparing T with ker(dual ψ) on Jac(C), not the kernel on the other curve. Certifying a specified cover π additionally requires that π*f is a square in its function field. The dual kernel alone cannot detect a constant twist. See [Tom Fisher, Higher descents on an elliptic curve with a rational 2-torsion point, §3](https://arxiv.org/abs/1509.03234).

## Worked number-field countercontrols

Take K=Q(√−11), E:y²=x(x−1)(x+8), and T_e=(e,0) for e∈{0,1,−8}. The x-map has involution −1 and pole fiber 2O. The functions f_e=y/(x−e) have simple poles at O and T_e. Put B_e=∏_(r≠e)(e−r). In the coordinates X=x−e, the formula X↦B_e/X, y↦B_e y/X² is a nontrivial involution preserving both the curve and f_e, so it is the covering involution. Its product with −1 translates by T_e. The half divisor of x−e is T_e−O.

The three candidate extensions use models v²=∏_(r≠e)(u²+e−r) with map x=e+u², y=uv. Specify the e=0 cover. At (4,12), the values x, x−1 and x+8 are 4,3,12, which are all squares at both split places above 23. The wrong-kernel candidate x−1 moreover has even divisor, but its pullback is u²−1. Over the algebraic closure base field, in the quadratic extension with radicand (u²−1)(u²+8), this element is not a square: in the rational base function field neither u²−1 nor its quotient by the radicand, 1/(u²+8), is a square (simple zeros or poles). The base-element square criterion follows by expanding (a+b√d)²: ab=0.

The same-kernel candidate 3x pulls back to 3u² and still fails. The number 3 is not a square in K (compare coefficients in (a+b√−11)²=3), and the function field of the geometrically integral cover does not add algebraic constants. Thus one control detects the wrong dual kernel, and the other detects the wrong constant twist despite the correct kernel.

Run `python3 -I -B verify.py` with SymPy for exact rational-function identities and residue controls. This draft is a general certificate-checking tool, not an H91 witness search or a new claim about the rank or Sha of the original H91 curve.
