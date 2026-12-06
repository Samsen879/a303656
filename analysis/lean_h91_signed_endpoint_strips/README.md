# 有符号闭区间端条增量

Lean 4.28.0 Std 平面源码。端条公式固定于 [#3114 的 b2e43d4f7e3d90df5c93cd728c35ff74d59c93f1](https://github.com/Samsen879/a303656/tree/b2e43d4f7e3d90df5c93cd728c35ff74d59c93f1/analysis/h91_frozen_thin_strip_update)。`PROOF.md` SHA-256 为 `6155ad24a71c5d6022087a23918097866fea033655d9ab1b36a721b5b83c2e44`，`h91_thin_strip_update.py` 为 `32a5c323154b502c1fa2ad3adbf52972dd42beb4b7c615c494fca8e50431e4a4`。

## 证明接口

- `difference_mem` 与 `difference_points_nodup` 证明两个闭端条恰好覆盖 `A \ B`，每个地址出现一次。空端条保留为空槽，便于用固定四槽计算。被减窗是倒置区间时，整个被减端条来自原窗。这套公式覆盖不相交、负地址、跨零和共同端点。
- `count_update` 对同一个任意可判定点态谓词 `P : Int → Prop` 给出 `新计数 = 旧计数 + 新增计数 − 移除计数`，差值为有符号整数。`delta_reverse` 证明反向的差值取负。`update_from_counts` 接受一个已认证旧计数和四项独立条带计数。
- `gateAtom` 调用经过核验的商类 floor-count，空条直接给零。不相容的整除条件给零，有效模数为一时无需逆元。在非空、相容的条带上，检查会拒绝错误逆元。`gate_atom_for_predicate` 只要求谓词和同余在当前条带上等价。`gateDelta` 用至多四个原子计算一个同余门的增量，`gate_delta_sound` 和 `gate_delta_reverse` 证明其精确性和反向结果。
- `veto_union_exact` 将候选分成通过集和 veto 并集。重叠地址只在并集里出现一次。

`AffineCycle.lean` 与 `SignedGate.lean` 是上一个签名商类工具中的原样源码，文件哈希写入 `SHA256SUMS`。上一个平面补丁的 SHA-256 为 `fe68f6986b1ce385324a4059bf035918623f3962a6a4c2bda04bd49aa5df243e`。

## 原生有限控制

固定 #3114 的 `ROOT_REPLAY.txt` 记录了将窗口两端同时向右移一格。新增地址 `865571009591549` 命中 823 和 1439 的精确三层壳，两条各命中一次，并集大小为一。离开地址 `-1134428990408452` 在这两个壳之外。内核检查两个条带实际各只有一个地址，并核验两壳模型的差值为 `-1`。`native_endpoint_transfer` 在给定原始谓词对此两点的真值后，将这个差值推广到原始谓词。

原始 H91 面板在这两个端点的完整判定来自固定的重放记录。Pell 轨道、任意条带的原生谓词对应、旧窗总数和 C++ 实现均在此证书的外部。

## 冷复验

在空目录应用补丁后运行。

~~~sh
bash replay.sh
~~~

脚本使用 Elan 工具链标记，或使用环境变量 `LEAN` 指定 Lean 4.28.0 release 二进制。它先校验全部文件哈希，再从临时目录编译和审计 29 项定理与控制，允许公理 `propext`、`Classical.choice` 和 `Quot.sound`。数值控制使用内核的 `decide +kernel`。

可选的原生常数重放读取固定 #3114 的 `ROOT_REPLAY.txt`、[#3087 的 replay.py](https://github.com/Samsen879/a303656/blob/49b636f4ecf29a4345a6c44a9f54ee54a5df1482/analysis/h91_literal_finite_parity/replay.py) 和 [#1434 的 verify.py 与 base_plane_verify.py](https://github.com/Samsen879/a303656/tree/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density)。提取器校验四份输入字节，计算两个素数在指定进入地址的三层和四层类。无需启动原生窗口程序。

~~~sh
set -o pipefail
python3 -IB extract_overlap.py SOURCE_3114_DIR SOURCE_3087_DIR SOURCE_1434_DIR |
  cmp NativeStripData.lean -
~~~
