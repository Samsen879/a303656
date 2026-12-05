# K01-B13 · B13 第一次分类

按冻结清单顺序逐条审核了 101 个 PR。以 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）的 digest 和各 PR 的冻结 `head_sha` 核对主张、量词、依赖和逐字引文。`rows.jsonl` 保留全部 seed 字段。六个 PR 使用了 digest 之外的引文，复验所需的 Git refs 见 [REPLAY.md](REPLAY.md)。`verification` 记录历史 PR 提供的 checker 或独立复验，实际执行的是冻结 ledger validator。

| 字段 | 值 | 数量 |
|---|---|---:|
| `status` | `SUPPORTING` | 98 |
| `status` | `SPINE_CANDIDATE` | 3 |
| `claim_type` | `PROVED` | 93 |
| `claim_type` | `FINITE` | 6 |
| `claim_type` | `CONDITIONAL` | 2 |
| `polarity` | `NEGATIVE` | 72 |
| `polarity` | `POSITIVE` | 28 |
| `polarity` | `NEUTRAL` | 1 |

各字段其余枚举值计数为 0。`route` 分布为 `PELL_JR` 58、`H91` 40、`NATIVE_MISC` 3。`verification` 分布为 `SELF_CHECK` 96、`INDEPENDENT_REPLAY` 5。

## SPINE_CANDIDATE

- **#213** 提供冻结 Pell-250 轨道的九个整数正项与完整 47 项负面板。后续实际索引、估值门和恢复判据共用这条轨道。
- **#275** 用奇赋值见证排除七个缺失偏移在全部 nonconstant regular Pell self-maps 和后续 odd-degree rational pullbacks 上的统一范数恒等式。
- **#772** 用两条 rank-zero descent 排除整个 direct Pell conic 参数路线在统一 \(+9,+16\) 上再加入统一 \(+4\) 或 \(+13\)。参数判据依赖 #766。

## 疑似跨批替代，供 K03 核对

- #213 may supersede #195 — 同一冻结整数族由六个正项增至九个。账本暂保留 #195 的依赖，需核对旧 CRT 论证是否仍承重。
- #275 may supersede #242 — 新结论覆盖恒等映射和更多 pullbacks。需核对旧 PR 是否还有独立范围；账本暂未填替代关系。

## Route proposals

无。#857、#862、#863 使用 negative Pell 方程处理 marked ordinary-height pole，主结论针对原标签图表，归入 `NATIVE_MISC`。

## 边界判断与已知问题

- **#234、#352、#359、#379、#385** 涉及 inert parity 或固定索引。密度的分母是索引类；通过指定门的索引仅获得局部信息。#359 另证一类有理坐标恒等式障碍。
- **#348、#425、#620、#624、#629** 分别限定单一 chart、power coset 与实际 orbit、交叉相位、同系数 diagonal cover 和预先固定的 cover pair。#425 有独立的实际 orbit 反例。#629 的全局有限性针对每个固定 pair。
- **#390、#395** 区分 tame trace 重合、resultant 的整除深度和具有指定 orientation 的 lift。#395 的 525 阶反例属于局部 torus，实际冻结步进在该素数处为 7 阶。
- **#419、#718、#762、#795、#803、#889** 的主要结论归为 `FINITE`。适用范围分别为单个索引的五条见证、有界模板面板、指定素数上限、两个有界分子筛和固定 eliminant 清单。#762 是中性 census。#803 使用 #795 的筛法并扩大 anchor 范围。
- **#432、#437、#441、#457、#459、#463、#465、#469、#551、#573、#575** 分别保留各自的整数族、可用偏移和负见证面板。#459 的 \(+72\) 超出 0–44 的分类范围。#469 的第八个整数范数属于其中一条辅助轨道。#551 保持七个正项。#575 更换一个负见证素数，#573 的原面板结论继续适用。
- **#556、#569、#579、#585** 的结论分别限定保留的局部行和有无限有理提升的 cover、两条 chart 的精确 order 判据、相对理想的 principality 等价、以及 179 处的局部增阶条件。#579 的理想是否 principal 仍为 `UNKNOWN`。#569、#585 的部分全局单位阶仍未确定。
- **#596、#601、#607、#611、#612、#616、#627** 区分指定坐标分配、实际整数范数的惰性素数阻断、以及局部门的精确密度。#612 以深度二相位为输入，#616 与 #627 在共同 tame digit 固定后处理重叠。
- **#635、#640、#645、#653、#658、#660** 的平方、圆搜索与矩阵判据各有明确输入范围。#645 排除两个位移扇区。后三条分别排除原 Pell 代数和两个指定二次域中的矩阵实现。
- **#685、#702、#706、#710、#714、#720、#724、#727、#729、#732、#735、#737、#741** 的排除受矩阵分支、模板、深度或固定证书约束。#720 的互斥针对同一个索引；#729 在保留原范数约束时排除深度类；#735 加强必要深度界；#741 的有限性逐个固定深度成立。
- **#748、#752、#755、#759** 的 Gaussian 证书、模数提取和有限电路障碍均按原 scope 记载。#748 的完整正向样例在轨道外。#752 遇未覆盖的非平方余块返回 `UNKNOWN`。#755 的任意深度块证书只覆盖指定块。
- **#763、#766、#770、#772、#775、#778** 区分原冻结轨道、Pell-150 与 Pell-29 的整数族，以及 direct conic 与非幂 cover。#770 的新保护相位仍未确定 \(+13\)。#775 的统一函数域恒等式仍需在保护轨道上找到 lift。
- **#786、#789、#791、#801、#805、#829、#830** 区分坐标恢复、固定斜率或固定比值的局部门、条件性量级和原问题的等价归约。#786 修复了只查一种 Gaussian orientation 的漏判。#801 的匹配上界以对应因子可表示为条件；#805 以两条 scalar square equations 和正性条件为前提。
- **#832、#836、#838、#841、#844、#848、#851、#855、#856、#860、#861、#864** 分别记录原整数阻断、加权 chart、移动 cover 或 trace-shell 的约束。#838 的全深度密度保留共享模 11 依赖。#855 在一个保护索引给出局部原始范数，同时排除相应 chart。#861 的无限集合结论为 profinite escape。
- **#867、#869、#872、#875、#881、#884、#887、#889** 区分精确等价、partial Gaussian blocks、实际 residual 的必要条件和相容素数模型。#875 的 sharpness 假定已给定根；#887 的 Chebotarev 素数只满足相容性条件。原冻结 \(+2\)、donor \(b=0\) 的 residual norm 和原轨道第十个正项仍为 `UNKNOWN`。

~~~text
=== TASK CARD ===
Task: K01-B13
Result (one sentence): 逐条完成冻结 B13 的 101 行第一次分类，并记录三个 spine candidates。
Exact scope (which PRs or files, how many): 冻结 B13 清单中的 101 个 PR，全部见 rows.jsonl，无缺失。
Validator result (errors / warnings): 0 / 0（--strict，101 行）。
Mismatches / failures / UNKNOWN items: 无 validator mismatch 或缺行；主要未决项和已修复的证书问题见上文。
How to verify (one command): `bash -e <(sed -n '/^~~~bash$/,/^~~~$/ { /^~~~/d; p; }' analysis/consolidation/K01-B13/REPLAY.md)`
Out-of-scope leads (at most 3 lines): #213 / #195 和 #275 / #242 的跨批替代关系待 K03 核对。
=== END CARD ===
~~~
