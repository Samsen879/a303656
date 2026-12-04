# Frobenius and primitive marked orders on the original return orbit

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(j\ge0\), and \(n_j=70u_j^2+4\).
Use \(s=\sqrt{15},t=\sqrt{-33},r=st/3\), \(F=\mathbb Q(r)\),
\(\lambda=4+s,\ \beta=(-4+t)/7,\ \eta_\pm=\beta^{\pm1}/\lambda\).
A shift-10 witness is a prime \(p\equiv3\bmod4\) with a finite
odd valuation of \(R_{10}(j)=n_j-10\). We work at such primes
away from \(2,3,5,7,11\). These are the good primes of this proof.

For odd \(m=2d+1>0\), the marked integral elements are
\(U_m^\pm=7^d\eta_\pm^{-d}(\eta_\pm^m-1)/(\eta_\pm-1)\).
For the plus mark they are \(U_1=1,\ U_3=-25-6r\),
\(U_{m+2}=(-32-6r)U_m-49U_{m-2}\); conjugate for the minus
mark. Say a prime ideal is primitive for \(U_m\) if it divides
\(U_m\) and none of the earlier positive odd \(U_d\) of the
same mark. At a prime of the biquadratic field over a good
rational prime, \(\eta_\pm-1\) is a unit: equality \(\eta_\pm=1\)
in the residue field would give \(7(\lambda+\lambda^{-1})+8=64=0\).
So ideal primitivity at an odd label \(m\) is equivalent to
the corresponding residue order being exactly \(m\). This
description also holds after extending the prime of \(F\).
Conjugating the prime in \(F\) exchanges the two marks.

## 1. Frobenius forces missing torsion

The actual shift-10 equation is
\[
 R_{10}(j)=8+7(Y+Y^{-1}),\qquad
 Y=\lambda^{2j+1},\qquad
 p\mid R_{10}(j)\iff\lambda^{2j}=\eta_+\ \text{or }\eta_- .
\]
In fact \(5u_j+s v_j=\lambda^j(5+s)\) and \((5+s)^2=10\lambda\).
Write \(\chi_d=(d/p)\). The two roots \(\beta,\beta^{-1}\)
are distinct at a good prime. Frobenius acts on \(\lambda,\beta\)
by exponents \(\chi_{15}\) and \(\chi_{-33}\). Equality of
\(Y\) with either root forces these exponents to agree, since
otherwise Frobenius would equate \(\beta\) with its inverse.
Equivalently \(p\) splits in \(F\). Write the common sign
\(\epsilon\). Both units then lie in the same cyclic group \(G\):
\(\mathbb F_p^*\) if \(\epsilon=1\), or the norm-one group in
\(\mathbb F_{p^2}^*\) if \(\epsilon=-1\). In either case put
\(N=|G|=p-\epsilon\).

For \(x\in G\setminus\{-1\}\), \(x\) is a square in \(G\) if
and only if \(x+x^{-1}+2\) is a square in \(\mathbb F_p\).
In one direction take a square root \(y\in G\) and use
\((y+y^{-1})^2\). For the converse, with \(a^2=x+x^{-1}+2\),
take \(y=(x+1)/a\). In the nonsplit case \(y^p=y^{-1}\).
Apply this to \(\lambda,\beta\), whose trace-plus-two values
are \(10,6/7\). Thus the square character of either \(\eta\)
in \(G\) is \(\chi_{105}=\chi_{15}\chi_7\). It is \(+1\)
at an actual orbit hit, since \(\lambda^{2j}\) is a square.
It is also \(+1\) for an odd-order marked hit at any split
prime of \(F\), without any orbit assumption.

The resulting implications for good \(p\equiv3\bmod4\) are
\[
 \chi_7=\epsilon,\qquad 7\nmid N,\qquad 15\nmid N,
 \qquad 33\mid N\ \Longrightarrow\ \epsilon=-1,\ \chi_5=-1 .
\]
For the 7 condition, if \(7\mid N\) then quadratic reciprocity
gives \(\chi_7=-(p/7)=-(\epsilon/7)=-\epsilon\).
For the 15 condition, \(3\mid N\) gives
\(\chi_3=-(p/3)=-\epsilon\), so \(\chi_5=-1\) because
\(\chi_3\chi_5=\epsilon\). In particular \(5\nmid N\), since
\(p\equiv\pm1\bmod5\) would be a square modulo 5.
If also \(11\mid N\), then \(\chi_{11}=-\epsilon\) by
reciprocity, whereas \(\chi_{-33}=\chi_{15}\) gives
\(\chi_{11}=-\chi_5=1\). This forces \(\epsilon=-1\).

Consequently every good inert marked primitive prime at an
odd label divisible by 7 or 15 must be inert in \(F\). It
cannot serve on any original index, hence on any full-return
or locked progression. This infinite exclusion uses no prime
existence assertion. The same torsion restrictions apply to
the orbit order \(h=\operatorname{ord}(\lambda^2)\), even
when the marked order is smaller.

## 2. Compulsory gap of primary orders on a clock

Fix any nonnegative progression \(j\equiv e\bmod D\) and
suppose the plus mark hits the scalar orbit there. The
identity \(\eta_+\eta_-=\lambda^{-2}\) gives
\(\eta_-=\lambda^{-2(j+1)}\) at that same residue place.
Let \(m_\pm\) be both residue orders. For each prime \(\ell\),
put \(H=v_\ell(h)\) and \(z_\pm=v_\ell(m_\pm)\). Then
\[
 (z_+,z_-) = \bigl(\max(0,H-v_\ell(j)),\
                   \max(0,H-v_\ell(j+1))\bigr).
\]
Use \(v_\ell(0)=+\infty\). If the other mark hits, exchange
the labels in the identity. In particular \(h=\operatorname{lcm}
(m_+,m_-)\) whenever either mark hits the scalar orbit.

