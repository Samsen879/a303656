# 最短独立复验

要求 Python 3，全部为标准库。任何有限 checker 都不能代替随包无限证明。

## 只复验保守主链

在解压目录执行：

    python3 -B replay.py --mode baseline

它先验证 manifest，再运行一套独立算法的严格高尾积分、两个独立整窗标量、
较低 Z 域、完整遗漏素数幂及真正遗漏的大素导子反控。

应得到主付款688923188和最终224202273929598。

## 复验最终 s=65 与附加 s=64

    python3 -B replay.py --mode final

在主链之上，认证并解开固定 SHA 的M1源包，重建K42；复验尺寸分段尾、
两个独立装配、inert cyclotomic预算、新对角、真实后验、两个物理端点、
共同指数复合反族，以及正gcd桥log平方障碍的原导子有限控制。应得到：

- s=65：付款527435287，最终224202112441697。
- s=64：付款746693290，最终224202331699700。

日志写在replay_output，逐项退出码和实际命令耗时写在receipt.json。
这些命令耗时只说明复验运行时间，不是整个研究的净时长。

## 再跑生产参考实现的两次左矩形积分

    python3 -B replay.py --mode full

这补跑459格精确Fraction积分，数学上与独立凸梯形实现不同，可能较慢。
其高尾上界应分别为848909291/10^24和880262362/10^24，均含所有遗漏幂。

## 最小人工审查顺序

1. tail_obstruction/STRONGER_COSET_CONSTANTS.md，并连同完整辅助多项式证明。
2. q1_research/FULL_HIGH_TAIL.md：有效坐标、下长方体比较、全cofactor及幂。
3. boundary_payment/LOWER_DOMAIN_S65_AUDIT.md：实际whole window和N_X。
4. conductor_mechanism/POSTERIOR_ENERGY_SIGNED_TAIL.md 与尺寸分段证明。
5. conductor_mechanism/EQUAL_LABEL_DIAGONAL_AUDIT.md：literal重数与1/X归一化。
6. 若验s64，再审Fourier端点、inert cyclotomic与PREFIX_DOMAIN文件。

主链、各个增强、未入账工具分别保留，不应读取一个旧中间receipt后
误认为它是最终尺寸分段receipt。
