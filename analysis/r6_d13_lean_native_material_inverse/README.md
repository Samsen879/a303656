# D=13: exact inverse for an unsigned material value

**An unsigned D=13 material value determines at most one positive ordered product allocation \((ad,st)\).** The inverse uses two exact integer square-root tests and requires no factorization. Lean 4.28.0 Std checked the inverse, the uniqueness guard, and the stronger nonunit condition forced by the original coordinate phase.

Set \(H=AS\), \(N=M-(13B)^2\), and \(\Delta=169ad-st\). Compute the nonnegative exact roots
\[
r=\sqrt N,\qquad T=\sqrt{N+676H}.
\]
If either root fails, there is no allocation. Otherwise set \(R=(T+r)/2\) and \(L=(T-r)/2\). Try \((X,Y)=(R,L)\) and \((L,R)\), accepting a pair when \(169\mid X\). It gives \((ad,st,\Delta)=(X/169,Y,X-Y)\). Both orientations would force \(169\mid H\). The native constants give \(H\equiv130\pmod{169}\), so at most one survives. For the convention \(I=2(st-169ad)\), use \(I=-2\Delta\).

The original coordinate phase gives \(s\equiv8t\pmod{13}\). With \(v_{13}(A)=1\) and \(v_{13}(S)=0\), Lean proves the stronger necessary test \(v_{13}(X)=3,\ v_{13}(Y)=0\). This can reject a supplied material value before distributing its product over the individual axes.

The exact integer replay recovered signs \(+,-,+\) for #2339 tags `1694572635`, `337744603` and the separate #2242 stock `3368738971`. Moving one factor of 13 from \(a\) to \(s\) passes the unsigned inverse and fails the native shell. Moving a factor of 27 across both axes preserves the material value, signed determinant, and integral Gaussian outputs while failing ordinary height. Thus the inverse recovers the products. The axis allocation and its height still require checks. The generic guard is necessary for a uniform uniqueness claim. With \(H=338\) and \(r=169\), both \((1,338)\) and \((2,169)\) occur with opposite signs.


Run the official Lean 4.28.0 kernel on D13MaterialSign.lean, then `python3 verify_inversion.py`. The independent root replay reconstructs the three exact native inputs, the two nonunit/height controls, and the genuine double-orientation comparison. This is uniqueness of positive ordered products, not uniqueness of their individual factor allocations.