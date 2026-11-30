# K5(7) 十一图模 11¹⁶ 合并审计

固定 index 14、j=9、twist=1、x0=1、alpha=(1,47,9,0)。图号从零开始。summary.json 列出分图实际键摘要。holes.json 收录第七图所有 112 个未达五维键，普通 22 个、零地址 90 个。另十图各有 14,641 键，第七图有 14,529 键。全部实际键数 160,939，原坐标根数为 341·11³⁹。

```sh
cd /workspace/scratch/dc076fb1d8af/a303656-k57-merged-audit
sha256sum -c SHA256SUMS
python3 -I -S -B verify.py --atlas-only
python3 -I -S -B verify.py 6
python3 -I -S -B verify.py
```

无参数入口重跑十一图。第七图模式核对存档缺键文件，完整模式还验分图账本摘要及跨图无交。可用 `verify.py 6 --export-holes PATH` 显式导出一份缺键文件，默认入口只读。两类键均用字面 v mod 11⁴ 全部坐标比较。范围是十一张指定图。

覆盖来自逐图的 121 个冻结地址、20 条普通单位门、一个交点零门和原高位权重。对通过地址用真实 0…10 数字槽生成像，保留代表并重构原式。收据保留真实 p16 正控及两个缺键集的摘要。

依赖相对本目录的同级冻结工具：

- ../a303656-ordinary-transport/verify.py
  60531b716921d03fab73f0dbf7e14a970123bd8fce7ad5c0993dd05f275e8c84
- ../a303656-zero-transport/motion.py
  e3a07d3ee1603576a7196caacc02d42c21417307793031026e575545aa7598e0
- ../a303656-second-ordinary/frozen-1257/SHA256SUMS
  62ce5406cdc213a9ad78229c3d61051fada914afc21ef84d31f9f4b472e56f63
