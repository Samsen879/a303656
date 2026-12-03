# D13 原始 fixed-U 74 键的历史接桥

独立源码增量，依赖有限账本基线、#3134 及 #3144 三个已核补丁。范围固定为原 receiver U=1694572635、j=9、低 s、原 N 与原有符号高度。没有运行 stock、GCD 或原生程序。

## 74、50 和 38

原始键来自 [#2757 已固定的压缩投影](https://github.com/Samsen879/a303656/blob/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window/inputs/qp3_cross_phase_receipt.json.xz) 的 windows。37 个 s 按源顺序各有 tag=1 与 tag=17。原始压缩与解压 SHA-256 分别为 c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144 和 82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034。投影的键序和第九层计数逐行等于 [#3021 的 scope.json](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/scope.json) 中的键和 before。

| 档案位置 | 退役 | 存活 |
|---|---:|---:|
| 原始投影 | 0 | 74 |
| #3016 接手 | (1,17) 一键 | 73 |
| #3021 转移 | 5 个原投影零键、14 个转移键 | 54 |
| #3024 和 #3027 合并 | (633313,17) 一键 | 53 |
| #3031 | (1268081,17) 一键 | 52 |
| #3033 | (1260097,1) 和 (1260097,17) | 50 |
| #3035、#3038、#3041、#3044、#3048、#3052、#3056 | 12 个真实退休键 | 38 |

#3021 的 14 个转移退休是 7 个 block31 和 7 个 blocks30_33。原投影零的 5 个键是 (193,17)、(577,1)、(577,17)、(6529,17)、(55777,17)。#3024 只排除了 singleton 子支，#3027 才连同该支得到整键。#3035 的 scope_map 是 50 个键的工作清单，按 (signed_addresses,key) 排序，含未测试键。#3035 的两个 count-only (951473,1)、(951473,17) 仍存活，直到 #3038 才退休。

Lean 按原始源序核验 74→38，再以 priority_seam 证明过滤得到的 38 键和现有 NativeData.initial 是同一签名集的不同排列。提取器独立重建 #3035 的优先级键序，过滤后与基线及其有序 SHA `236bfce76d06a87964aa51ddc761405a3eab0fa46dd1f112d9990244ec8094cb` 对齐。original_partition 合成结构上的 74→2，72 个退休键各出现一次，余表仍是 (17,17)、(1,1)。

## 仍需供应的命题

- SourceCoverage 要求每个所指 fixed-U 扇区的真实 eligible 见证都能落入该 74 键中，并满足所落键的原候选谓词。哈希核验和有限表键数均不给出这个数学覆盖命题。
- Certified cert NativeEarly.stages 和 Certified cert FrontierChecks.through3144 要求各退休键的独立证书。对应 sound 要证明同范围、同完整键没有真实见证。#3016 的整窗 stock 排除、#3021 的五个必要投影空结论和十四个覆盖转移、#3024/#3027 的两个分支、后续逐键 stock 排除各有自己的证书边界。
- 最后两键尚未闭合。本增量给出条件下的 eligible_witness_reaches_two，不使用终止收据，也不扩大到任意 D13。

反控保留 (1,1) 和 (55777,1) 的原签名，分别拒绝把 #3016 改退 (1,1) 以及拿 #3024 单支收据冒充 #3027 整键收据。直接把原序 38 键声称为优先级顺序也会失败。

## 复验

在空目录依次应用 D13-finite-stock-ledger-lean.patch、D13-stock-ledger-resume-3134.patch、D13-stock-ledger-resume-3144.patch 和本补丁。运行 bash replay-original74.sh。脚本验证四组哈希清单，以 Lean 4.28.0 Std 冷编译并审计 12 项新增声明及 47 项依赖声明。

ORIGINAL74-PINS.tsv 的三列为目标文件名、SHA-256 和不可变公开 URL。把文件放入平面目录可复验源提取。以下操作仅下载并解码固定档案。

~~~sh
mkdir -p inputs
while IFS="$(printf '\t')" read -r name digest url; do
  curl -fsSL "$url" -o "inputs/$name" || exit
  printf '%s  %s\n' "$digest" "inputs/$name" | sha256sum -c - || exit
done < ORIGINAL74-PINS.tsv
set -o pipefail
python3 -IB extract_original74.py inputs NativeLedgerData.lean | cmp NativeEarly.lean -
~~~
