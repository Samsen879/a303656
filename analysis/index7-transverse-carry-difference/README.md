# Transverse correction obstruction on an archived native parent

The literal index-7 parent from the previous calculation has **\(2\cdot11^{14}=759499667166482\) roots modulo \(11^6\) and zero roots modulo \(11^7\)**. Its two sixth-layer branches \(w=0,9\) have constant original row-29 carries \(1,5\), respectively. The replay constructs a genuine sixth root in each branch and checks that its nonzero carry and zero ambient row-29 Jacobian exclude every seventh child.

**This parent was already covered by #439’s closure ledger.** Its `old_parent(1,0,0,0)` gives the unreduced free-digit vector \((21,2,10,0,0)\), and its original mod-121 graph point agrees in all 32 coordinates with the previous result. It is the rank-one parent \((x,s)=(1,0)\), distinct from every parent in the terminal rank-zero \(m=7\) family whose cubic #439 analyzes. The result here is an independent whole-parent certificate for the earlier failure at layer seven. [#439 coverage ledger](https://github.com/Samsen879/a303656/pull/439)

### Next precision of the quadratic correction

Set \(p=11\), and write the five physical free coordinates as \(h=h_0+p^2t\). With the earlier normalized head and carry \(G=R_{14}/p^3\) and \(H=R_{15}/p^4\), the correction \(H-7G^2\) is affine modulo \(p\). At the next precision, it has third forward differences **\(11\) and \(33\bmod121\)** in the coordinate directions \(e_0,e_2\).

In fact, a polynomial correction in \(G\) alone of degree at most three cannot make \(H\) affine modulo \(121\). Modulo 11 its quadratic coefficient must be 7 and its cubic coefficient zero. Changing the quadratic coefficient by a multiple of 11 leaves the third differences unchanged modulo 121. A cubic coefficient \(11\alpha\) changes them by \(11\alpha\cdot6\ell_j^3\), where \(\ell=(2,2,3,6,1)\) is the old head slope. The two directions require \(\alpha=3\) and \(\alpha=10\), respectively.

### Whole-branch seventh certificate

The normalized equations \(G=H=0\bmod p\) give the same affine section as before, and the sixth row-28 gate gives \(w=0,9\). The next obstruction comes from original row 29. Its graph derivative vanishes modulo \(p^4\) on the **whole literal mod-\(p^2\) parent**. The replay checks this at the center and the five \(p^2\)-step coordinate shifts. The derivative on this ball is affine modulo \(p^4\), so the six checks also show that its Hessian is divisible by \(p^2\). Consequently, changing any free coordinate by a multiple of \(p^3\) leaves row 29 unchanged modulo \(p^7\): the linear, quadratic, and higher Taylor terms have valuations at least \(7,8,9\), respectively.

It therefore suffices to evaluate row 29 on the literal weight-two section, without solving higher head digits. On each fixed \(w\)-branch, a ten-node cubic lower set certifies the constant packet. This excludes every sixth root, including every choice of the higher head-kernel digits.

### Pinned replay

Run `python3 -B verify.py index7_cubic.py` with the pinned source below. The script loads the frozen evaluator and parent map in an isolated namespace, checks the next-precision obstruction, and prints both genuine sixth roots. [Pinned #439 source](https://github.com/Samsen879/a303656/blob/26c05f3a53d0671e1f62a639762d2c4968f71d4d/analysis/index7_cubic_jet_closure/index7_cubic.py)
