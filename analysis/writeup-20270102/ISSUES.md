# 原稿异文、核验边界与待审问题

本表对应 [输入版本 44587dcd](https://github.com/Samsen879/a303656/tree/44587dcd18dfbae079c005c22dd9b69977f4c91b) 和 [英文稿](main.pdf)。有些分歧已有项目勘误，有些仅涉及不同定义或核验范围。这里保留两端的记录，注明正文引用哪项陈述。未独立裁决相互冲突的原稿，也未变更原结论的审查状态。下文式号一律属于所链原稿。

## 一、所数的对象和实际核验者

1. **数列与连续区间。** [L §1，第 26–30 行](../triage_wave_2026_11_14/source/full_reports/A303656_L_Research_Report_2026-11-14.md#L26-L30) 区分计完整四元组的 A303656 和只计指数对的 A303429。两者的零点相同。V 的加权平均又是另一种计数。L 引 Sun 在 OEIS 的注记，称 Jiao-Min Lin 验至 $240\,000\,000\,000$。L 未找到随后 16 亿个整数的独立计算说明。[仓库首页](../../README.md#L15-L23) 与 [F-001](../../docs/FINITE_COMPUTATIONS.md) 另列两套 C++ 扫描器对 $[240\,000\,000\,001,241\,600\,000\,000]$ 的结果。正文分段署明来源。F-001 中五份数据的并集大小不能用作又一段连续长度。
2. **重算和抽查。** [S3 §7，第 255 行](../wave4/rounds/R01/S3-L-LIT/report.md#L255) 没有取得 Lin 的原程序。[同稿第 301–308 行](../wave4/rounds/R01/S3-L-LIT/report.md#L301-L308) 报告另一套位图、滑动窗口及长幂回查。[X06 表中两条 S3 记录](../wave4/rounds/R01/X06/VERIFICATION.md#L57-L58) 核对了两个长幂表示，明确保留全区间重放为未完成。前一套算法无从据此还原。本轮没有重跑这些大区间。
3. **例外比例和有限起点。** [W2 的 U05、U08–U10 及复核说明](../consolidation/W2/STATE_OF_KNOWLEDGE.md) 区分独立重放与作者自检。正文选 #212、#2056 作基准。#2059、#2060 所列更小值标为 `SELF_CHECK`，没有把它们写成同等级的复核结果。W2 还保留 #2056 历史程序与 68 个中间文件哈希的来源问题，参见 [#2056 核验记录](../analysis/pro_all43_strict_asymptotic/independent-audit.md)。这些渐近上界没有给出最后一个可能的例外。仓库中的 referee、independent replay 均须按 [项目披露](../../README.md#how-the-results-were-produced-and-checked) 理解为 AI 工作。

## 二、归约和形式化

4. **同余精度与共同选择。** [R4 的限定](../wave3/R4/card.md#L20-L30) 和 [Lean 复查 §§1–3](../persistent/lean-20261223/FINDINGS.md) 讨论了把模 $p^2$ 的 good 直接读成任意精度点态正性的风险。例中残差 $343$ 在模 $49,343$ 通过，在模 $2401$ 失败。同一记录还给出模 $81,271$ 的共享相位检查。正文保留 P1 正向。[R2](../wave3/R2/card.md) 的相邻类兼容条件不应省略为单类逆命题。
5. **A2 引理 8 的文献下端。** [A2 第 8 页 (7)](../triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8) 写作 $\exp(\sqrt{\log x}\log\log x)$。[专门勘误](../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L29) 及 [R2](../wave3/R2/card.md#L10) 记为 $\exp(\sqrt{\log x\log\log x})$。[N/INPUTS §1](../persistent/n-tail-20261213/INPUTS.md#L11) 记录了不同摘录。正文沿 [Lean G5](../persistent/lean-20261223/STATUS.md) 给出的较弱自证计数证明所需的一致性，没有使用原 PS02 的完整断言。
6. **V 的求和端点和指数。** [V 第 7–8 页 (E1)–(E4)](../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=7) 自 $t=0$ 起，按 Chamizo 正式版 Theorem 1.1 与 Lemma 2.3 取 $71/96+\epsilon$。[L 附录 C](../triage_wave_2026_11_14/source/full_reports/A303656_L_Research_Report_2026-11-14.md#L651-L697) 自 $1$ 起，另循 Corollary 1.5 得 $17/23+\epsilon$。正文只引 V 的路径。[Lean 复查 §§5–7](../persistent/lean-20261223/FINDINGS.md#L51-L65) 记录了原点和负残差处理。[R1](../wave3/R1/card.md) 区分 V 的整数闭窗 $[X,2X]$ 除以 $X$ 和 #212 的实参数半开窗 $(X,2X]$ 除以实际项数，并另列 #197 实前缀及 #166 对数前提的补注。
7. **Lean 的两个时间点。** [根目录说明](../../README.md#L35-L38) 称研究未经形式化。[第一轮 F8](../persistent/lean-20261223/REPORT_R1.md) 仍有未证输入。[后续 G0–G5](../persistent/lean-20261223/REPORT.md) 列出了可核对的具体声明、旧版 1,432 与后续 1,812 个证明体的重放记录。正文按 [入口文件](../persistent/lean-20261223/A303656lean/AlmostAll.lean) 逐项给出参数。项目所报内核重放、数值证书和文献输入分开列示。

## 三、D-CRIT、尾条件和 WALL

8. **共同审查范围。** [Wave 4 摘要第 4、28 行](../wave4/DIGEST.md) 同时保留早期票数和修订入口。[G1 修订表](../wave4/gates/G1-revision/README.md#L16-L26) 把两份 AI 审查的交集限定在 D-CRIT §§2–5 及 §6 对 $p\le10^7$ 的有限不覆盖。表中浮点数 $0.892034$ 和向上包络 $0.892035$ 要分开使用。正文有限命题引用后者并给出计算分数。两票不覆盖 §§9–10 的较紧数字。
9. **三类不同的数值。** [原始规划表 §4](../wave4/_seed/01_PROBLEM_DOSSIER.md#L194) 中 $c=11$ 的一阶总量为 $2.085$。[D-CRIT §6](../wave4/rounds/R01/S1-A-D-CRIT/report.md#L143) 记录区间 $(2.08446761505500,2.08446761505503)$，原舍入口径待核。该量未用于证明。[§9.9](../wave4/rounds/R01/S1-A-D-CRIT/report.md#L387) 的二阶上界最紧类为 $0.626804$，G1 另载一份审查的整数证书 $0.626787$。X06 只复算前者的收据算术。[§10](../wave4/rounds/R01/S1-A-D-CRIT/report.md#L442-L460) 的正部上界又有两条路径，§9.1 给 $0.803313$ 配 $0.043$，§9.4 给 $0.798137$ 配 $0.044$。[P04 另行合计](../persistent/n-tail-20261213/RESERVE.md#L30-L48) 的 $0.7981364604729898$ 使用重建出的共同轨道输入。原轨道表的独立重建仍是单独的核验任务。
10. **P211 的阈值。** [P208 §5.4](../persistent/n-tail-20261213/SMOOTH.md) 和 [P-GRH-01 §5](../persistent/grh-20261223/GRH.md#L67-L120) 对同一个扩展前缀分别给出向上端点 $0.005181480011749123$ 和 $0.005181480011638148$。两区间相交，分组和舍入过程有别。正文按 [P211 (W5)](../persistent/n-tail-20261213/WEIGHTED.md) 及 [N/REVIEW 第 2–3 项](../persistent/n-tail-20261213/REVIEW.md#L10-L11) 保留前一套常数。$0.038818519988250877$ 只给充分条件。等价式使用实际前缀成本，另保留两个方向的交叉项。P830 宽度常数从 14 到 27 的历史更正另见 [同一审阅入口](../persistent/n-tail-20261213/REVIEW.md#L15)，未用作本稿前提。
11. **WALL 的两对表。** [REPAIR §3](../persistent/wall-20261223/REPAIR.md)、[BRIDGE §1 (FQ4)](../persistent/wall-20261223/BRIDGE.md) 和 [REPORT §3.7](../persistent/wall-20261223/REPORT.md#L182) 对公共中段及与原生表相差的密度有不同约束。正文取高阶表的全体标号版本。两表彼此稀疏相异，不据此声称它们各自与固定底数表也稀疏相异。单方向分圆大小界没有给出整数整除。P196 的必要条件属于 T，不能套到 (N) 本身。

## 四、WD3 和 GRH

12. **文献编号及因子。** [S3 §6](../wave4/rounds/R01/S3-L-LIT/report.md#L214-L215) 与 [N/INPUTS §1](../persistent/n-tail-20261213/INPUTS.md#L12-L13) 把秩的一般结论归入 Erdős–Murty Theorems 1–2，并写 Pappalardi Lemma 1.2 的系数为 $2^r/r$。[WD3 文献记录 §5](../persistent/wd3-20261227/LITERATURE.md#L51-L59) 和 [核对日志](../persistent/wd3-20261227/LOG.md#L13) 指出前者使用 Theorem 5(1)，后者印为 $2^r r$。正文只用仓库 [MOMENTS §3](../persistent/wall-20261223/MOMENTS.md) 自证的高度估计。
13. **MSS 两版和小参数。** 本轮逐页比对了[期刊原页](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-seguin-stewart.pdf)印刷页 10–11 与 [arXiv:1711.06410v1](https://arxiv.org/abs/1711.06410v1) 的公开 PDF 副本。期刊为 Conjecture 1.4，预印本为 Conjecture 2.3。期刊另在 §2 (2.1) 给出递推的闭式，随后定义非退化性。[WD3/CONDITIONAL §1](../persistent/wd3-20261227/CONDITIONAL.md) 说明原文没有单列 $N$ 的起点。正文按该报告仅假设指定序列的上界在充分大 $N$ 成立。[NUMERICS §1](../persistent/wd3-20261227/NUMERICS.md#L12-L22) 另记小样本的口径，含 $d=1$ 会增加 $(1,2)$，对数和由 $1923.466$ 变为 $1924.159$。正文取表列的奇数 $d\ge3$。
14. **GRH 归一化勘误。** [CORRECTION §§1–2](../persistent/grh-20261223/CORRECTION.md) 记载旧 (1149) 两端各遗漏因子 2。原常数 $3.141,2.221$ 已由原作者撤回，修订式 (1144c)、(1145c)、(1219c) 使用 $6.225,4.402$ 及相应的 $120$。[REPORT §3.2](../persistent/grh-20261223/REPORT.md#L210-L223) 和 [ARCHIVE3507 §§3–4](../persistent/grh-20261223/ARCHIVE3507.md) 区分 (3507)、(3610)、(3632) 的历史右端和后续估计。正文只转述 [FULLMASS](../persistent/grh-20261223/FULLMASS.md) 及 [SHAREDCUT](../persistent/grh-20261223/SHAREDCUT.md) 的指定方案。[REPORT §6 末](../persistent/grh-20261223/REPORT.md#L460-L462) 另列 (1480)、继承用域、(2543a)、抽样方差、重名程序和 PAIRFLOW 多素数组子对数上界从 $(k+1)^2$ 到 $4^k$ 的修订。
15. **形式表反例的对象。** [P-GRH-100](../persistent/grh-20261223/CLAIMS.md#L1417-L1430)、[REPORT §6 第 2、4、5 项](../persistent/grh-20261223/REPORT.md#L436-L457) 与 [交接稿](../persistent/grh-20261223/HANDOFF.md) 均保留 (5600) 为待证。[SIFTEXT (4234)](../persistent/grh-20261223/SIFTEXT.md) 放宽了素数与阶的限制。[WORDPAIRS §6](../persistent/grh-20261223/WORDPAIRS.md#L303-L456) 在真实素数位置改变局部幂次，且有指定的检验权和误差。这些例子没有同时施加 (5647)–(5653)，不能称为 (5600) 的反例，也没有判定 GRH 与 (5600) 的逻辑关系。交接稿的四份补充材料没有列为主结论的前提。
16. **共同问题的逻辑强度。** [WD3/REPORT §7](../persistent/wd3-20261227/REPORT.md) 和 [DIRECTIONS (36)、(40)–(41)](../persistent/wd3-20261227/DIRECTIONS.md#L69-L112) 提出同阶同方向素数对上界。正文第 9 节照录无截点版本，它足以排除特定请求表的失败。没有引用到它与 WD3-count、T、(5600) 或 (N) 等价的结论。

## 五、本次编稿的有限复查

以下均为编稿 AI 使用仓库既有程序或收据所作的有限检查。执行环境为 Python 3.12.14，列出的运行退出码均为 0。未引入新的研究结果。目录缩写见 [英文稿末页](main.pdf#page=31)。以下程序在相应研究目录内运行，原收据留在输入版本中。

| 对象 | 运行或比较 | 复查边界 |
|---|---|---|
| A | `python3 -I -B tools/test_fibrekit.py` 及下列 D-CRIT 命令 | 覆盖小例与 §6 粗界。输出 JSON 除 `seconds` 外与 [replay.zip](../wave4/rounds/R01/S1-A-D-CRIT/code/replay.zip) 的 `receipts/coarse.json` 逐字段一致。 |
| N | [order_need.py](../persistent/n-tail-20261213/code/order_need.py)、[shape.py](../persistent/n-tail-20261213/code/shape.py)、[not_psd.py](../persistent/n-tail-20261213/code/not_psd.py)、[smooth_bounds.py](../persistent/n-tail-20261213/code/smooth_bounds.py)，分别用 `python3 -I -B` 运行 | 检查有界样本、分数恒等式、P51 的 $4/3$ 和 P195 常数。另用 [price4.py](../persistent/n-tail-20261213/code/price4.py) 的 `costs` 读取 `full4.csv`，按 P208 §5.4 的增量复算区间端点，在 `native200.csv`、`native300.csv` 核对两枚越界素数。未逐项重算全部 400,820,689,020 项。 |
| W | 用 `python3 -I -B -S` 分别运行 [code/cover.py](../persistent/wall-20261223/code/cover.py)、[code/model_bounds.py](../persistent/wall-20261223/code/model_bounds.py)、[code/last_axis.py](../persistent/wall-20261223/code/last_axis.py) | 有限例与常数检查，重现两种并集大小 15,631 和 14,399。 |
| D | `python3 -I -B -S code/check_report.py`，另逐项运行 [quick.sh](../persistent/wd3-20261227/code/quick.sh) 的检查程序、`sha256sum -c code/receipts/sha256.txt` 和 `python3 -I -B -S code/summary.py code/receipts` | 七份数据哈希通过，检查原文和已有枚举汇总。未重跑两路全规模生成程序。 |
| G | 对 `statement`、`sharednorm`、`sharedcut`、`siftext_check`、`wordpairs` 各运行 `python3 -I -B -S code/程序名.py`，输出与 [原收据](../persistent/grh-20261223/code/receipts/) 下的同名文本用 `cmp` 比较 | 五份逐字节一致。含四类 $d_c$、严格余量下整值 $758414\cdot10^{-18}$ 及 [SHAREDCUT §5](../persistent/grh-20261223/SHAREDCUT.md) 的有限例。没有求出 (5600) 的上确界。 |
| F | `python3 -I -B code/check_sources.py`，见 [核查脚本](../persistent/lean-20261223/code/check_sources.py) | 908 段引文、两份源 PDF、715 个不同声明及 2,724 条相对链接的文本核查。未在本轮运行 Lean 内核。 |

D-CRIT 可从仓库根目录按下列命令重放。压缩包的 SHA-256 为 `7dbbd952a6e4570be6f6a726dd9fe1d0018d8a50faecf5f91a573a1123d522ec`。

```bash
set -eu
archive=analysis/wave4/rounds/R01/S1-A-D-CRIT/code/replay.zip
out=analysis/writeup-20270102/build
mkdir -p "$out"
unzip -p "$archive" coarse.py > "$out/coarse.py"
python3 -I -B -S "$out/coarse.py" --out "$out/coarse.json"
python3 -I -B -S - "$archive" "$out/coarse.json" <<'PY'
import json, sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    expected = json.loads(z.read("receipts/coarse.json"))
with open(sys.argv[2]) as f:
    actual = json.load(f)
for result in (expected, actual):
    del result["seconds"]
assert actual == expected
print(actual["schemes"]["split"]["cost"])
PY
```

输出为 `26336861318087946002093/29524500000000000000000`。文献方面，本轮对读的 MSS 两份 PDF 的 Git 对象号分别为 `a6b4f7ab603c40864c4f6ac6a1cfb6ba1200eba4`（期刊）和 `61d67f64594509fdf05f66876a26d24e83cb48d8`（预印本）。其他论文的命题定位依照 L、V 与 S3 的逐项记录，未逐份独立比对两版全文。未找到对应版号的地方没有推定两版编号相同。

从本目录运行 `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` 可生成英文 PDF。需要 BibTeX、Latin Modern 和 Noto Serif CJK SC。仓库检查从根目录运行 `python3 scripts/verify_public_repository.py`，它验证公开记录和证据链，不验证数学证明。
