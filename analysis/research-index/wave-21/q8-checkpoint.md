# #345 第一个实际父相位检查点

第三轮跑完前七个阶段，首次未过的阶段是 `q8_ninth.py`。本轮从原标准输入单独进入 #328 的第九层。不会从历史计时记录恢复失去的 Python 对象，也不需要先重跑七个阶段才能独立验证这一父相位。[原边界](sources/787/wave-20-priority.md) · [固定第九层源码](sources/328/q8_ninth.py)

## 本轮已经运行

- 输入预检核实 Wave 03 的 18 个标准输入 Git blob，以及 #345 的冻结父点账本。把 \((q,\alpha)=(8,0)\) 从原图重建到模 121，核对实际父点与固定账本一致、33 个残差全零、原 Jacobian 秩 25，写出最小父点快照。
- 真实 \(\alpha=0\) 在 85 秒限额内退出 0，墙钟 7.088559 秒。原断言全部通过后才提交 121 个块、22 个互异物理平面及 \(2\cdot11^{32}\) 个第九层根。分片封套和旧输入标记随文件保存。再次运行同一命令时校验并复用分片。
- 用故意缺少原输入的根路径验证错误，预检明确报出首个缺失文件 `a303656-codex-audit/evidence/693/base/frozen/LICENSE`。对 \(\alpha=1\) 的中断对照在 0.15 秒超时，未提交任何分片。

[父点快照](receipts/q8-parent-alpha00.json) · [完整相位分片](q8-checkpoints/alpha-00.json) · [实跑计时](receipts/q8-phase-alpha00.json) · [复用回执](receipts/q8-resume.stdout) · [缺失回执](receipts/q8-missing.stderr) · [中断回执](receipts/q8-interrupt-alpha01.json)

## 使用入口

从此目录运行。共享布局的 `../../..` 是输入根，包含 `a303656-codex-audit`、`.r12_eighth` 和 `.r12_plane_certificate`。若把本包复制到别处，给 `--input-root` 传对应布局的根，先做预检。无需附带原输入即可用 `check.py` 验收冻结分片。

~~~sh
python3 -I -S -B q8_resume.py --input-root ../../.. preflight
python3 -I -S -B q8_resume.py --input-root ../../.. status --output q8-checkpoints
timeout 85s python3 -I -S -B -u q8_resume.py --input-root ../../.. phase --alpha 1 --output q8-checkpoints
~~~

每个进程只跑一个 \(\alpha\)。工具保持原数学断言，用 #345 的 `physical` 钩子捕获原平面，完整父点通过后才写临时文件并原子提交。已提交文件绑定输入清单、工具版本和原父点，复用时检查 checksum、121 块与 22 平面覆盖。后续从 \(\alpha=1\) 继续至 10。此入口尚未生成前七阶段完整的跨阶段状态，也未接入 `q8_tenth` 或最终跨图合并。#693 已验的合并继续使用固定 #345 账本。
