# 工作日志（UTC，2026-12-26 起）

- 13:31–13:32　初始 work HEAD 为 5bceb98c256a54b3defd4ad80db7348511ae546a。只 fetch origin persistent/n-tail-20261213，checkout 并复核 746e4ff051208df29c8ecaf2069cc1875ced14c8，switch -c persistent/grh-20261223，按指定姓名及 noreply 邮箱设本地提交身份。工作区起始干净。
- 13:32–13:34　依次读 P00、dossier、D-CRIT、n-tail 指定资料和相关源码收据。python3 -I -B analysis/wave4/tools/test_fibrekit.py 全 15 项 PASS。加 -B 禁止在其他目录写 bytecode。确认 W5 的精确版和充分版相差至多 9.14092e-13，P208 两颗越界标签保留。
- 13:34　bash code/regen.sh 开始重建。容器内存 16 GiB，CPU 配额 4 核。两段各限 912 MiB，估每段约 100–300 秒，单段 timeout 2000 秒。编译和数据都在本目录 .work 内。
- 13:35–13:36　两段完成，各用 73.94 和 74.00 秒，峰值 770048、724680 KiB。合并为 94650316 条，SHA-256 与 P208 一致。全部大文件用 bash code/regen.sh 从本目录生成，不纳入版本库。
  - .work/rays2b.bin　ed6a2b0bfaac79a1e896e7d2460fa5b5d3ec299ce38a852d0b4b3e30e65733c0
  - .work/upper4.bin　623ddfa7cc1ba9eae03def27f142bfb571cccacf4f3de21e16012907dca27a30
  - .work/full4.bin　24ee6d76467420a27c53168a09c5a54a70d980ae530c0403fca61c00198ed1b4
- 13:36　Phase 0 切割完成。P196 的渐近解释需注意允许的 d 随 X 增长，未提前认定全范围已证。
- 13:36　Phase 0 提交 62df09944，git push origin HEAD:persistent/grh-20261223 成功。
- 13:37　独立重放 P208 的完整主表，命令见下。按原收据预估约 900 秒、峰值 501 MiB，timeout 4000 秒。只读旧代码与旧收据，临时文件在此目录。
  ```sh
  export TMPDIR="$PWD/.work" prep=../n-tail-20261213/code
  g++ -O3 -Wall -Wextra -std=c++17 -DRESIDUAL4 "$prep"/rays.cpp -o .work/rays4
  timeout 4000 .work/rays4 .work/full4.bin 4000000000 16 >.work/price4.csv
  cmp .work/price4.csv "$prep"/receipts/full4.csv
  python3 -I -B -S "$prep"/price4.py .work/full4.bin .work/price4.csv 94650316
  ```
- 13:38–13:41　开发分窗程序，先试算截至 2^24，得 206709 条、11616267 项。再对 4 个真实面板及一个混合阶形式面板逐项对照原三项最小值，四种分组门槛一致。bash code/windows.sh 的主计价开始，预计约 600–1800 秒、<2 GiB，timeout 6500 秒、地址空间上限 6500 MiB。
- 13:44　分窗全量完成，187.539 秒、270440 KiB，479667 个大组、3364779166 个约数查询、1063078989 个直接半阵项。附加标签单独检查也匹配，所有 P208 段的原价区间相交。结果 P-GRH-01。
- 13:44–13:45　用 code/model.cpp 做一次低采样试运转，命令 .work/model 20261226 1 1000 0 7 0，主模型初值约 0.013。低样本不能定量，改为 12 批分层，bash code/model.sh，三进程各计 4 批，预计每进程 200–500 秒、峰值 <1 GiB，timeout 2400 秒。
- 13:47　P-GRH-01 提交 78eddc30a。code/model.py 对照局部循环群条件概率和 71528 个原三项 min 值，PASS。
- 13:48　模型总 214800000 次。三进程 CPU 各约 189 秒。sha256sum .work/sim-{0,4,8}.csv 依次为 2ae95b08b2af2365e59d50ecdb1fad20012d77867779fb1db68fdcc6d19ff9a0、a1215e580f5be4b2df17330de9ac28b7005d34051c1fb5932810fdd45cf64336、5811d5fc0797cb4a7f5dfa1c82973f45488692edb88dea09d275179b2b4712fc。保留汇总收据。P208 原程序另一路重放 cmp 一致，642.03 秒、512768 KiB，price4.py 也还原两颗越界标签和余量。
- 13:49–13:50　主情景 .01279062，低于预算，未触发 D 档。M0 低估已知前缀，放弃裸素数密度。高 C 实测权重方差增大，保留多模型敏感性，不对无穷赋证明效力。

- 13:51　Phase 0.5 提交 f97a5d000，git push origin HEAD:persistent/grh-20261223 成功。
- 13:52–13:56　查仓库和当前 Cloud 的可用文献来源，白名单未覆盖 arXiv、数学期刊或常用原文站点，没有尝试绕过。SPLIT §1 明列 UNVERIFIED。改为从已存的 P98、P205 出发自证。基线 code 下的 coindex.py、splitting.py、weighted.py 均用 python3 -I -B -S 运行通过。P207 已有覆盖 P196 的 (F9)，按号引用。
- 13:56–14:02　先用单域的平滑 explicit formula，注意到主项仍多计分裂进 i 的部分。改在两域作差，检查 2 处的分歧和 χ4(NI) 的格积分，利用按重数包含去掉一次额外零点误差。m=1 的 Gamma 因子不同，单独积分。
- 14:03–14:04　python3 -I -B -S code/split.py 通过，见 P-GRH-03。起点只对计数有效，未把主项套到大模数。

