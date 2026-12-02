# Monomial-normalized Vandermonde capacity for the exact L20 window

两套冻结标尺的严格复跑均通过。对每个实数 $X\ge 2^{2^{30}}$，新的物理矩整窗上界为 **$8.8850775583536412\%$**，较上一轮低 **$0.9571186521179423$ 个百分点**。安全矩上界为 **$8.8882893306175443\%$**。两套都使用指定的 $2.008\,s^{3/2}$ 容量。

| 账项 | 上一轮 | 本轮 |
|---|---:|---:|
| 全尾非零位移项，$10^{-24}$ 刻度 | 668428397122488758 | **520522826945108015** |
| 完整遗漏尾付款，$10^{-24}$ 刻度 | 700506688793933886 | **552601118616553143** |
| 高导子整窗付款，$10^{-18}$ 刻度 | 52527249653809667 | **42956063132630244** |
| 安全矩整窗上界分子，分母 $10^{18}$ | 98454079827354866 | **88882893306175443** |
| 物理矩整窗上界分子，分母 $10^{18}$ | 98421962104715835 | **88850775583536412** |

完整 $Q,Q_I$、带原重数的物理端点 $X-\sigma,2X-\sigma$、实际整数分母 $\lfloor2X\rfloor-\lfloor X\rfloor$、signed 尾、所有混合余因子与高幂，以及全尾另外三项付款均沿用冻结证书。

### 归一化 Vandermonde 的独立核对

令 $u,v>1$ 为乘法独立整数，$A=\log u,\ B=\log v,\ R=\sqrt{3sAB}$。取边长 $I=\lceil R/A\rceil,\ J=\lceil R/B\rceil$ 的指数矩形，点数 $N=IJ\ge3s$。对每对不同的点，把差除以公共单项式 $u^{\min(i,i')}v^{\min(j,j')}$。对所有 $p\nmid uv$，这保持素数赋值。乘法独立性保证归一化差非零。

写 $x=A(i-i')$、$y=B(j-j')$。归一化差的对数至多为
$
\Psi(x,y)=\max\{x_++y_+,(-x)_++(-y)_+\}.
$
同号时它取绝对值之和，异号时取两者最大值。两个独立的、区间长为 $R$ 的对称三角差，给出的条件均值分别为 $2R/3$ 和 $7R/15$。后一值由
$
\int_0^1\bigl[1-(2t-t^2)^2\bigr]\,dt=\frac7{15}
$
得到。两种符号各占一半，因此平均是 $17R/30$。

用 $i=\lfloor I U\rfloor$ 与连续的 $RU$ 耦合，每个端点误差至多 $A$，另一轴至多 $B$。$\Psi$ 对两坐标的 $\ell^1$ 距离是 1-Lipschitz，所以整数平均至多为 $17R/30+2(A+B)$。同一点在平均中记零。

若 $h_p=|\langle u,v\rangle\bmod p|\le s$，矩形点至多落入 $s$ 个剩余类。碰撞给出的赋值下界是 $N(N-s)/(2s)$。把对数上界除以它，使用 $Ns/(N-s)\le3s/2$，得到
$
\sum_{\substack{p\nmid uv\\h_p\le s}}\log p
\le \frac{17}{20}\sqrt{3AB}\,s^{3/2}+3(A+B)s .
$
对 $u=3,v=5,\ s\ge27225=165^2$，用 $\log3<1099/1000,\ \log5<161/100$ 后，$2.008$ 的护栏可直接用有理平方比较验证。

**另外得到一个更强的可移植版本。** $\Psi$ 是凸函数。在每个离散端点加独立均匀的单格扰动，条件期望仍是原离散差。Jensen 因而直接把离散平均上包为边长 $IA,JB$ 的连续平均。将两边重新缩到 $R$，每轴平均代价至多为边长差的三分之一，因为 $\mathbb E|U-U'|=1/3$。这样 $2(A+B)$ 可降为 $(A+B)/3$，容量上界变为
$
\frac{17}{20}\sqrt{3AB}\,s^{3/2}+\frac{A+B}{2}s .
$
同一域内可取 $1.967\,s^{3/2}$。本轮整窗分子仍由 $2.008$ 得出。

### 共同分位与真实最大阶退款

保留上一轮的
$
A(t)=\max\left(27225,\sqrt{t/(17/50)}\right),
$
并在基准积分和退款积分中**同时**改用
$
J(t)=\max\left(A(t),(t/2.008)^{2/3}\right).
$
独立粗左矩形上和给出 `526046053186634852`，严格低于所给的 `526058242526657228`。用于整窗账本的冻结细网格给出 `523512576950895598`。两者均为扣除退款前的 $10^{-24}$ 上包。

仍按实际 $m=\max(a,b)$ 截层。若 $x=J(t)\in[jH,(j+1)H)$，其中 $H=27225$，则在 $A(t)\le M<x/j$ 的截层内，$h/m\in\mathbb N$ 强制联合阶下分位跃到至少 $(j+1)H$。在相关范围内 $t=2.008x^{3/2}$。退款为正要求 $A(t)<x/j$，因此必要条件是
$
j^4\left(\frac{2.008}{17/50}\right)^2<(j+1)H .
$
该条件从 $j=10$ 起失败，且 $j^4/(j+1)$ 递增。九个可能付出正退款的带全部定向计算，合计向下取整 `2989750005787583`。从新的细网格上包扣除此数后，得到表中的非零位移付款。



### Reproduce

Use the exact replay tree from [#2556](https://github.com/Samsen879/a303656/pull/2556), head `cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c`, with its upstream byte-pinned dependencies (recorded in the #2556 README). Put the pinned `replay_L20_order_gap.py` and transitive replay drivers under `a303656-stage-L20-ranked/` with their original names and retain the same frozen upstream assets. Then run `python3 -I -B replay_L20_normalized_rectangle.py . full` from the parent directory of `a303656-stage-L20-ranked/`, where `replay_L20_normalized_rectangle.py` refers to this PR's driver (adjust its path as needed). The driver checks its parent SHA before replacing any accounting constants. The 1.967 improvement is a separate proved capacity inequality; it is not the coefficient used in these computed whole-window figures. Neither figure measures how much of the original conjecture has been proved.

