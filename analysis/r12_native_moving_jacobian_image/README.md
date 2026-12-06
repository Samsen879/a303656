# Native ninth-digit transport between genuinely different images

I verified a transport between **two native ninth-digit fibres with different rank-two Jacobian images**. The transport preserves the full affine digit equations, including their nonzero carries. On two separate translation lines, I also found an exact obstruction to testing just one representative per rank stratum. Each line has eleven eighth-layer fibres, and exactly two reach layer nine.

### Transport between different images

I used the original index‑76 evaluator, with \(p=11\), twist \(1\), and gauge \(x_0=1\). The two points lie over distinct original mod \(121\) parents \(\alpha=0,1\) of the #223 chart. Their normalized coordinates \((U,V,A,B,Z)\) are
\[
A=(1,2,0,0,(0,0,0,0,5)),\qquad
B=(0,0,0,0,(1,0,0,0,0)).
\]
Their original coordinate \(x_1\) is respectively \(93\,352\,717\) and \(5\,546\,449\) modulo \(11^8\), reducing to \(7\) and \(51\) modulo \(121\). The replay prints both complete original residues. [Frozen evaluator and seventh-layer dependencies](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [#223 chart](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)

In the eight residual output coordinates, original rows \((14,15,26,27,28,29,30,31)\) with zero-based indexing, the ninth-digit equation is \(c+M d=0\) over \(\mathbf F_{11}\). The nonzero rows of \(M\) and the carries are

| Point | Nonzero matrix rows, indexed within the eight outputs | First four carry entries |
|---|---|---|
| \(A\) | \(0:(0,6,5,9,4,1,6)\), \(1:(10,10,0,0,0,0,0)\) | \((2,6,9,3)\) |
| \(B\) | \(0:(0,2,0,0,0,0,0)\), \(2:(3,9,0,0,0,0,0)\) | \((8,6,3,3)\) |

The other carry entries are zero. Thus the images are \(\langle e_0,e_1\rangle\) and \(\langle e_0,e_2\rangle\) in the **same original output coordinates**.

Define \(P(y)=(y_0,8y_2,y_1,y_3,\ldots,y_7)\). With \(a_0,a_1\) the two displayed rows at \(A\), set
\[
d'_1=(a_0d+5)/2,\qquad
d'_0=(a_1d+3-9d'_1)/3,\qquad d'_j=d_j\quad(j\ge2).
\]
This affine digit map is invertible. The two leading \(2\times2\) determinants used to define it are \(6\) and \(5\) in \(\mathbf F_{11}\). Direct substitution gives
\[
c_B+M_Bd'=P(c_A+M_Ad).
\]
So \(P\) induces a cokernel isomorphism carrying \([c_A]\) to \([c_B]\). Both classes are nonzero. In fact, original row 27 at both canonical eighth-layer residues equals \(3\cdot11^8\bmod 11^9\), and its derivative vanishes modulo \(11\). This gives an independent obstruction in the original equations to every immediate lift of those residues.

### Exact counts on the translation lines

For each \(\alpha=0,1\), I fixed \((U,V,A,B)=(1,2,0,0)\) and varied \(Z=(0,0,0,0,z)\) over \(\mathbf F_{11}\). Put \(h=z+2\alpha\). The image is \(\langle e_0,e_1,e_2\rangle\) for \(h\ne5\) and \(\langle e_0,e_1\rangle\) at \(h=5\). The surviving carry coordinate at output \(3\) is exactly \(6(h-1)(h-9)\), with the additional surviving coordinate \(c_2=9\) at \(h=5\). Hence the shift \(z\mapsto z-2\) from \(\alpha=0\) to \(\alpha=1\) matches both the image and the carry class across the two lines.

The liftable points are \(z=1,9\) on the first line and \(z=7,10\) on the second. On the first line, \(z=0\) and \(z=1\) have the same rank-three image. Their row‑27 carries are \(10\) and \(0\), respectively. Testing one representative of that rank stratum can therefore give the wrong answer. At \(z=1\), the digit \((10,4,5,0,0,0,0)\) reconstructs a root that passes all 33 original equations modulo \(11^9\).

For the count, the original unit block gives a unique graph in seven free coordinates \(t\), with original free-coordinate displacement \(11^2t\). In this graph the \(\eta\)-directions \(H\) have invariant factors \(11\) six times and \(11^2\) once. A fixed eighth-layer fibre has \(t=t_*+11H\xi\). At layer nine, \(t\) is taken modulo \(11^7\), so each fixed digit \(\xi\bmod11\) has \(11^{6\cdot4+3}=11^{27}\) original-coordinate representatives. Each compatible rank-three digit equation has \(11^4\) solutions. Thus **each live fibre contributes \(11^{31}\) original roots**, each blocked fibre contributes zero, and the two lines contribute **\(4\cdot11^{31}\)** in total. Both rank-two fibres in the transport example contribute zero.

### Replay

The ninth-layer raw graph residual, restricted to one fixed \(w\), is quadratic in \(\eta\bmod11^9\). The original free-coordinate displacement is divisible by \(11^3\), and the unit implicit graph has integral Taylor coefficients, so all terms of degree at least three vanish at this precision. The 36 degree-two interpolation nodes verify coefficientwise divisibility by \(11^7\). After dividing, the resulting polynomial \(C\bmod121\) gives the exact digit equation through
\[
C(\eta+11d)/11=C(\eta)/11+DC(\eta)d\pmod {11}
\]
at every old root. The replay uses three such coefficient packets and checks original equations on the 23 selected fibres. [Frozen eighth-layer graph](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent) · [Frozen ninth-layer graph](https://github.com/Samsen879/a303656/tree/8bfea5a8f580cc59b88cd8b3e3ced6740109f47f/analysis/r11_ninth_matched_fibre)

Put the four linked source directories on `PYTHONPATH`, save the following as `moving_image.py`, and run `python -B moving_image.py /path/to/r11_seventh_native_rankzero/frozen`. The evaluator checks the two frozen input hashes.


The raw residue hashes asserted by the checker are 37524a018b60f07af03edfb0be231c9454cf34b3e2d137eb38360ba23b4753d7 and e32deed65fc4ef78b936b94bcfe2bf7af9566c070f5c43bc4aafa829e326f167. Reproduction counts four live fibres and covers exactly the two described lines and two-point affine transport, not the entire parent set or a higher digit.
