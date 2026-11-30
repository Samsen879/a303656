# #787 定理索引增补 · 第五轮

适用于 [#787 固定草稿头](https://github.com/Samsen879/a303656/commit/37960c9b818d047503ce0f8fe09d749454616812) `37960c9b818d047503ce0f8fe09d749454616812`。完整提交、文件 blob 和依赖边见 `source-map.json`。

## 原尺度三标签

**有效截止与深区间唯一性。** 在 #831 原生旧图及普通高度 `H<n≤2H` 内，#837 将六个余因子的极点深度上限由 `7372321460575020681550` 收紧为 `7372321460575019494959`，排除实尺寸原允许的最深 **1,186,591** 层。#842 在从 `3686160730287510340781` 到新上限的闭区间内证明至多一个深度、一个余因子绝对值、一个定向有符号构形，因此至多一个数值目标。定向取 `s>0`。若保留两个方向，一个幸存构形有两个反射代表，两者给同一个目标。 [#831](https://github.com/Samsen879/a303656/blob/bbcf13b18c15484feeefabdc94f13a0f45e3bd4b/analysis/marked-triple-native-pole-depth-rotation/README.md) · [#837](https://github.com/Samsen879/a303656/blob/d9307ce316052242be3760703aed2b23323404e1/analysis/marked-triple-effective-maximal-pole-depth-exclusion/README.md) · [#842](https://github.com/Samsen879/a303656/blob/0ffa65d03b44fb06a7d81b8518fde74a7bdf50f9/analysis/marked_triple_deep_unique_inverse_interface/README.md)

**可用的低位判据。** 对规范逆元 `0<u<B₀`，若 `u mod 4,074,886` 落在 208 个允许类之外，即可否决整个深区间。六组各有 `64,16,16,32,16,64` 类。若落在允许类内，仍须核对实际方向、商、高度和余下读数。本轮重算了类数和映射系数。规范逆元本身仍未求值，较浅深度与普通高度见证仍开放。 [#842](https://github.com/Samsen879/a303656/blob/0ffa65d03b44fb06a7d81b8518fde74a7bdf50f9/analysis/marked_triple_deep_unique_inverse_interface/README.md)

## 有限原坐标提升

**#839 只推进指定图的两块。** 延续 #833 的 index 14、twist one、`x₀=1`、`j=9`、`α=(1,47,9,0)` 和首位键 `(8,10,3,0,5)`。交点块 `(6,2)` 有 `10·11^41` 个模 `11^17` 原坐标根，来自 `10·11^36` 个可提升的模 `11^16` 父根，每父 `11^5` 个孩子。对照块 `(1,6)` 首次在第 17 层灭绝。另 19 个存活块和同键其他图在本增补范围外。本轮独立核对三项原式控制及其坐标摘要。两个否决点原秩为 27、增广秩为 28，正控全过 33 行。两块系数和计数来自固定全量回执。 [#833](https://github.com/Samsen879/a303656/blob/31c36260cb30fd91de4d8035531cba12510c4f3d/analysis/index14-j9-p16-two-line-slope/README.md) · [#839](https://github.com/Samsen879/a303656/blob/dd794f641d1804f32b78d16e15cf6cea6e12ca3d/analysis/index14_j9_p17_two_blocks/README.md)

## 受保护的 Pell 进程

- **Pell-29 十素数全深度否决。** #838 在 #832/#836 的同一较新受保护进程上，对真整数 `t+13` 的两个因子使用精确周期。单行奇赋值自然密度为 `(b_p/t_p)·p/(p+1)`。14519 与 15971 的周期部分交于 11、根类互斥，因此先加这两行，再与其余八行取 CRT 并集。精确联合分数见清单，近似 **38.96134669%**。相对深度二，增加约 `8.30586117×10^-9` 的密度。字面指数 `k=2892860903774931255358674862447` 通过全部深度二筛，却有 `v₄₇₉₉(t+13)=3`。在 `0≤k≤127`，33 项新赋值一证书与旧 52 项无交，合计 **85** 项已否决。余下指数的全素数状态和新正项仍开放。 [#832](https://github.com/Samsen879/a303656/blob/548ca920b096546a5fb179868ccaf018c66f6074/analysis/pell29-newer-first-index-native-veto/README.md) · [#836](https://github.com/Samsen879/a303656/blob/cc8ec28687acc4931c8f1ccdcb6418b1edd1c136/analysis/pell29-newer-lifted-index-veto/README.md) · [#838](https://github.com/Samsen879/a303656/blob/f2e5ae75958d1143c2c713085605c8f0fec5efc0/analysis/pell29_exact_panel_depth/README.md)
- **Pell-250 加权图给出局部工具和点态公式限制。** #841 对 `x²+y²=F, (ρx)²+z²=G` 给出 2、79 的精确局部判据。2 处要求 `v₂(ρ)≤1` 且非零，或 `v₂(ρ)=0` 且 `ρ²≡9 mod 16`。79 处先要求 `v₇₉(A)=2h`，然后要求 `v₇₉(ρ)=−h`，或 `v₇₉(ρ)<−h` 且 `A/79^(2h)` 模 79 为平方。因此该图排除 79 处整斜率。#844 给出 `ρ=2/79` 在保护子进程 `k≡47 mod 79²` 的两处局部真解。另一方面，若第一行采用支撑 `[-d,d]`、整数系数坐标高度至多 `H` 的 Laurent 有理公式，则 Pell 参数必须满足 `s≤1+[22700(2d+1)H²]²`，即使每个指数重选多项式和分母也是如此。该限制来自第一行的函数域障碍及系数高度，仍容许未受此高度界限制的坐标。第十个正项未获判定。 [#213](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/README.md) · [#841](https://github.com/Samsen879/a303656/blob/e7db60dc91e8793542e5a83c88fbe6edd97f7f1e/analysis/pell250_weighted_chart_local_tests/README.md) · [#844](https://github.com/Samsen879/a303656/blob/7d397b3867c087b8f63e1d41f49d393e58574ae6/analysis/pell250_bounded_height_formula_obstruction/README.md)

## Boolean 路线

**边际障碍、加权删重均可用于限定下一步估计。** #840 的同一真实两点纤维有 Bernoulli(1/2) 边际，两种配对去掉共同正权后分别给出 `+1/4` 和 `−1/4`。负例取到边际惩罚界，原商互素的反控同时表明直接要求原余量互素会丢合法项。#843 在全合法标签对上先标重复差，再按块路由。去掉 `O(L²)` 个对后方向差 `h=(t−s)/4` 单射，原硬权真积的总代价为 `O(L^-2)`，固定 `Q` 下条件均值积亦为 `O_Q(L^-2)`，合计允许互斥路由块数增长。剩下是无重数稀疏差集的有符号协方差，两项工作均未判定其聚合符号。 [#553](https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md) · [#840](https://github.com/Samsen879/a303656/blob/dca6fc938e66d6d3e279a6e12cfb14a525bf6f79/analysis/boolean_native_covariance_marginal_obstruction/README.md) · [#843](https://github.com/Samsen879/a303656/blob/f166d1747cb0b43deaa8561c4bb2b35582292d36/analysis/boolean_native_difference_multiplicity/README.md) · [Evertse–Schlickewei–Schmidt，定理 1.1](https://arxiv.org/pdf/math/0409604#page=2)

## 复验边界

八个固定头轻量脚本均退出 `0`。本轮另运行了不读源码或工作区的 `check.py`，复算截止差、逆元类、Pell 面板精确分数、两块有限场计重和数值对照。 `check_raw.py FIXED_STACK` 只跑 #839 的三项原式控制，先校验固定栈 blob。两块完整系数记录的联合摘要 `c8c6be5d3e1743ef289a5f5d02d23bfee8eb010718572ebc04a269ae87b822c4` 为发布记录。本轮引用该记录并核对输出，密集普查与全 `j=9` 图认证均未计入本轮运行。用 `python3 -B verify_bundle.py` 可从包内相对路径重建 `manifest.json`。

这些结果提供参数筛选、局部判据与加权删项工具。一般表示命题、Boolean 净符号及新的保护正项仍开放。**#367 的已审例外比例纪录照旧。**

## 发布时增补

- [#845](https://github.com/Samsen879/a303656/blob/4db3f99855e621a6a9f2e9ab0aff5dddef1464ed/analysis/index14_j9_p17_complete_chart_row29/README.md) 通过精确原行组合 `F29−7·11·F28` 补齐 #839 之外的 19 块。该指定源图全部 20 个非交点块灭绝，交点 `10·11^41` 个模 `11^17` 根不变。发布端独立复验全部 21 块，仍不是全 `j=9` 父球。
- [#846](https://github.com/Samsen879/a303656/blob/7a013b630c44b25b32c4354723e6549a7073c3d0/analysis/index14_complete_thirteenth_census/README.md) 发布端分两批独立复验固定 index 14、twist one、`x₀=1` 的全部 11 个父点、14,641 键，模 `11^13` 总数为 `79198287717158088250345610728452496802693`，账本 SHA 为 `6ad06f7f73926444d48bef4dac5d1d23906074cbb18d5cc9ee08dd032024fa08`。这是整 gauge 的第 13 层，与 #845 的单图第 17 层要分开读。
