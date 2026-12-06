# Exact original-row vetoes for another 88 active native j9 first keys

This is the extension of #947's eleven thin keys in another eight literal groups. The complete independent replay exited 0, exact normalized SHA-256 `e97f30b940061047fd352c4a35d77c3ac8328d1b85fef431b96bb57a40dfdebb`, exact stdout `d03f24e2d07c6d09b45ea1a2e361c3fc92238726614e4d304b76742e657e8ad0`. A separate rational original-row check verified eight raw controls, every final-direction invariance, and ranks 27/28. Use `python3 -I -S -B raw_thin88_verify.py thin88_keys13.out` after the full replay. The 99 total extinct keys are in one fixed gauge. No extrapolation to remaining keys or true integer existence.

**原第 29 行证书扩展到了另外 88 个薄键。** 在固定的 index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)、原标签 \((1740,1722,1688,1362)\)、父参数 \((1,47,9,0)\) 下，对每个
\[
c\in\{1,2,3,5,6,8,9,10\},\qquad i\in\mathbb F_{11},
\]
取首位键
\[
(i,\ c-i,\ 3+3c-4i,\ 5-2c-3i,\ 5)\pmod {11}.
\]
每键有 \(11^{30}\) 个 \(11^{12}\) 原坐标根，恰进入一张 12 变量、正规秩 \((1,0,1)\) 的候选图。88 张图全部在 \(11^{13}\) 排除。

| \(c\) | 1 | 2 | 3 | 5 | 6 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 该族十一键的共同 \(F_{29}/11^{12}\bmod11\) | 10 | 2 | 10 | 10 | 3 | 2 | 8 | 6 |

与上一轮已复算的 \(c=0\) 十一键合并，\(e=5,\ c\notin\{4,7\}\) 的 99 个薄键都已在 \(11^{13}\) 排除。本次结论不延伸到尚未处理的 20 个活键或其他 gauge。

### 覆盖整张图的原行证书

冻结的 27 枢轴图留下原尾行 \((14,15,28,29,30,31)\)。我对每张图收集了归一化尾包的所有非恒定系数，以及四个下一 \(\theta\) 位和末级 \(B\) 枢轴位引起的所有系数变化。这些向量的张成空间逐图都是三维，且第 3 个坐标恒为零，坐标从零起算。常数向量的第 3 个坐标就是表列值。

计算使用 \(Q=F_{\rm tail}/p^4\bmod p^9\)，\(p=11\)。原截面 \(V\) 对 \(\theta\) 为仿射，这一点逐图检查。下一 \(\theta\) 位的改动在 \(U\) 中至少含 \(p^5\)，末级枢轴改动含 \(p^7\)。二次及更高反馈消失于当前精度，所以逐方向的系数检查覆盖任意组合。这样得到的是整个旧图上的必要条件，而非某个原坐标点的最高位失败。逐行证书回放直接跳过新的投影门求解。另一个完整投影门求解也对 88 张图逐键得到零根。

```text
88 键原行证书账本  e97f30b940061047fd352c4a35d77c3ac8328d1b85fef431b96bb57a40dfdebb
88 键全门复核账本  414f31304517a1c3174e63a2f341c35144453b2142e1939ab22a51a3c810db88
```

### 原 33 行对照

两个新对照均通过全部 33 行模 \(11^{12}\)，并经独立有理数卷积复核。原第 29 行在全部 32 个最高位方向上的斜率为零，原 Jacobian／增广秩为 \(27/28\)。下面的程序打印各族 \(i=0\) 对照的完整 32 坐标和所有非零进位。

| 实际首位键 | 未约化 \(v\) | 原第 29 行进位 | 原坐标 SHA 前缀 |
|---|---|---:|---|
| \((0,2,9,1,5)\) | `(313013239,2993190,680,89,104)` | 2 | `a53837d406ae770d` |
| \((0,10,0,7,5)\) | `(995165853,1644829,539,95,16)` | 6 | `c7d9c9f798f7dd98` |

### 完整行证书复验

保存为 `thin29.py`。默认跑全部 88 键，也可在目录参数后追加如 `2,10` 来复跑指定族。完整运行已到退出码 0。[冻结 #771 算术栈](https://github.com/Samsen879/a303656/tree/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts)

```bash
python -u -B thin29.py a303656-codex-audit/evidence/771
```

