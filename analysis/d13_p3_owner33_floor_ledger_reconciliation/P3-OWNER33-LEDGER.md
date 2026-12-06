# Original high-s owner-33 floor reconciliation

Under the independent premise that every prime divisor of the authentic
reduced block R33 is at least 800000008705, the post-#3281 original
fixed-U j=9 high-s p3-only three-unmarked-factor ledger moves 324 to 211.
The reduced stock hex SHA-256 is
`9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878`.
The source input is U tag 1694572635, phase 9.
The independently checked upstream product is an external premise here.

For the admitted exact allocation, group the three primes by their
original owner labels into the products u_i, requiring u_i to divide
R_i. Then e=p3*s*product(u_i) and
k=f28*q*p2*(P/s)*product(R_i/u_i), with N=e*k. Both inclusive
physical cuts and the original signed roots are used to reconstruct the
rows. If any factor has owner 33, the product of the three primes is
at least 800000008705 * 296728550909^2. Thus the upper e cut gives
s <= 1583395, whereas the high-s domain requires s > 1588372. The
arithmetic checks also compare the per-row proposed lower e value
against N divided by the original lower k cut and the final signed
product endpoint. The minimal integer owner-33 floor sufficient for
this uniform physical inequality is 797492942688. One less fails the
inequality at s=1588373, as an arithmetic boundary control only.

| Owner-33 multiplicity | Original tag 1 / 17 | Previously excluded tag 1 / 17 | Newly excluded tag 1 / 17 |
| --- | --- | --- | --- |
| 0 | 187 / 133 | 67 / 42 | 0 / 0 |
| 1 | 82 / 50 | 29 / 12 | 53 / 38 |
| 2 | 22 / 9 | 7 / 2 | 15 / 7 |
| 3 | 2 / 0 | 2 / 0 | 0 / 0 |

The JSON contains exact keys for 161 inherited exclusions, 113 new
exclusions, and 211 survivors. Each inherited stage has a row digest.
The survivors comprise 58 signed owner sectors, covering 31 distinct
owner multisets, with 120 tag-1 and 91 tag-17 keys. Source eligibility,
the exact allocation implication and faithful prior stock products are
inherited hypotheses. This replay does not evaluate any stock product.

[Input ledger #3281 at its pinned head](https://github.com/Samsen879/a303656/tree/8f28c0b05853fdda7530ed26a6670248e493fc3a/analysis/d13_p3_owner31_boundary_image_transfer)

## Cold replay

Prepare the flat sources listed in P3-IMAGE-TRANSFER31.md under Cold
replay, through the #3281 patch. The earlier replay itself is unnecessary.
Apply this patch in the same directory. With Python 3.9+ and Lean 4.28.0
Std, run the following command.

~~~sh
bash replay-p3-owner33-ledger.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

An optional third argument selects the Lean binary. The order-caps ZIP
and handoff JSON are authenticated against the same byte pins as #3281.
The replay compares canonical output byte-for-byte with the receipt.
