# 工作日志（UTC，2026-12-26 起）

- 13:31–13:32　初始 work HEAD 为 5bceb98c256a54b3defd4ad80db7348511ae546a。只 fetch origin persistent/n-tail-20261213，checkout 并复核 746e4ff051208df29c8ecaf2069cc1875ced14c8，switch -c persistent/grh-20261223，按指定姓名及 noreply 邮箱设本地提交身份。工作区起始干净。
- 13:32–13:34　依次读 P00、dossier、D-CRIT、n-tail 指定资料和相关源码收据。python3 -I -B analysis/wave4/tools/test_fibrekit.py 全 15 项 PASS。加 -B 禁止在其他目录写 bytecode。确认 W5 的精确版和充分版相差至多 9.14092e-13，P208 两颗越界标签保留。
- 13:34　bash code/regen.sh 开始重建。容器内存 16 GiB，CPU 配额 4 核。两段各限 912 MiB，估每段约 100–300 秒，单段 timeout 2000 秒。编译和数据都在本目录 .work 内。
- 13:35–13:36　两段完成，各用 73.94 和 74.00 秒，峰值 770048、724680 KiB。合并为 94650316 条，SHA-256 与 P208 一致。全部大文件用 bash code/regen.sh 从本目录生成，不纳入版本库。
  - .work/rays2b.bin　ed6a2b0bfaac79a1e896e7d2460fa5b5d3ec299ce38a852d0b4b3e30e65733c0
  - .work/upper4.bin　623ddfa7cc1ba9eae03def27f142bfb571cccacf4f3de21e16012907dca27a30
  - .work/full4.bin　24ee6d76467420a27c53168a09c5a54a70d980ae530c0403fca61c00198ed1b4
- 13:36　Phase 0 切割完成。P196 的渐近解释需注意允许的 d 随 X 增长，未提前认定全范围已证。
