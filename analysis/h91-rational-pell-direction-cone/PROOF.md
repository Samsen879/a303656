# Rational-Pell direction exclusion for bounded H91 norms

For the original frozen oriented chart write the true norm as X^2-11Y^2=A^2+44 with A=50Z^2+9 and positive embeddings. Take any primitive integers (a,b,c) with a,c>0 and a^2-11b^2=c^2. Define Delta=aX-11bY-cA and T=aY-bX. The transformation preserves the norm up to c^2 and positive embeddings, so the transformed first coordinate is at least c*sqrt(A^2+44), hence Delta is a positive integer. Expanding gives 11*T^2=Delta*(2*c*A+Delta)-44*c^2.

If the known coordinate class forces smallest positive offset r, replace Delta by r to get a necessary lower bound on T^2. Even without a coordinate class, if A>=44*c there is no candidate with T^2<c*A/11. For a fixed band |T|<=U, it suffices to test positive Delta through floor((44*c^2+11*U^2)/(2*c*A)), then test the exact square and invert the linear transformation while retaining original integrality, sign and height. This treats arbitrary additional square content by restoring it to the full X,Y first.

In the native frozen linked branch of [#3221](https://github.com/Samsen879/a303656/commit/8254f8f1cc01e7aecf7504d8499ed2068f0294b5), p=20278919 is inert and the full X,Y have forced p-content. A primitive rational direction must have p not dividing c, so Delta=-c*A modulo p. The exact native A residue is 16912335 and -11*A is nonsquare there, so 11*c*Delta is nonsquare at p. This prevents a square-leading-term shortcut for the surviving offset equations.

For the two literal frozen depth-2 and depth-4 controls with the same q=2017 lower Pell read, take (a,b,c)=(6,1,5) and restore the signed factor tau=63496+19137*sqrt(11) of norm 1621*q. Exact CRT after inserting 5*C*p^h into X,Y gives the least positive offsets recorded in check.py. The thin excluded cone is not empty of height-compatible integers: the rational center with X=6A/5,Y=A/5 has T=0. In preimage coordinates of 5*C*p^h*tau, a box of half-width floor(sqrt(A)/(4*5*C*p^h*221795)) has T^2<=A/16 and, for all large A at each fixed depth, A<X<10A. Keeping any verified fixed coordinate residue class still leaves a growing number of points in this box. They are not true norms, by the exact inequality above.

A full bounded positive control at Z=404641512 is nonfrozen. Its actual composite norm root and reconstructed R,D satisfy the true norm and lie outside the exclusion. The two native controls are only finite residues; no complete frozen cofactor root is claimed.

Use python3 -I -B check.py. The earlier short control source is an exact copy of #3221's published check.py.
