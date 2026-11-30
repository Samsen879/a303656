# Complete thirteenth-layer partition of the fixed native j=9 parent class

After combining #893, #947, and #953 with these independently replayed 20 additional keys, the fixed index 14, j=9, twist one, x0=1 parent class is fully classified at p^13 (p=11). Its original four labels are (1740,1722,1688,1362), and its original parameter is (1,47,9,0).

**剩余 20 个活键的 \(11^{13}\) 分区已全部核对。** 范围仍是 index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)、标签 \((1740,1722,1688,1362)\) 和原参数 \((1,47,9,0)\)。两类实际首位键为
\[
\begin{aligned}
K_5(i)&=(i,7-i,2-4i,2-3i,5)\pmod {11}, &&i\ne8,\\
K_9(i)&=(i,5-i,4-4i,-3i,9)\pmod {11}, &&i\ne0.
\end{aligned}
\]
两个排除的 \(i\) 正是此前已核对的厚键。

| 键族 | 键数 | 每键 \(N_{12}\) | 每键候选图 | 每键非空图 | 每键 \(N_{13}\) |
|---|---:|---:|---:|---:|---:|
| \(K_5\) | 10 | \(11^{33}\) | 1,221 | 211 | \(231\cdot11^{33}\) |
| \(K_9\) | 10 | \(21\cdot11^{33}\) | 1,221 | 11 | \(21\cdot11^{36}\) |

### 精确分区

下表适用于各族**每一个**新键。维数指每个通过的商点上剩余的域仿射空间维数。

| 键族 | 正规秩 \((r_B,r_D,r_H)\) | 门变量数／次数 | 每图通过商点数 | 每个商点的维数 | 图数 |
|---|---|---|---:|---:|---:|
| \(K_5\) | \((0,1,0)\) | \(11/2\) | 0 | — | 1,001 |
| \(K_5\) | \((0,1,0)\) | \(11/2\) | 121 | 8 | 176 |
| \(K_5\) | \((0,1,0)\) | \(11/2\) | 11 | 9 | 33 |
| \(K_5\) | \((0,1,0)\) | \(12/4\) | 0 | — | 9 |
| \(K_5\) | \((0,1,0)\) | \(12/4\) | 1,331 | 8 | 2 |
| \(K_9\) | \((0,0,0)\) | \(11/1\) | 0 | — | 1,210 |
| \(K_9\) | \((0,0,0)\) | \(13/4\) | 121 | 9 | 10 |
| \(K_9\) | \((0,0,0)\) | \(13/4\) | 121 | 10 | 1 |

\(K_9\) 的 1,210 张仿射图逐图具有线性秩一，**原第 15 行的归一化进位是非零常数**。每键中，\(1,3,4,5,9\) 各出现 242 次。在代表键 \(K_9(1)=(1,4,0,8,9)\) 上，若 \(s\) 是实际祖先 \(q_{11}\) 的首坐标，这 1,210 张图的该行进位恰为 \(3(s-4)^2\bmod11\)。对这个公式逐个核对了十个 \(s\ne4\) 的各 121 张图。该公式只在这个代表键上核对。

**计数与覆盖。** 复验在旧 \(11^{12}\) 图上保留未约化整数截面。终端门按共同平移核取商，每个商点的剩余方程是线性的。每个域根的原坐标权重为 \(p^{25-3r_B-2r_D-r_H}\)，其中 \(p=11\)，故两族权重分别为 \(p^{23}\) 和 \(p^{25}\)。程序还逐键检查了祖先地址互异和旧层质量相等。\(K_5\) 另以同祖先批处理复算，在限制到旧叶之前只消正规枢轴，避免在整张祖图上误除投影残差。之后逐系数检查较高正规位保持投影，并与每个祖先的首个单图计算比对。批处理和普通稀疏计算的十键系数账本完全相同。