When \(\ell^\alpha\mid D,\ e\equiv0\bmod\ell^\alpha\) and the
selected mark has \(z>0\), the opposite mark must have
\[
 z_{\rm opp}=H\ge z+\alpha .
\]
This applies to \(\ell^\alpha\) in the full matrix return
order, \(k=\operatorname{ord}_M(T)\), and to any additional
zero address from a lock. Equal positive primary orders
at this \(\ell\) exclude both marks. If instead \(\ell\mid D\)
and neither \(e\) nor \(e+1\) is divisible by \(\ell\), both
marked exponents must equal \(H\). Thus distinct exponents
at this prime exclude both marks from the locked progression.
These are necessary order tests; a surviving nonzero address
or odd valuation still requires its own check.

For the original two-lock progression use \(j=0\bmod k\),
\(j=56\bmod106\), \(j=48645\bmod48921\), together with
\(j=0\bmod211,97843\) for the depth-one digits. Here
\(48921=3\cdot23\cdot709\), \(48645=3\cdot23\cdot705\).
The 23 address is zero and gives the first test.
The residues at 53 and 709 have \(e,e+1\) both units and
give the second test. The powers of 3 in the full return
give the first test at their full depth. The rules concern
these literal locks, rather than every possible witness to
shifts 2 and 6.

## 3. An attained bound for label 99 and the adjoined 27

More generally, let a marked order \(m\) be a multiple of
33 and occur at a full return \(T^j=I\bmod M\). If
\(\alpha=v_3(k)\), the preceding primary inequality gives
\(3^\alpha m\mid h\) (use \(m\mid h\) when \(\alpha=0\)).
Now \(33\mid N\) forces \(N=p+1\) and \(4\mid p+1\).
For odd \(m\) it follows that
\[
             4\cdot3^\alpha m \mid p+1 .
\]
For \(m=99,\alpha=1\) the lower bound \(p\ge1187\) is attained
by the genuine shift-10 depth-one prime on the locked return.
At 1187 the two marked orders are 99 and 27 and
\(v_3(h)=3\), so only the order-99 mark meets the gap one.
The lift gives the actual original witness independently.

On \(M=2^a29^b47^c27^d\) with \(a,d\ge0,\ b,c\ge2\),
the order is
\[
 k=2^{\max(4,a-2)}3^{\max(1,3d-1)}5\,29^{b-1}47^{c-1}.
\]
The base orders at \(29^2,47^2\) are \(870,2256\) and the
next lifts are nontrivial. The standard binomial matrix
lift then gives each extra prime factor. At 2 the depth of
\(T^4-I\) is 4 and squaring raises the depth by one, since
\(v_2(A-I)\ge2\) implies \(v_2(A^2-I)=1+v_2(A-I)\).
At 3 the full order modulo 3 is 3 and \(T^3-I\) has depth 2.
The displayed order follows by taking the least common multiple.
Both old locks remain compatible for every \(d\) by CRT:
the extra factors are powers of 3 and the shift-6 address
is already zero modulo 3. The modulo-\(p^2\) digits
\(92\cdot211\) and \(47538\cdot97843\) stay fixed.
At \(d=1\), for **every** candidate of marked order 99,
\(p+1\) must be a positive multiple of 3564.
The first possibility \(3563=7\cdot509\) is composite,
so \(p\ge7127\). No existence at the new lower bound is
asserted. At every \(d\ge1\), neither mark at 1187 can
meet the gap \(\alpha\ge2\). At 1187 this is a phase
obstruction at depth one modulo \(p\) itself.

Among good split primes of \(F\) the Frobenius restrictions
are not sufficient for scalar membership. For a fixed older
trace control \(p=12774719\), choose the roots
\(s=5088135,\ t=4301754\) in \(\mathbb F_p\). Then
\(\lambda=5088139,\ \eta_+=551808\), with \(\eta_+\) of exact
order 17. The elementary Frobenius conditions above all pass.
But \(\lambda^{375727}=1\) and \(17\nmid375727\).
The primitive marked ideal at 17 therefore never gives an
original root. The opposite branch cannot be in the scalar
orbit either, since their product belongs to it. Raising
the precision cannot repair this miss modulo \(p\).

## Replay and scope

Run python3 -I -B -O replay.py. The tests use only integer
arithmetic and a fixed complete character table modulo
4620, not a prime panel. The exact common return uses
\(M=3804710912\), \(j=19957768089026388943065600\) with original
depth-one units \(92,47538,236\) at \(211,97843,1187\).
The general exclusion is at the scalar root level. At
adjoined powers of 27, witnesses of other marked orders
remain open, and no statement on the whole original menu
is made.

Source pin: JR3_marked_trace_ideals_1187.zip,
SHA-256 419b4ead3f4b6c869e6e752aae495eea8af42ea1730e21188a4c5777b0fedc83.
For standard finite-field and Frobenius facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Earlier marked ideal proof: [#3640](https://github.com/Samsen879/a303656/blob/691faedfc177d95e339cf2b1ee6ef0a825a192b7/analysis/jr3-marked-quadratic-trace-ideals/PROOF.md).
