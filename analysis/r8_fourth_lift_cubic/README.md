# Exact fourth lifting with two translation quotients

This is a finite lifting and counting method for a fixed base point, not an assertion about an infinite p-adic lift or an integral solution. It extends the third-layer quadratic reduction by computing exactly where its invisible directions return.

## The criterion

Fix an odd prime p, an integral polynomial map F (denominators prime to p are also allowed), and x0 with F(x0)=0 modulo p. Write J for the Jacobian modulo p. Let K be a lifted basis of the right kernel with k columns, W the lifted left kernel, and x1 a particular lift to modulus p². The parents modulo p² are x(t)=x1+pKt with t in F_p^k. Set f(t)=F(x(t))/p², which is coefficientwise integral at p. Write Q=Wf modulo p. This is quadratic, and the common kernel D of its Hessians and linear forms is its exact additive translation stabilizer.

For a parent with Q(t)=0, choose v0 with Jv0=-f(t) modulo p and let y=x(t)+p²v0. All third-layer lifts have the form y+p²Ku modulo p³. Expanding after adding p³w and projecting gives a fourth-layer condition
```
       M(t) u = -b(t) over F_p,
       M(t) = (W DF(x(t)) K)/p mod p = DQ(t),
       b(t) = W F(y)/p³ mod p.
```
Here and below, vectors over F_p denote any lifts compatible with the congruences. The matrix is constant on each surviving coset of D. If its rank is r and the system is consistent then that parent contributes exactly p^(2k-r) children modulo p⁴; otherwise it contributes none. The factor comes from p^(k-r) choices of u and p^k choices of w.

Fix a coset and write t=t0+D0z using a lifted basis D0 and unrestricted integral representatives. Choose a lifted linear map L with JL a projection onto image J modulo p. Take v0=-Lf(t). Taylor expansion gives F(y)/p²=(I-DF(x(t))L)f(t) modulo p². Its mod-p reduction vanishes coefficientwise since Q(t0+D0z) is identically zero as a polynomial. Before division by p it has degree at most three modulo p²: f is cubic modulo p² and quadratic modulo p, and DF(x(t)) is affine modulo p² with a factor p on its linear part. Hence the residual b, projected into the cokernel of M, is a cubic function of z. Changing from v0 to another particular solution changes b by a vector in image M, so does not change that projected gate. It can be recovered via Newton differences at nonnegative multiindices of total degree at most three, each index less than p.

### A second exact quotient of the cubic gate

Use its reduced polynomial C=H3+H2+H1+H0 (each exponent <p). In the difference C(z+d)-C(z), degree two is the directional derivative of H3. Once that vanishes as a polynomial, the term of degree one is the directional derivative of H2. Both are linear restrictions on d. To see the remaining constant, make an invertible change of basis with first axis d. Vanishing directional derivative means H3 is independent of the first coordinate if p>3; for p=3 it can have at most a pure cube term in that coordinate. The degree-two part H2 is independent of that coordinate for every odd p. Thus impose the additional constant equation H1(d)=0 if p>3, or H1(d)+H3(d)=0 if p=3. In the latter case H3 restricts to an additive map on the derivative kernel: for d,e in it, H3(x+d)-H3(x)=H3(d), so H3(d+e)=H3(d)+H3(e). It suffices to evaluate on a basis. All stabilizer conditions are therefore exact linear elimination even in characteristic three. Enumerate only a complement, multiplying each surviving representative by the stabilizer size. Neither quotient asserts that the method automatically extends to p⁵.

## Reproduction

```sh
python fourth_lift.py
python cubic_stabilizer_checks.py
python native_probe.py /path/to/third-lift-replay-folder
```

The last command takes the pinned frozen input and evaluator from [the third-lift patch](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient). Its two input file hashes are pinned in the script. `fourth_lift` returns **eligible** mod-p² parent count, total mod-p³ count, total mod-p⁴ count, and eligible fourth-parent count by rank. It returns `None` if no base point/lift qualifies to reach the method. The two local scripts need only Python's standard library. They check literal lifting at p=3 and p=5, and literal translation stabilizers in 58 cases at p=3,5,7 with a char-3 paired control that has respectively one and three stabilizing shifts.

On the supplied 26 gauge-fixed frozen sextic strata at p=11, the third-layer total across the strata is 35,147,568,282,046, with 2,085,556 eligible mod-121 parents. Exactly 22,912 parents extend to modulus 11⁴ and the sum of the mod-11⁴ counts is 1,008,159,733,697,150,122. These are scoped sums over supplied strata, not a census over all mod-11 roots. Per-stratum reference counts appear in `reference.txt`. Counts were reproduced after the two quotients were implemented; indices 1 and 7 were also reproduced by direct, un-interpolated fourth-gate evaluation on every eligible parent.
