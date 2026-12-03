# A303656 R10-02 独立验收

本包仅含新编独立复验器、两项数学验收说明和紧凑机器记录。
不包含原 ZIP、原输入、格约化检查点或客户端路径。
原输入来源、旧依赖及两张新证书的完整摘要见 sources.json。

将本包与原始复验文件 A303656_R10_02_PROOF_BUNDLE.zip 放在同一目录。
用 Python 3.12 标准库直接复算，不解包、不运行包内程序。

    python3 -I -B verify_r1002.py A303656_R10_02_PROOF_BUNDLE.zip

如需检查已发布 #3522 的四组向量和与本包的收据逐字节一致，
将该固定提交的 analysis/r9-02-d13-native-phase-bounds 目录另存为 R9_PUBLIC，
然后运行

    python3 -I -B verify_r1002.py A303656_R10_02_PROOF_BUNDLE.zip --r9-public R9_PUBLIC | cmp - receipt.json

另外在保护副本上运行了原包 python3 -B replay.py 的四项核心检查，
四项均以 0 退出，核心墙钟 14.18 秒。没有运行 --all。
旧 #3522 作为相位间隙覆盖依赖，旧 #3528 只用于陪集奇阶对照。
本验收没有宣布整个有理交或零相位关闭。
