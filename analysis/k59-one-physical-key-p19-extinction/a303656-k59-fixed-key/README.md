# K5(9) 单物理键的 21 节点复验

固定 index 14、j=9、twist=1、x0=1、alpha=(1,47,9,0)。冻结图 188cc9d9d9ebe5914968ccee5ed25711aa604321b49095474631ff806267c4d0，原点 (6,5,0,...)。键为 (7060,14474,13859,13109,1292) mod 11⁴。

```sh
cd /workspace/scratch/dc076fb1d8af/a303656-k59-fixed-key
sha256sum -c SHA256SUMS
python3 -I -S -B verify17.py
python3 -I -S -B verify18.py
```

依赖同级目录 ../a303656-second-ordinary/frozen-1257。原入口 source17.py 固定为 96dd3134e583a8f1562da74a92ccfed4672ab8a7c11adf0758fe37eed4cfdc31。冻结清单固定为 62ce5406cdc213a9ad78229c3d61051fada914afc21ef84d31f9f4b472e56f63，逐文件校验 frozen/。replay17.txt 和 replay18.txt 保存 33 行双评价器的真值控制。

原自由坐标对本键上的变化含 p⁶，单位消元后的三次及以上系数含 p¹⁸，故两层共用 21 个二次节点。以 p=11、v=v*+p⁴z。原始剩余第 14、15 行用 H1=R14/p⁹、H2=(R15−6pR14)/p¹¹ 归一。z0,z4 的首位子式行列式为 2 mod p。

令 z1=a,z2=−a−2b+ph,z3=b。旧尾门为 (2h+a+8b+3)²+6=0 mod p，故 y=4 或 7。各支保留整数 h=6y−18−6a−48b+pk。第十八层对 y=4 给 9+8a+6b+5k，对 y=7 给 1+7a+6k。其余三尾行在两支上逐系数为零。

计数用 v mod p^(L−2) 和固定的 v mod p⁴。L=18 时五个 z 各十二位。三个自由坐标共 36 位，依序锁定 z2 的首位、h 的旧首位和 k 的首位。在每条指定支内有 p³³ 个自由选择。两条正规门分别锁定九位、七位，两个枢轴合计剩八位，所以每支 p⁴¹ 个原根。L=17 时只锁定前两位，总数为 2p³⁹。范围仅为该字面物理键。
