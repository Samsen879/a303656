# X5 复现

在包含本目录交付物的干净 checkout 中运行以下命令。本次在 Linux x86-64 上使用 Bash 5.2.37、Git 2.56.1、Python 3.12.16、NumPy 2.3.5、GNU `cmp` 和 g++ 14.2.0。Python 需要 3.12 或更新版本，以支持按数据过滤解开 Git archive。

```bash
cd analysis/wave3/X5
sha256sum -c SHA256SUMS
bash make_ppm.sh > /tmp/x5-replayed.csv
```

本地交付目录对应 `wave3-deliverables/X5`。默认只读获取 `inputs.lock` 中的精确 Git SHA，在临时目录展开文件并验证 SHA-256，然后按顺序运行原命令。GitHub 账号需要拥有读取源仓库的权限。也可将 `X5_SOURCE_REPO` 设为已经拥有所有固定对象和 blobs 的本地仓库绝对路径，在无网络环境运行。

```bash
X5_SOURCE_REPO=/absolute/path/to/a303656 bash make_ppm.sh > /tmp/x5-replayed.csv
diff -u <(cut -d, -f1-4 results.csv) <(cut -d, -f1-4 /tmp/x5-replayed.csv)
```

`runtime_s` 是单阶段原始程序、输出读取和比较转换的墙钟耗时，不含 Git 获取与哈希检查。正常运行时退出码 `0` 表示全部匹配，`1` 表示发现数值不一致，`2` 表示目标阶段阻塞。CSV 逐行输出到 stdout。原命令失败时，stderr 保留失败命令及其输出。在首个 `NO` 或 `UNKNOWN` 处结束。

## 冻结源程序

`inputs.lock` 中的 `cwd` 相对于临时目录的源码根。`$REPO` 由脚本替换成持有精确 Git 对象的仓库路径。

| 目标 | 源目录 | 本次完整复验耗时（秒） |
| --- | --- | --- |
| #166 | `analysis/squarefree_zero_665` | 49.123 |
| #238 | `analysis/r12_joint_phase_228ppm` | 11.345 |
| #1529 | `analysis/crt-three-row-all-physical-addresses` | 71.047 |
| #2056 | `analysis/analysis/pro_all43_strict_asymptotic` | 17.770 |

耗时取自一次干净临时仓库的完整复验。机器繁忙时，#1529 单步实测约 4 分钟。

启用 Python assertions。以下是每个源码目录内执行的精确计算命令，最后一组的 `cmp` 先核对 #1592 的冻结输入。

```bash
# #166
python3 -B replay_665.py

# #238
python3 -B verify_228.py "$REPO"

# #1529
OPENBLAS_NUM_THREADS=1 python3 -B -I all_project379.py \
  ../a303656-zero-event-paid-seven-two-row-capacity/pair379.py \
  ../a303656-zero-event-paid-seven-actual-phase-winner/phase379.py \
  ../.r12_weighted_integration/replay.py

# #2056
cmp slice-totals.json ../../multiplicative-order-double-exponential-threshold/slice-totals.json
g++ -O3 -std=c++17 marker.cpp -o marker
./marker
OPENBLAS_NUM_THREADS=1 python3 -B -I replay.py
```

## 输出转换

- #166 的 `exact_upper` 为下列有理数。用整数除法计算它乘以 `10^9` 的 ceiling，对应 `664964/10^9`。
- #238 取 `global, worst at 10^18:` 后的两个整数，依次对应总体和最坏固定切片。
- #1529 的 `bounds` 和 #2056 的 `strict asymptotic ceilings` 使用 `10^-18` 概率网格。第一个整数除以 `10^12` 后直接写为 12 位小数的 ppm。

```text
125153199330917264898206693148275436303037894650732399327457089031234326753813/188210530259122869760000000000000000000000000000000000000000000000000000000000000
```

另核对冻结的 #1592 表在 216 个切片上的全体分数和 `155940044968311763172`、最大切片分数和 `730590323972772871` 及最坏切片 `71,179` 与 #1529 实测输出相同。

Independent second replay from the exact pinned Git objects produced
the same five numeric values, byte for byte after excluding wall time.
The additional runtime-bearing diagnostic is retained in root-results.csv.
