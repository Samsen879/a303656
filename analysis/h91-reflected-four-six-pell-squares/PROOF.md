# Four- and six-point square-product obstruction for reflected H91 Pell indices

Let `gamma = 39480499 + 2496966 sqrt(250)`, and write `gamma^k = x_k + z_k sqrt(250)`. Define `W_k = 100 z_k^4 + 36 z_k^2 + 5`. Let a multiset of m offsets, m in {4,6}, be stable under negation, and let its largest offset h>0 occur once. If n>(m+1)h, the product of the W_(n+d) is not a rational square. In the literal progression w_t=W_(E+St), this gives a nonsquare cross-ratio w_t w_(t+a+b)/(w_(t+a) w_(t+b)) for integers 0<a<b and t≥2(a+b). Integer products and their rational cross-ratios have the same square class here.

For Y=gamma^(2n), the identity 1000 z_n²=Y+1/Y−2 gives 10000 W_n=Y²+1/Y²+356(Y+1/Y)+49286. Expand f(x) as the analytic square root of 1+356x+49286x²+356x³+x⁴, f(0)=1, and let c_j be the coefficient of x^j in the product of f(gamma^(−2d)x) over offsets. The sqrt of the scaled product is Y^m times that series evaluated at 1/Y. Since f_0 through f_m are integers, the first c_j through j=m are algebraic integers. Reflection makes them invariant under conjugation (which sends gamma to 1/gamma), hence rational integers. The symmetric trace grid in the replay is an ordinary integer.

Put V=gamma^(2h), D=2^52. We have V>D and Y>D V^(m+1) by the integer gap assumption. After dividing the error from the trace grid by V^(m+1)/Y, its first term is f_(m+1), from assigning all degree to the unique offset −h. Every competing term has ratio at most 1/D. The largest conjugate correction is c_(m−1)/Y, bounded by A_(m−1)/D² after scaling, where A is the absolute coefficient convolution in the replay. For the higher analytic terms, Cauchy's bound gives |c_j|≤2^m (512V)^j, since on the disk radius 1/512 the radicand stays at distance less than one from 1 and |f|<2. Summing the analytic tail j≥m+2 costs at most 2^(−42m−33) after scaling. Summing the smaller conjugate corrections costs at most 2^(−41m−278): use the same bound termwise, with the largest order at j=m−2 and at most m terms. Their sum is less than one. The normalized error has absolute value less than D and is nonzero. Multiplying back by V^(m+1)/Y < 1/D gives a nonzero error of absolute value less than one, so the true positive square root lies strictly between successive integers. The factor 10000^m is itself a square.

The literal p=1621 valuation-one ladder supplies four- and six-term products that pass a square-residue test at split prime 1153 and still fail globally. Repeating both extreme offsets can make the product an exact square. These results exclude particular square-transfer relations, not variable-factor witnesses, representability as a Gaussian norm, or the tenth H91 witness.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_reflected_square_products.py | cmp ROOT_REPLAY.txt -
python3 -I -B ROOT_CHECK.py | cmp ROOT_INDEPENDENT.txt -
```

Extends the two-point trace squeeze in [#3154](https://github.com/Samsen879/a303656/commit/4ccae8759e3012a99c7a199cc23d0bc59fc279d5).
