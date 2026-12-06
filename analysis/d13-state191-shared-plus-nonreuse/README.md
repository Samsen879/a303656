范围为原固定 \(U\)、\(j=1\)、签名 \((222241,1)\) 的状态 191，接收者为 `1694572635`。设 \(u=pq\)，\(p<q\)，\(L\le u\le U\)，其中

```text
L = 616035366399731492266849
U = 629284043240904691815553
u ≡ 131329 mod 279072
```

两个物理方向为 \((p,q)\equiv(8,9),(9,8)\pmod{17}\)。本证书排除的是**不同 \(p-1\) 阶、相同奇乘数 \(c\ge160\)、两侧的 \((r+1)/2\) 都等于同一素数 \(\lambda>12000\) 乘以 12000-平滑整数**的支路。公共乘数筛留下 \(c=169,171,175\)，对应 \(\lambda\) 上界为 \(39939,32809,19275\)。这些上界低于原 \(p-1\) 阶素数下界 `266663`，所以该支路两阶均未复用。

将以下三个公开文件与 `replay.mjs` 放在同一目录：

| 文件 | 固定输入 |
|---|---|
| `axes.json` | [原两组轴数据](https://raw.githubusercontent.com/Samsen879/a303656/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/axes.json) |
| `arithmetic.json` | [真实块 33 与原物理端点](https://raw.githubusercontent.com/Samsen879/a303656/23bdadf34e1cb363b71da8996e6250a1bf5afd5d/analysis/d13-j9-block33-eight-lanes-and-first-tile/arithmetic.json) |
| `receipt.json` | [浅相位带收据](https://raw.githubusercontent.com/Samsen879/a303656/03bb3a387bfc74ae691a19a558b9770d0f2b9a04/analysis/d13-qp3-222241-j8-singleton/receipt.json) |

运行 `node replay.mjs`。复验无需依赖包或联网。预期输出：

```text
PASS shared labels; raw/reduced unit; two signed controls; distinct-label capacity 106
```

证书使用 \(R=(\mathbb Z/M_{33})[x]/(x^2-3)\) 中的 \(\alpha=V_{W_+}(-4-2x)\)。如果真实库存因子 \(r\) 满足 \((r+1)/2=\lambda s\) 且 \(s\) 为 12000-平滑，那么 \(V_\lambda(\alpha)-2\) 在该因子上为零。700 个允许标签的原迹积和约化积都给出单位范数 gcd。两组反控都通过原高度、签名和四张迹表，但原 \(Epq\nmid N\)。整个状态和总账仍开放，真实命中仍需字面 \(k=N/(Epq)\) 和两条有符号整数平方差。

**分立 \(p+1\) 标签。** 若两侧各有唯一的大素因子 \(\lambda_p\ne\lambda_q\)，且两个原阶均未复用，则在 \(\lambda_p,\lambda_q\) 处都有 \(u\not\equiv\pm1\)。例如 \(p\equiv-1\bmod\lambda_p\)，若 \(q\equiv-1\)，则两侧共享标签；若 \(q\equiv1\)，则 \(\lambda_p=\ell_q\)，构成原阶复用。因此共享标签的差值上界及 700 项名单不能用于这个分支。

仍有一个无扫描的库存接口。写 \(F_\lambda(\alpha)=f_0+f_1x\) 为下方代码的约化因子，令 \(B_\lambda=\gcd(M_{33},f_0,f_1)\)。真实因子携带唯一标签 \(\lambda\) 时，它在 \(x=\pm\sqrt3\) 两处都使 \(F_\lambda\) 为零，故整除 \(B_\lambda\)。不同素数标签的 \(B_\lambda\) 两两互素：若共享库存素因子，在同一根处会同时得到 \(z^\lambda=z^\mu=1\)，与已证的 \(\alpha\ne2\) 矛盾。因此 \(B_\lambda<296728550909\) 的标签可立即丢弃，满足该下界的标签全局至多 **106** 个。这里没有枚举分立标签。

### Proof details for the original shared-label implication

For the three retained odd multipliers, the smaller factor has the literal form p=1+16416 c ell_p and p≥p0=1+16416 c·266663. From pq≤U one gets q≤floor(U/p0). A shared prime lambda divides q−p and is coprime to 16416 c, so it divides ell_q−ell_p. The difference is positive and at most floor((floor(U/p0)−p0)/(16416 c)), giving the three caps in the replay. At this shared prime pq=1, so both original square characters reduce to their values at u=1.

A true reduced owner-33 prime has ord_p(3)=8208. With odd c, v2(p−1)=5, and 3 is a square but not a fourth power modulo p. At either root x²=3 modulo p, x is a nonsquare since p≡1 mod 4. The discriminant of Y²−(−4−2x)Y+1 is 4x(1+x)², also a nonsquare. Hence its reciprocal roots are exchanged by Frobenius and have order dividing p+1. The exponent W_+ contains twice every required smooth odd part: p+1 has one factor 2 and (p+1)/2≤1060369870272 by the native height and global prime floor. For a retained unique large lambda, taking W_+ then lambda gives 1. This forces V_lambda(alpha)−2 to vanish at the residue prime. The complete products are coprime to the true stock and exclude the stated subfamily.

The native adverse projections exercise the active torus test on the smaller factor in each physical orientation; they do not claim a shared-lambda pair or membership in the exact quotient stock. The separate K control shows why canceling the alpha−2 factor must come with a stock unit check.
