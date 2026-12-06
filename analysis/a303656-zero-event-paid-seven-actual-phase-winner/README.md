# Direct seven-marker reprojection by actual winner phase and live count

**同一七行面板给出的真实整数无表示比例上极限降至 224.242608288273 ppm。** 任一固定模 216 切片的上界是 **226.930459504061 ppm**，最坏格为 **23、131**。这次只更换容量计算和汇总方式，沿用已认证的 \(K_7\)、原选择器、原尾界及 #208/#212 的实际整数转移。[选择器与尾界 #367](https://github.com/Samsen879/a303656/pull/367/files) · [固定窗整数转移 #238](https://github.com/Samsen879/a303656/pull/238/files)

| 七行包络的汇总方式 | 全窗上界，ppm | 最坏固定切片上界，ppm |
|---|---:|---:|
| 上轮，在 #1464 旧总表上扣统一差额 | 224.448233498001 | 227.140728090878 |
| 直接投影，统一容量界 | 224.367784326871 | 227.054029949746 |
| 直接投影，各相位用自身容量，活点数下限取 1095 | 224.337384408248 | 227.018378609753 |
| **直接投影，各相位用赢家实际活点数** | **224.242608288273** | **226.930459504061** |

只用相位便在直接投影上再降约 **0.0304 ppm**。用实际活点数再降约 **0.0948 ppm**。计算只汇总了 **4,232 个实际出现的 `(相位, 活点数)` 类型**，没有为每个种子重做七行联合格。

### 1095 下限与旧回退

从冻结 #367 的左右读数重建了全部 114 组相位资格列表的共同地址选择器。每格的右类重数和左地址乘积精确合计 \(3\,220\,063\)。所有 216 格的赢家均有至少 1095 个活点，合计覆盖 **695,533,608** 个切片地址。恰有 **18,861** 个切片地址达到 1095。

最小值有字面原生对照。在切片 \(r=1\)，种子五行目标 `(1,0,13,6,26)` 的冻结赢家是相位 `(1,3)`。直接枚举原 \(315\times5\) 指数盒，得到 **1095** 个活点。因此全体赢家的下限不能改为 1096。

这个检查在任何评分、稀疏扣减和回退之前完成，所以也覆盖沿用旧分数的赢家。新总表直接给每个赢家一个七行有效分数，既不依赖旧回退分数的形式，也不从旧总表重复扣量。

### 为什么可按实际活点数计费

在赢家相位 \(\phi\) 的实际种子上，令 \(\rho=k/1575\)。第 \(i\) 行的先验原子容量 \(h_t\) 从该行的真实阶盒计算。后验概率 \(w_t\) 逐点满足 \(\rho w_t\le h_t\)，且 \(\sum_t\rho w_t=\rho\)。将容量降序填满 \(\rho\)，再归一化，给出最大的可行平方和 \(e_i\)。同时用 \(\max_t h_t/\rho\) 控制最大原子。这个计算允许所有行共享指数，并保留上轮同时碰撞的 \(\min_i e_i\) 上界。

由此得到七行的支持下界 \(\ell_{\phi,k}\) 与方差上界 \(V_{\phi,k}\)，直接使用
\[
a_{\phi,k}
=K_7\left(1+
\frac{V_{\phi,k}}
{\ell_{\phi,k}\bigl(1+V_{\phi,k}/(1-\ell_{\phi,k})\bigr)}
\right)
\]
作为无量纲逆矩输入。每个类型的包络在 \(10^{20}\) 网格向上舍入，之后只做整数重加权。每格可直接使用自己的汇总值。三种评分在每个实际类型上都按表中顺序不增，所以逐格再选择三者的最小项也不会产生额外收益。[原两点包络 #1174](https://github.com/Samsen879/a303656/pull/1174/files)

### 复验

下面的代码以已验证的 paid-379 \(K_7\) 为固定输入，并核验原选择器的 SHA-256。保存为 `phase379.py` 后运行：

```bash
OPENBLAS_NUM_THREADS=1 python3 -I -B phase379.py \
  a303656-codex-audit/updates/wave-103/sources/pr-367/replay.py
```

实跑的最终整数汇总如下。三个上界分子均以 \(10^{18}\) 为分母。

```text
selector 114 1095 18861 4232
0 15605533455183415082285829 73112828084206636473566 224367784326871 227054029949746
1 15603419038675158839417203 73101348128125436733114 224337384408248 227018378609753
2 15596827041007300902755599 73073037622202495818133 224242608288273 226930459504061
```


## Reproducible pin

Download [`replay.py` from #367 commit 71d8af2349acfc9cd77a1e15d98aafa6a711441b](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py) and run `OPENBLAS_NUM_THREADS=1 python -I -B phase379.py replay.py`. The script pins its exact bytes. `K7` is the exact rational emitted by #1484 and was checked independently from #1484's historical factor ledger before this replay. Direct projection replaces earlier aggregate overlays, not subtracting them again. No effective finite threshold or pointwise claim.