这 20 键共计 \(2310\cdot11^{33}+210\cdot11^{36}\) 个 \(11^{13}\) 根。与此前两厚键和 99 个零根薄键相加，固定 \(j=9\) 父类在 \(11^{13}\) 的总数为 \(2541\cdot11^{33}+231\cdot11^{36}\)。本轮计算止于该层及该 gauge。

### 原式对照与回执

以下四点均通过原 33 行模 \(11^{12}\)。我用独立有理数卷积复核了原式和 32 个最高位方向。两个正控通过全部 \(11^{13}\) 原式，两个反控的原第 15 行最高位斜率全为零。下方程序输出完整 32 坐标。

| 新键 | 对照 | 原式结果 | 原 Jacobian／增广秩 | 坐标 SHA 前缀 |
|---|---|---|---:|---|
| \((0,7,2,2,5)\) | 正 | 全零 | \(27/27\) | `e6ac33dfc8506b5e` |
| \((0,7,2,2,5)\) | 反 | \(F_{15}/11^{12}=3\bmod11\) | \(27/28\) | `f66f99a984c2d6e9` |
| \((1,4,0,8,9)\) | 正 | 全零 | \(27/27\) | `aab3d42110695076` |
| \((1,4,0,8,9)\) | 反 | \(F_{15}/11^{12}=4\bmod11\) | \(27/28\) | `a730c2a8b787fdfc` |

```text
K5 逐键分区 SHA   4d9260c1d0a5d1779c9a2f68313668022c69a6de776c0235cb1e108f0d7e45ab
K9 逐键分区 SHA   2e503640917bfac687171c10518f261447249abcdd1dacbc00b6ce04e0920cd0
K5 稀疏系数账本   016f79c9a1da2258feaf441787cb90c8a67800a85668dfa53af545c0f61f24a7
K9 冻结栈系数账本 cc23839eae0249c47a84d8ce2c3e438de02e5b884071df330e8888dcb905682f
```



## Independent frozen-stack replay

Run the two new batches from a pinned source directory with the modules used by [#771](https://github.com/Samsen879/a303656/pull/771), its [#756](https://github.com/Samsen879/a303656/pull/756) thirteenth-layer dependency, and the [#205](https://github.com/Samsen879/a303656/pull/205) source data, with the directory layout expected by the scripts:

~~~sh
python3 -I -S -B -u remaining20.py PINNED_STACK 5 > remaining20_5.out
python3 -I -S -B -u remaining20.py PINNED_STACK 9 > remaining20_9.out
python3 -I -S -B raw_remaining20.py remaining20_5.out remaining20_9.out
python3 -I -S -B merge_j9_13.py remaining20_5.out remaining20_9.out new_keys13_thick.out new_keys13_thin.out thin88_keys13.out
~~~

Both frozen-stack loops completed and each independently regenerated 12,210 chart records. The dense K5 partition matches the earlier sparse replay at its partition digest; its own dense chart-level serialization digest is `ce61d7df87bce482d9432ee1ca2f5dd0006323fa74f029bc2aa1b59b87cc7cf3`, not the sparse serialization digest. The K9 chart-level digest is `cc23839eae0249c47a84d8ce2c3e438de02e5b884071df330e8888dcb905682f`. Included older replay outputs ground the union check. The independent rational evaluator does not import the frozen polynomial gate implementation.

`merge_j9_13.py` reconstructs the 1,331 candidate keys, independently compares the original active-set digest from #893, verifies the additions and earlier zero receipts are disjoint and exhaust the 121 active keys, and freezes the sorted final root-count digest `03e111f969d8929efc107d22036e6ec6ce5e75f5c78425515363dc0920acda5f`. Exactly 99 of the 121 are extinct and 22 survive at p^13 (11 in each live family), for (N_{13}=2541\cdot11^{33}+231\cdot11^{36}). Nothing is claimed for other parents, for the whole p^14 layer or for integer Gram points.
