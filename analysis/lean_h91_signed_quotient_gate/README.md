# 有符号商坐标中的同余门与奇壳计数

独立的 Lean 4.28.0 Std 平面源码。包含与 [#3096 固定版本](https://github.com/Samsen879/a303656/tree/8ae1e5e9cf1c18e285623885e9e871773fdf200c/analysis/lean_h91_signed_affine_lift) 字节一致的同余和有符号端点基础模块。核心在 `SignedGate.lean`，可选的计数关系在 `ShellCounts.lean`。

## 接口

设物理地址为 `k=a+m*t`，门为 `k≡r (mod n)`，且 `m,n>0`。令 `g=gcd(m,n)`，`M=m/g`，`N=n/g`。

- 若 `g∤(r-a)`，门无解。若整除，门精确化为 `M*t≡(r-a)/g (mod N)`，并且 `M,N` 互素。
- `N=1` 时，所有商坐标均通过相容门。否则，校验给定逆元 `i` 后，唯一商类为 `t≡i*(r-a)/g (mod N)`，其中先做已证精确的除法 `(r-a)/g`，再乘 `i`。逆元错误报告为失败，gcd 不相容报告为确切的零。
- 闭物理区间 `[L,U]` 精确拉回 `[ceil((L-a)/m), floor((U-a)/m)]`。对闭商区间 `[l,u]` 内的类 `s mod N`，计数为 `max(0,floor((u-s)/N)-floor((l-1-s)/N))`。跨零、负起点及反向端点都使用整数欧几里得除法。

`checked_count_sound` 证明成功返回的数值等于无重复的实际物理命中列表长度。计数路径只计算 gcd、商和余数。规范列表只用于给出精确语义。`accepts_one_class` 把相容交集写成一条新的物理同余进程，可供下一道门继续使用。

`shell_count` 给出精化子集的父减子计数。`cross_shell_counts` 给出交叉重叠的加法式容斥。若 `C⊆P`、`D⊆Q`，则
`|(P\C)∩(Q\D)| + |C∩Q| + |P∩D| = |P∩Q| + |C∩D|`。

## 控制与范围

小型非互素控制在闭区间 `[-29,31]` 得到 `[-29,1,31]`。截短右端点会移除 31。不相容的 gcd、错误逆元和反向区间分别有独立控制。

来自 [#3089](https://github.com/Samsen879/a303656/pull/3089) 和 [#3096](https://github.com/Samsen879/a303656/pull/3096) 的 823 单分支使用父类 `9999385 mod 69764887` 与子类 `777413142 mod 57416502001`。深一门 `42 mod 103` 拉回模一，`77 mod 103` 门不相容。填充窗口的父类商区间是 `[-5,4]`，四层门要求商余数 11 模 823，因此该几何父壳单分支的父减子计数是 10。Pell 来源中这些类的身份、其余门和整个 C++ 实现留在外部。

## 冷复验

应用平面补丁后运行 `bash replay.sh`。使用附带 Elan 标记，或通过 `LEAN` 指定 Lean 4.28.0 release 二进制。脚本验证源哈希，创建新的编译目录并审计 25 个声明。

可选的 823 数据重放只读取 #3096 固定版本目录中的 `Native823Data.lean` 和 `AffineCycleChecks.lean`，核对原始字节并提取这几个已归档常数。

```sh
set -o pipefail
python3 -IB extract823_gate.py SOURCE_3096_DIR | cmp NativeGateData.lean -
```
