**固定交点 \((6,2)\) 在 \(11^{19}\) 只剩 \(\lambda=4,7\) 两支，各有 \(11^{45}\) 个原坐标根。** 另外八支首次灭绝于这一层，障碍来自原第 29 行。稀疏和密集复验对全部十支得到相同的第十九层系数账本 SHA-256：

```text
254aef2b71004b474e7557808f467c4f6dc16a07eb5948b00bcae03787ee2d5e
```

范围仍是 index 14、\(j=9\)、twist one、\(x_0=1\)、标签 \((1740,1722,1688,1362)\)，以及固定源图的 \(\alpha=(1,47,9,0)\)、首位键 \((8,10,3,0,5)\)、未约化中心 \(X=(41,32,3,0,5)\)、截面索引 \((4,6,1,0,\ldots,0)\)。本轮重建了第十八层候选截面，得到原账本散列 `871990a2…`。发布端从冻结栈独立回放，两层账本摘要均吻合。 [冻结源图 #839](https://github.com/Samsen879/a303656/blob/dd794f641d1804f32b78d16e15cf6cea6e12ca3d/analysis/index14_j9_p17_two_blocks/replay9_p17.py)

### 两行消元与原尾行障碍

可迁移的一位判据如下。经过精确除法，把待定两位写为 \(\xi\)，其余参数写为 \(\eta\)。若两条正规门和其余门分别为
\[
r(\eta)+A(\eta)\xi,\qquad c(\eta)+B(\eta)\xi
\]
且 \(A(\eta)\) 在域上可逆，则每个 \(\eta\) 对应唯一候选 \(\xi=-A^{-1}r\)。完整提升恰由
\[
c(\eta)-B(\eta)A(\eta)^{-1}r(\eta)=0
\]
决定。逐行三角的情形同样适用，只需把各步解代回剩余门。这里所用的是**除法后的数位方程**，最后乘上已证明的自由尾位权。原系统 Jacobian 的秩 27 仅用于原坐标顶位计重。

本次沿第十八层已核对的仿射方向解原第 28 行，再解单位门 \(7z_{21}+R\)。这从 22 个旧场参数留下 20 个，再加入四个新 \(\theta\) 位。所得 24 参数截面上，以下是原方程的逐系数恒等式，行号从零开始：
\[
\boxed{\quad
(F_{29},F_{30},F_{31})/11^{18}
=\bigl(7(\lambda-5/\lambda)^2,\,0,\,0\bigr)\pmod{11}.
\quad}
\]
\(\lambda\) 是第十七层双曲线分支的模 11 标签。第一项在 \(\lambda=1,\ldots,10\) 依次为 \(2,10,10,0,2,2,0,10,10,2\)。因此两行正则性在八支里均遇到实际的第三行障碍。

在 \(\lambda=4,7\)，原 \(H=F_{28}/11^{18}\bmod11\) 都是三次多项式，但沿新坐标 \(e_8\) 的斜率分别为 \(-1,1\)，所有含该坐标的非线性系数都为零。另一条门为 \(7z_{23}+S(z_0,\ldots,z_{22})\)，且 \(H\) 不含 \(z_{23}\)。依次解 \(z_8,z_{23}\) 得到每支 \(11^{22}\) 个场解。

模 \(11^{19}\) 时 \(u=(v-X)/11\) 按 \(11^{16}\) 计。四个自由方向各余五位。秩一正规方向的 \(u\) 第 \(11^{12}\) 位由单位枢轴决定，其后余三位。逐系数检查了下一 \(\theta\) 位及正规位对投影门和原尾三行的影响，因此每个场解权重为 \(11^{23}\)。每支共有 \(11^{45}\) 个第十九层原根，来自 \(11^{40}\) 个可提升的第十八层原根，每个恰有 \(11^5\) 个孩子。

### 第六次项与高位复验

这次需要 \(Q=F_{\rm tail}/11^4\bmod11^{15}\)。固定父图在 \(v\) 中保留总次数至 9，在 \(v=X+11u\) 中保留至 6。次数 \(d\ge2\) 在 \(Q\) 中带 \(11^{3d-4}\)，所以六次项从 \(11^{14}\) 起进入新门。原六行沿 \(v=X+11te_0\) 的第六差分除以 \(6!\) 实测为
\[
11^{18}(4,4,8,3,4,4)\pmod{11^{19}}.
\]
六项依次为原行 \(14,15,28,29,30,31\)。此外，较早的 \(u\mapsto u+11^6S\) 正规修正在本层已有实际的二次反馈。密集复验直接重求完整整数截面的原值。稀疏复验若沿用上一层的一阶更新，会触发原值对照断言。

下面是第十九层的增量检查内核。沿用上一轮 `replay9_p18.py` 的 `step18`，在得到 `P,H28,w,slope,Y,ZZ` 后调用 `check19(lam,P,H28,w,slope,V,Y,ZZ,B,D,chi,ev)`。保留 `step18` 自己的 \(11^{14}\) 规约。源编译的 `up` 表将原来读到第十八层的右值提高一位，具体是 `MOD`、`evalq` 和 `evalvec` 的右值精度改为 `p**15`，Newton 节点上界从 `17` 改 `18`、节点数从 `6006` 改 `8008`、原读数从 `18` 改 `19`、差分循环从 `range(1,9)` 改 `range(1,10)`。在 `taylor` 加入 `720` 和第六降阶乘系数 `(0,-120,274,-225,85,-15,1)`，节点上界改为 6，新增 `14 if sum(a)==6` 的赋值检查。旧原值与 `Q` 的对照也读到第十九层。其余冻结依赖沿用 [#833](https://github.com/Samsen879/a303656/blob/31c36260cb30fd91de4d8035531cba12510c4f3d/analysis/index14-j9-p16-two-line-slope/replay9_p16.py)、[#823](https://github.com/Samsen879/a303656/blob/7896126c753d181471896daba44da1cdc436b488/analysis/index14-j9-p15-two-surviving-lines/replay9_p15.py) 和 [#771](https://github.com/Samsen879/a303656/tree/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts)。

仓库中的 `replay9_p19.py` 已内联完整的 p18 及 p19 逻辑。

### 独立原坐标控制

负控来自 \(\lambda=1\)，完整 33 行通过 \(11^{18}\)，原第 29 行的下一位为 2，且任意原坐标顶位都无法改变它。正控来自 \(\lambda=4\)，完整 33 行通过 \(11^{19}\)。另用同一独立卷积核验了 \(\lambda=7\) 的正控，原坐标 SHA 为 `66514f06609d2e8b8d2827e1a90f2f5717784146e094f2cb2363c1cc9fa7a665`。

原坐标独立对照见 `verify_raw.py`。

两支的第二十层及无限提升仍待判定。
## Full pinned replay

Run `python3 -u -B replay9_p19.py p18.py p17.py p16.py p15.py "$FIXED_771_STACK"`. The wrapper checks each file's SHA-256 before starting. Use the exact p18 replay from [#853](https://github.com/Samsen879/a303656/blob/97287deacad4d04170515a453bd204f75fef8ebf/analysis/index14_j9_p18_hyperbola_branches/replay9_p18.py) and the pinned p17/p16/p15 files linked above. The release-side dense replay exited zero, reported the new digest and old ROWS18 digest, and was paired with `python -I -S verify_raw.py`. The terminal output excerpt is included. Only the two named branches of the fixed chart at this finite precision survive; existence of compatible lifts to every depth has not been established.
