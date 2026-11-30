# A303656 K5(7) 第二图普通地址离线复验

入口用 Python 3.10+ 的标准库，不联网。只验证第二图 `c68ac248422db49a5ae86529fd9b936e1ac095c6c145558dd8e8f972f0a1594a` 的二十个普通地址。

```sh
python3 -B verify.py
python3 -B verify.py --keys physical-keys.json
sha256sum -c SHA256SUMS
```

两条入口命令均重新生成模 11^16 的 21 个代表、检查旧图合法参数及重定心，重新插值 252 个源节点，验证二十址的参数系数和两条原 33 行控制，并按系数生成 13,310 个互异物理键。加 `--keys` 才写排序键的 JSON 文件。物理键全覆盖来自首位参数像和系数证明，逐原式检查的是代表及控制点。

## #1257 冻结依赖

`frozen-1257/` 中所读的文件均按字节复制自本地公共快照
`a303656-codex-audit/updates/wave-64/sources/1257/`：

- `source16.py`、`source17.py` 分别是旧图重放和原方程插值的基底，实现为内存补丁，文件原字节保持固定。
- `REPLAY.txt` 只用来读取首图的 21 个旧中心并核对交集。
- `frozen/` 内的 Python 源、冻结目录和许可。原 #1257 清单也保留。
- SHA256 详见本包 `SHA256SUMS`。关键摘要如下。

| #1257 文件 | SHA256 |
|---|---|
| source16.py | 75ff2d2a770d5bda3b90e2ef5ecb05d2fa6cbcef42b10980e7005f9813e0d874 |
| source17.py | 96dd3134e583a8f1562da74a92ccfed4672ab8a7c11adf0758fe37eed4cfdc31 |
| REPLAY.txt | 0acaefea49820325a6f15a0cd7d157a3928aff8e24ba1722d7521a9ef84ab1d7 |
| SHA256SUMS | 62ce5406cdc213a9ad78229c3d61051fada914afc21ef84d31f9f4b472e56f63 |

## 数学证书和范围

物理参数为 v mod 11^4，普通轴两两配对成十个互斥陪集，每个 1,331 键。合法旧截面经两条单位门消去后，低位运动生成这两个独立参数。对所有形式参数逐系数检验原行 28、29 的组合与归一门。两条首位门在普通轴没有共同零点。两个控制都满足全部原行模 11^16，模 11^17 唯一非零行是原 29，两个增广秩均为 28 而原秩均为 27。见入口输出中的 `RAW_CONTROL`。

期望参数系数摘要 `96a7138244e9d5f0793f0a9c2ec99688f67f19c95bebc7b600c98aad0f585ea2`。
排序后的物理键摘要（Python repr）是 `53aa39f104be7e8003cd089f2717aa8fbdaf4b3a98cf444da3bc00716600896b`。

## 第二图零地址对照

独立入口 `python3 -B zero_compare.py` 不重跑普通地址。它用同一 #1257 原评价器重建模 11^19 的 462 个源节点。第二零陪集在新中心的参数为
`w=I+9J-4`、`Y=a+8b+2h+8J`（模 11）。模 11^17 门为
`Y^2+2w(w+2)`。模 11^18 的十支仿射门重新计算；首图常数不能直接搬用。
解完旧门后，模 11^19 的原行 29 进位与首图相同：
`5+3w(w+2)+5(w+1)Y`，在旧零集上恒非零。
该脚本同时核对 1,331 个零键、与十一旧角球的交集及两个实际原式控制。

The generated key list is omitted from this patch; use `--keys physical-keys.json` to regenerate it. Together the ordinary and zero results close this fixed second chart at the least uniform endpoint 11^19. Evidence covers actual p18 roots in the zero coset. No conclusion is made about additional charts or keys.