- 14:04　Phase 1 提交 55ff5ccc2，git push origin HEAD:persistent/grh-20261223 成功。
- 14:05–14:07　与短轴估计并行准备 Phase 3 数值。直接按每条 32 字节存到 2^36 会超过 40 GiB，放弃。按 q 分段、p 差分和两半指标编码。试算 g++ -O3 -Wall -Wextra -std=c++17 code/extend.cpp -o .work/extend && timeout 180 .work/extend 4000000000 4010000000 .work/mini.pack，226173 颗，约 0.42 秒。
- 14:07　bash code/extend.sh 0 8 开始到 2^34 的算术标签。预计每个至多 2^31 宽区间约 100–250 秒，最多三进程，每个限 2016 MiB、1450 秒。回读逐行核对。大文件 .work/p*.pack 的哈希在 code/receipts/packs.sha256，按生成区间记录。
- 14:08–14:10　试验全二轴 divisor square 表的工作量。bash code/profile.sh 2 对前 101309442 条执行计数和端点核验，P208 的 94650316 条逐条相同，413 个端点实测 PASS，约 13.61 秒、33588 KiB。双轴直积查询对小 top 代价太高，先保留按阶比分组，再决定分段。

- 14:11　第一批 8 块生成完毕，72–78 秒/块，峰值单进程 1639680 KiB。bash code/profile.sh 8 估 70 秒、<1 GiB。早先一次文档写入因 JS 定界符有误未执行，修正后写入 BRIDGE.md。
- 14:11–14:12　bash code/extend.sh 8 16 开始下一批，资源限额同上。profile8 实测 43.004 秒、35540 KiB，381138900 条，1445 个边界标签 PASS。按增幅推算 2^38 全部 top 一次计价会超过 3 小时，不运行该整算。按 top 独立计数，先估每段时间和内存。2^39 估压缩数据约 27 GiB，接近全部剩余空间，暂不采用。

- 14:12　P-GRH-04 提交 9ec33ce7b。算术表有独立意义，费用尚未入账。
- 14:13–14:16　检查原价只用 W3 的限制。中等 A 能用双指标，B²≈AX 处非零交点的完整 Haar 界缺少幂节省。按共同低位切分时，单对 Stepanov 在 d≤(d,(h,g))² 区间仍可能失效。查到 P225–227 已有更强多陪集界，放弃重做单对证明，保留后续研究其行和。
- 14:15　到 2^35 的标签完成。下一步依次 bash code/extend.sh i (i+8)，i=16,24,32,40。预估每块约 90 秒，三进程同时限 6048 MiB。每批约 4 分钟。
- 14:17–14:23　改用 D-CRIT (12) 同历史真实二阶矩，高 τ 部分只付一次 inflation，避免 W8 的超大约数权。小素数幂一并做 Rankin 会在幂次方向碰到发散，改用无平方因子前缀与平方因子分开。查本地 P228、P209、P217–P235、P245–253，重用已证明步骤。没有可核对的额外外部原文。
- 14:24–14:26　完成 MOMENTS §§1–2，python3 -I -B -S code/moments.py 验五组参数与合成、真实标签。结果 P-GRH-05。

- 14:26　P-GRH-05 提交 1a89db7a3。选择比 W3 更细的每行 inflation 界，继续沿真实并集二阶矩工作。
- 14:27–14:30　先试 V=10^6，随后用 R=√V 的导数验证降至 V=360000，二进窗号取 524288，实测分数与逐行代数检查见 code/long.py，结果 P-GRH-06。对小 top 若只用一次 Chebotarev 主项无法节省，选 D/(D,A) 的光滑因子，保留全部 2-轴交叉。
- 14:30　48 块完成，sha256sum 已纳入清单。bash code/profile.sh 32 预计 220 秒、<1 GiB。分批继续 bash code/extend.sh i (i+8)，i=48,56,…,120 至 2^38，按每块约 75–100 秒、3 并发估所有批次约 2300–3200 秒，单进程限额同前。

- 14:31　提交 5caffff95。优先按 (12) 做短轴，保留完整 prime-primary 和固定 targets。
- 14:32–14:34　按 P216 的因子区间配 P-GRH-05 三、四两行，无须改动事件。先用 P-GRH-03 对 lcm 计数，完全消去 X^0.115<A≤X^(7/40)/P。对 B≥Q√(AX) 直接用短阶乘积。未把 P216 原文的 k 外推，逐个核了实参数不等式。
- 14:33　bash code/profile.sh 32 完成，用时 168.175 秒、39888 KiB，1436870269 颗，5461 个边界标签 PASS，约数查询预计 93171064557 次，直接半阵 19592769062 次。
- 14:35　python3 -I -B -S code/short.py 通过。973 对实际 a,b 的乘积不整除 M，说明取 lcm 的重要性。结果 P-GRH-07。

- 14:36　P-GRH-07 提交 86f1b9e86。复核 P09、P98–99、P240–244 的形式模型。只使原价超支并不能否定经 (12) 接口的统一估计，故改为直接下界变动后的真实并集二阶矩。
- 14:37–14:43　外肩和内肩取 X^(-1/4) 的对数宽，补出 (23)。按 105 上的满阶条件与余因子粗糙筛合用，得到 (24)。未引入新的数域，双侧估计只用于真实素数。
- 14:43–14:45　用不同低位单位类分配互异的 3^i 5^k 7，局部幂投影后每状态都保留一整组模 7 的斜率。用二次剩余符号保留两条整数高度上限。结果 P-GRH-08–09。
- 14:45　python3 -I -B -S code/resolution.py 通过，小例在 2^40 后，变动 96 颗，实际平方费用 93092/324135。小例不用于证明 (25)。逐坐标分裂误差加单轴高度路线在所列形式类被排除，停止重复这条路线。未证逻辑不蕴涵。
