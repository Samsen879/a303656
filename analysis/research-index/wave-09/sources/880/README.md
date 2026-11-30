**\(\lambda=4,7\) 两支都在 \(11^{20}\) 整支灭绝。** 在覆盖两支的整数截面上，原第 29 行的下一位恒为 2，原第 30、31 行的下一位恒为 0。结合第十九层对其余八支的否决，固定源图交点 \((6,2)\) 的第二十层原坐标根数为 **0**。

范围仍是 index 14、\(j=9\)、twist one、\(x_0=1\)、标签 \((1740,1722,1688,1362)\)、\(\alpha=(1,47,9,0)\)、首位键 \((8,10,3,0,5)\)、未约化中心 \(X=(41,32,3,0,5)\) 和截面索引 \((4,6,1,0,\ldots,0)\)。这个结论限于该源图。 [冻结源图 #839](https://github.com/Samsen879/a303656/blob/dd794f641d1804f32b78d16e15cf6cea6e12ca3d/analysis/index14_j9_p17_two_blocks/replay9_p17.py)

### 整支否决与精度

设 \(p=11\)，原行从零编号。在每支的第十九层门上，先沿 \(z_8\) 解原第 28 行，再解单位门的 \(z_{23}\)。余下 22 个场参数，加入四个 \(p^{10}\) 的 \(\theta\) 位，得到 26 参数截面。用 \(u\) 的 \(p^{12}\) 正规修正恢复前驱枢轴后，逐系数得到
\[
(Q_{29},Q_{30},Q_{31})=(2p^{15},0,0)\pmod{p^{16}},
\qquad Q=F_{\rm tail}/p^4.
\]

四个下一 \(\theta\) 位在 \(u\) 中的增量均含 \(p^{12}\)，正规方向的下一位含 \(p^{13}\)。逐系数检查了这些方向保持三条原尾行，且正规方向在剩余枢轴上有单位斜率。由于二次增量已经在模 \(p^{16}\) 下消失，方向检查覆盖任意高位组合。所以每个可能的孩子都满足 \(F_{29}\equiv2p^{19}\pmod{p^{20}}\)，整支均被否决。

本层在 \(v\) 中保留九次、在 \(u=(v-X)/p\) 中保留六次。源 \(u\) 中次数 \(d\ge2\) 的系数带 \(p^{3d-4}\)。沿 \(v=X+pte_0\)，直接用原尾六行的第六差分除以 \(6!\)，得到
\[
p^{18}(81,92,41,113,4,92)\pmod{p^{20}}.
\]
该六次项的 \(p^{19}\) 位为 \((7,8,3,10,0,8)\)，确实需要保留。这里六行按 \(14,15,28,29,30,31\) 排列。

### 完整复验

保存下面整段为 `replay9_p20.py`。无须手改前驱。该脚本校验上一轮交付的完整 p19 启动版，随后由其入口校验 p18、p17、p16、p15 四个冻结文件。`D` 仍是已组装的 #771 算术栈。该完整启动版在终端运行至退出码 0。 [#853](https://github.com/Samsen879/a303656/blob/97287deacad4d04170515a453bd204f75fef8ebf/analysis/index14_j9_p18_hyperbola_branches/replay9_p18.py) · [#833](https://github.com/Samsen879/a303656/blob/31c36260cb30fd91de4d8035531cba12510c4f3d/analysis/index14-j9-p16-two-line-slope/replay9_p16.py) · [#823](https://github.com/Samsen879/a303656/blob/7896126c753d181471896daba44da1cdc436b488/analysis/index14-j9-p15-two-surviving-lines/replay9_p15.py) · [#771](https://github.com/Samsen879/a303656/tree/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts)

```bash
python3 -u -B replay9_p20.py p19.py p18.py p17.py p16.py p15.py "$FIXED_771_STACK"
```

发布版额外断言两支的整系数尾行和联合账本 SHA。

完整启动版见 `replay9_p20.py`。

### 终端回执与原坐标控制

```text
TERMINAL20 4 [[(0, 8354496338831302)], [], []]
TERMINAL20 7 [[(0, 8354496338831302)], [], []]
ROWS20 ca0dda47a3a04786c3818189e51cf82a2fea4c9cccb17b558494acb1bc4e736b
```

`8354496338831302` 等于 \(2\cdot11^{15}\)。`RAW20` 同时输出各点的完整 32 个原整数坐标。稀疏复验重现了同一对坐标。我又以独立有理数卷积核对两点的全部 33 行和 32 个原坐标顶位单位方向。两点都通过 \(11^{19}\)，第 29 行进位均保持为 2，原秩及增广秩均分别为 27、28。

| \(\lambda\) | 非零原行下一位 | 原坐标 SHA-256 |
|---|---|---|
| 4 | `{14: 5, 15: 1, 28: 4, 29: 2}` | `826303deebddd7acd14a7f8e8460aada5c2ba688a4f6fc610223c4a172e83795` |
| 7 | `{14: 10, 15: 5, 28: 10, 29: 2}` | `78d76f2871d3d3ed0e1037e5afa48cb000bfc4305b5c4ad138e2f2956e7e2449` |

该交点在第二十层无剩余分支。 
The exact p19 input is the [immutable #876 wrapper](https://github.com/Samsen879/a303656/blob/b08c3eadf936b39021a070503f56cab9a1d895d0/analysis/index14_j9_p19_two_surviving_branches/replay9_p19.py). The release replay exited zero and returned the coefficient digest shown above. Run `python -I -S verify_raw.py` with the included output for direct independent original-coordinate checks, including every unit digit direction. This completes only the specified source chart, not the whole j9 parent or every gauge.
