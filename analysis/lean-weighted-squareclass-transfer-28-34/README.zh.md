# A303656 原菜单平方类转移

冻结基线为 `Samsen879/a303656 @ 21ca85cc4eb2058ea165ceedabeb60425532a54d`。
本包由三个 Lean 4.28.0 模块组成。通用模块只导入 Std。原菜单实例依次导入通用模块及前一原菜单实例。

## 精确量词与代数

`SquareclassTransfer.weightedTransfer` 对任意
\(a,b,m\in\mathbb N\) 与 \(n,r,s,t,A,B,u,v,x,y\in\mathbb Z\) 成立。
假设
\[
\begin{gathered}
0<m,\quad a+b=m,\quad aA=mx^2,\quad bB=my^2,\quad ar+bs=mt,\\
n-r=Au^2,\quad n-s=Bv^2.
\end{gathered}
\]
则
\[
n=t+(xu)^2+(yv)^2.
\]
Lean 在整数内核对
\[
a(n-r)+b(n-s)=m(n-t)=m\big((xu)^2+(yv)^2\big)
\]
并消去非零整数 \(m\)。自然数入口 `weightedTransferNat` 使用
\(n=r+Au^2\)、\(n=s+Bv^2\) 两个等式，避免自然数截断减法。
原菜单谓词是存在自然数 \(p,q\) 满足
\(n=3^c+5^d+p^2+q^2\)。

## R9-05 完整 7/42 层与正 Pell 子轨道

`layer28_labels` 对每个 \(n,u,v\in\mathbb N\) 成立。
若 \(n=4+7u^2=32+42v^2\)，代入
\((a,b,m,x,y)=(1,6,7,1,6)\) 得到
\[
n=28+u^2+(6v)^2.
\]
两条原标签 \((1,2)\) 与 \((3,0)\) 分别作为目标证明。
它们对应 \(3+25\) 与 \(27+1\)，没有合并标签。
完整层定理无需假设点在某条 Pell 轨道上，也允许零平方坐标。

`step_norm` 对任意自然数 \(u,v\) 检查符号展开，推出
\((5u+12v,2u+5v)\) 保持 \(u^2=6v^2+4\)。
从 \((10,4)\) 出发的 `orbit` 保持两坐标为正。
`orbit_source_rows` 与 `orbit_labels` 对每个自然数指标证明两个源等式
及两个目标标签。`target_strict_increase` 对每对 \(i<j\)
证明 \(n_i<n_j\)。前三项
\(704,67232,6586304\) 是已验证的实现控制。无限性来自严格增长定理。

## 两个原菜单控制

- **不同平方类的正控制。** \(n=16\)，源移位 \(4=3^1+5^0\)、
  \(10=3^2+5^0\)，精确残差为 \(12=3\cdot2^2\)、
  \(6=6\cdot1^2\)。取 \((a,b,m,x,y)=(1,2,3,1,2)\)
  得到目标移位 \(8=3^1+5^1\) 与平方坐标 \((2,2)\)。
  Lean 还核对两个源残差各自失败。这是独立找到的实际有限控制。
- **失败条件不足的反控。** \(n=74\) 时，移位 4、32 的残差分别是
  70、42，均不是两平方和。移位 28 的残差 46 也失败，因而两个 28
  标签都失败。Lean 同时证明移位 2 成功，见证 \((6,6)\)，并证明
  74 不满足完整 7/42 层假设。该控制准确否定只保留两行失败的弱化。

失败控制通过平方和对模 8、9 的余数检查，
再把任意自然数平方坐标缩到该模数。没有逐高度扫描。
编译日志中四个 `#eval` 输出分别是前三个轨道值、两个 28 标签的数值、
16 的三条残差、74 的四条残差。这些输出以外有对应的内核检查定理。

## 来源、独立核对和形式化边界

本地交付 `A303656_R9_05.zip` 的 SHA-256 为
`35de0a241df6e0da6a15bbef08643dc54522ba06c9e3e24554d36e242e7fad70`。
逐字节比对了该 ZIP 与已解包对应文件，以下为文件 SHA-256：

```text
305e5fe6130bc02436054952fd946e367e4abf519d43dac518d659afe99bbfcb  R9_05_REPORT.zh.md
71e7cd271a2513e77ff84f2fa2cb25a550fd768b94a5553c4dc6b02c24578120  agents/audit/PELL_FAILURE_STRATUM.md
4a9a1f5e9ebb1d79fddefb750324288d2aae9c2d7e84f4d9687cb459030e2da8  replay_minimal.py
13fafbe442f439900012c866f2acac7e31d702764d2970e881ab7a1dcae89301  PROVENANCE.json
```

另用独立整数算术核对两个转移元组、前三个轨道值及五个失败残差；
未调用旧的 replay。形式化范围止于上述声明。R9-05 对全部正 Pell
解的轨道分类、一般惰性素数赋值理论、R9-05 的其他结论和原猜想
均未在此形式化。Lean 公理审计报告只出现 `propext`、`Quot.sound`，
部分闭合等式无需公理。`by decide` 用于小型闭合目标，未使用
`native_decide` 或 `sorry`。

## 冷复验

解包后，在根目录运行：

```sh
bash replay.sh
```

若 Lean 4.28.0 不在 PATH，可用 `LEAN=/absolute/path/to/lean bash replay.sh`。
脚本验证哈希和编译器版本，再在新建临时目录编译三个源文件，并对照
`LEAN_OUTPUT.txt` 的完整输出。核心命令为：

```sh
LEAN_PATH="$PWD" lean -o SquareclassTransfer.olean SquareclassTransfer.lean
LEAN_PATH="$PWD" lean -o OriginalSquareclass.olean OriginalSquareclass.lean
LEAN_PATH="$PWD" lean NativeTransfer34.lean
```

实际工具链为 Lean 4.28.0，x86_64-unknown-linux-gnu，Release，
提交 `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`。
安装使用官方 Linux 发布件，归档 SHA-256 为
`ceb3a3f844f7aebf63245e2b51c28d5b0ed38942c19f93cf3febd520302160bd`。

## 第二个真正无界的原菜单转移

`NativeTransfer34.label34` 针对另一组字面移位
(82=3^4+5^0, 26=3^0+5^2, 34=3^2+5^2)。
若 (n=82+7u^2=26+42v^2)，同一组权重给出
(n=34+u^2+(6v)^2)。
`NativeTransfer34.arbitrarilyLarge` 证明对每个自然数下界
都存在至少该大的 (n)，以及正的 (u,v)，满足两条完整源等式和
目标标签。证明从 (n=194,(u,v)=(4,2)) 开始，使用原递推保持
(u^2-6v^2=-8) 并严格增长。对这些正源坐标，两条源残差都有
奇数 7-进赋值，因为 (7) 在 7 和 42 中均恰出现一次；
这一赋值解释未单独形式化。结论不涉及一般两行失败或 70/42 的 JR4。
