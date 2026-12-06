# D13 fixed-U 原始低-s 入表条件

本模块审计 U tag 1694572635、正 trace、负 L、高 t、原物理高度及 j=9 的 mixed q*p3 投影。使用固定的 [#3021 投影和转移证明](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/PROOF.md)、[#2757 压缩投影](https://github.com/Samsen879/a303656/blob/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window/inputs/qp3_cross_phase_receipt.json.xz) 和 [#3016 固定 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)。[原 caps 归档取得方式](https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure)见公开清单。

## 原证书给出的蕴含和范围

既有固定源先把原候选送入精确整数等式 e*k=N、d=H*e、t=g*k 及两条原整数平方式，保持原正负符号、receiver 和实际闭高度。低-s 投影在这些必要条件上做计数。它的输入已经指定 F=q*p3，并且枚举的是有界 s|P。终止于 74 行的投影不能反推每个更宽固定-U 候选已经进入该输入。

具体地，记 C=f[28]*p2 和 R1=R_stock/(q*p2*p3)。原 stock 分解给 N=F*P*R1*C。原 f[28] 证明为素数且大于上端高度，故它在 k 中。排除 p2 依赖原 qp3 互斥分支或同时 p2,p3 的独立排除。Lean 将这两项合写为 gcd(e,C)=1，并显式保留精确商、F|e、P 与 F、R1 的互素性。证明得到唯一确定的 s=gcd(e,P) 和精确 e=(F*s)*u、u|R1，以及 u 的整数 ceil/floor 高度盒。

原签名条件是 e mod 96 为 1 或 17，故同时固定模 32 和对应模 3 符号。对 j=9，g*k 在模 3^19 消失，原 L 的深度给出 sigma-(13H*e)^2 = 3^18（模 3^19）。对应同号根唯一，因为两根差乘两根和可约去模 3^19 的单位和。固定表的 e 残数分别为 390121420 和 772140047。Lean 接口接受这个确切签名和 j=9 的算术结论；原平方式、stock 的原阶和候选到该相位的语义仍来自源证明。因果方向从真实源候选到必要投影。

## 仍缺的最小范围桥

在给定原 witness-to-divisor、mixed qp3 互斥 stock 和 j=9 签名传递后，剩余的范围命题是每个拟纳入的候选都满足 gcd(e,P)≤1588372。若目标扇区定义为低-s，这就是显式输入条件。若要覆盖更宽的 qp3 j=9，仍须证明每个合格候选满足该式，或独立排除其高-s 补集。投影证书没有给出这一步。

若 u≥B²，则高度自动给出所需上界，B=296728550909。计重数的两个剩余素因子足以保证 u≥B²。单个剩余素因子仅由 u≥B 得到 s≤471315330545295571。原投影本身允许低-s 的单因子。不能将二因子上界转用于整个 mixed qp3 分支。

Lean 内核核验 37 个小因子、两种签名的 74 键，以及按每个已知库存包的除数菜单得到的精确截断乘积集。从真实的 s|P 得到这个菜单还须各库存包除数列表的完备性。提取器对小素数独立作短试除，较大的已知素数语义使用上游已认证分解；未复验大型素性或库存 GCD。没有把数学 SourceCoverage 作为已证明结论。

## 反控

同一 F、同一闭高度的明确 j=9、tag=1 地址 e=6052340913600716939218955677635232119290475277547716346113 具有 s=gcd(e,P)=2084833、u=65668720642903281829153。Lean 检查相位、签名、原高度、F*s*u、s|P 和 B≤u<B²。它的 s 不在 37 个小因子的菜单内，提取器另外确认 e 不整除原 N。这是失败的范围移植地址，未声称是原见证。

另一个真正的归档整除控制 e=6065816916062199861209125813070686788456503315399162885777 在原高度，F|e，且 e|N。它是 j=2 的纯 F 残余，s=137213152757453504378975397521，原档报告两条整数平方式均失败。该例仅反驳由高度和整除直接推出低-s。

## 冷复验

在本目录运行 bash replay.sh。固定 Lean 4.28.0 Std。提取器只解码固定输入，重新构造 N 比较原摘要，并在这两个地址做精确算术，不运行归档程序。

~~~sh
set -o pipefail
python3 -IB extract_scope.py ORDER_CAPS_ZIP PROJECTION_XZ HANDOFF_JSON | cmp ScopeData.lean -
~~~
