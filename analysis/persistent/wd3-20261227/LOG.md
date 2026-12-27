# WD3 工作日志（UTC）

- 2026-12-27 15:00　初始 work 为 5bceb98c2，基线不在本地。按要求 git fetch origin persistent/n-tail-20261213，再 checkout 2b1cd817，完整 SHA 的祖先检查通过。从 2b1cd817f893f9400ad3fd704d34d83537c1ccf3 新建 persistent/wd3-20261227，配置指定仓库内身份。只写本目录。
- 15:01　依序核 P00、dossier §§1–3、wall 的指定材料与卡片。追查 D 的范围至 SCALED §1 (B10)–(B11)。奇数 d 的单位斜率要区分存在量词和指定值。
- 15:07　启动三项基线复核。Python 均加 -B 禁止在源目录写入字节码。本机 cgroup 限 4 核、16 GiB，单项限 8 GiB 以内、预估 3 h 以内。
- 15:08　检索本地文献索引。Cloud 为 restricted，arxiv.org 和出版商域名未在许可清单中，未尝试绕过。无内置 web 搜索，插件目录中学术检索服务未安装。旧稿转述不能替代查原文。
- 15:09　fibrekit 15 项、paired 与 witness_sparsity 全部 PASS。新增 check_wd3.py 复核同阶、符号及提升，258200 对通过。最小指数余量 v/15。
- 15:11　Phase 0 写入逐字原文、(B11) 取值出处、两次删除和精确的逻辑方向。确认 (JZ2) 自身不是一切 PAIRED 转移的否定。计数推导无误。
- 15:12　Phase 0 commit 8bfc19d0f，指定 refspec 首推成功。Phase 0.5 先跑 GMP 两端，末端 150 个 d 用 5.76 s，推算全范围顺序运行不超过约 35 分钟，峰值远低于 8 GiB。分两段 1–74000、74001–100000，限时各 4800 s，内存上限各 1 GiB。
- 15:13　d=3,5,…,2001 核得 253 对，另有 d=1 的素因子 2 不在题目范围。7–10⁷ 的惰性素数清单与 fibrekit 全同，至 10⁶ 的两阶也全同，试跑不足 2 s。inert.cpp 与 model.cpp 的单项估算均不超过 10 分钟，限时 4800 s、内存 512 MiB。
- 15:16　inert.cpp 141.436 s，峰值 4736 KiB，94982713 条。大文件只在 .work，本目录 code/inert.cpp 首行生成 .work/inert.bin，SHA-256 67def72aee2fcf1aacb9522eefbe62cfd8eda5f4ff81d538f10ab37c06f4ddc6。上半区素数 45870088，与 SMOOTH §5.1 一致。
- 15:18　两段 GMP 实耗 317.48 和 335.375 s。model.cpp 147.815 s，独立筛 p=2m+1 与阶表逐颗对齐。10⁵ 以内按 Python 整数幂独立核对 211 个 d 分格和 108 个素数分格。
- 15:19　文献勘误先记。经 GitHub 读取作者公开 PDF，git hash-object 与源 blob 相同。Erdős–Murty 1999 的 rank r 是 p.89 Thm 5(1)，p.88 Thm 2 是 p−1 的约数短区间。Pappalardi 1996 p.208 Lemma 1.2 印的是 2^r·r 而非 2^r/r。旧 R01/S3 §6 与 INPUTS §1 的编号及 r 因子转述有误。固定 rank 2 的量级及 MOMENTS §3 自证的常数不受影响，未发现冻结结论错误，未改旧文件。仍以本次所核原页为准。
- 15:19　初次试除设到 10⁶ 时有 3 个复合余因子未能由平方界认证，程序按设计中止。改至 5300000 后全过，所有 ℓ>d 均直接核阶。两路惰性交集 6882 对逐项一致，主表另取 1451 个样本与 fibrekit 复核。
- 15:21　查 Murty–Srinivasan (1987) Thm 4 后 Remark、Murty–Wong (2002) Thm 2、Murty–Séguin (2019) Props 2.1、Thms 1.5、2.4。源码同作者 GitHub。大素因子下界不能当共同因子个数上界。
- 15:22　双侧记录汇总。粗模型分母缺平方子群归一化且未计 φ(d)。精确模型负号列 3631.47，实际 3615。启动串行全重放以核对脚本，按首轮实测约 16 min。
- 15:25　用 GROWTH §2 得阶数的显式双侧界。Brun–Titchmarsh 对模型权重给 X^(.5−.8v)/V² 上界。真实 3、5 没有这一权重假设。Phase 0.5 的两侧计算、启发式与检验边界已写出。
