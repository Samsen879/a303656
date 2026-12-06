# X3b replay

## 用交付文件完整验证

在 clean checkout 的 repository root 执行以下命令。本地候选目录可直接作为工作目录。完整验证只需要 Python standard library 和 `sha256sum`。

```bash
cd analysis/wave3/X3b
sha256sum -c SHA256SUMS
time -p python3 verify_cert.py
```

验证器默认逐个检查全部 norm 的独立 modular equations，重算固定的 exact ring-product 样本，检查全部 factorization / primality proofs，逐一重算 exceptional field 的最大值，并在部分字段完整枚举有序对。输出逐个列出 `M` 的 verdict，最后一行 JSON 记录总计。完整输出见 [verify.log](verify.log)。

本机完整 verifier 实测 wall time 为 35.89 秒。

## 从空目录重新生成

再生成需要 Bash、C++17、GMP headers/libraries、GNU `factor` 和 Python 3。较难的输入由 `python-flint` 和 PARI/GP 重试，后者从 `PATH` 调用。实测环境为 Python 3.12.16、GNU g++ 14.2.0、GMP 6.3.0、GNU coreutils factor 9.7、python-flint 0.8.0 / FLINT 3.3.1（单线程）和 GP/PARI 2.15.2。仅安装依赖需要网络。计算本身完全离线。以下命令从已包含候选文件的 clean checkout 开始。

```bash
cd analysis/wave3/X3b
mkdir -p .replay/tmp .replay/tools
python3 -m pip install --disable-pip-version-check --no-cache-dir \
  --only-binary=:all: --no-deps --target .replay/tools 'python-flint==0.8.0'
g++ -O3 -std=c++17 -Wall -Wextra -Wpedantic normgen.cpp -lgmpxx -lgmp -o .replay/normgen
export TMPDIR="$PWD/.replay/tmp"
export PYTHONPATH="$PWD/.replay/tools"
export PYTHONDONTWRITEBYTECODE=1
time -p python3 generate.py --max-m 211 --jobs 10 --factor-seconds 0.35 \
  --flint-seconds 15 --binary .replay/normgen --output .replay/data
time -p python3 generate.py --max-m 211 --jobs 10 --factor-seconds 0.35 \
  --pari-seconds 120 --binary .replay/normgen --output .replay/data --resume
time -p python3 verify_cert.py --directory .replay/data
for x3b_file in norms/M*.json results.json prime_proofs.json exceptional_primes.csv violations.json; do
  cmp "$x3b_file" ".replay/data/$x3b_file" || exit 1
done
```

本机实测的 cache-assisted 全范围 FLINT 与 PARI/GP 阶段为 917.15 秒（FLINT）和 222.87 秒（PARI/GP）。完整冷启动的时间取决于 factorization 的难例和 CPU 并行度，预留约 15–25 分钟。clean control 的 $M≤23$ 生成用时 0.83 秒，完整验证用时 0.16 秒。

包内证明数据保留 exact integer。所有 orbit、CRT modulus、Lucas witness 和 CSV 的顺序固定。PARI/GP 每次调用固定 seed 1。程序不使用 Python random seeds 或 floating-point 数值决策。限时只决定某次计算是否返回 UNKNOWN，较慢机器可对已有目录重试，保留已经成功的 factors。

```bash
time -p python3 generate.py --max-m 211 --jobs 10 --factor-seconds 0.35 \
  --flint-seconds 90 --binary .replay/normgen --output .replay/data --resume
time -p python3 verify_cert.py --directory .replay/data
```

## 输入核对

[inputs.json](inputs.json) 记录绑定到冻结 commit 的 Git blob ID、原文 SHA-256 和附件成员 SHA-256。以附件原文件为例，可用 `sha256sum 'a303656_wave3(1).zip'` 核对整个 archive，并用 `unzip -p 'a303656_wave3(1).zip' a303656_wave3/codex/X3b_small_M_complete_check.md | sha256sum` 核对任务文件。在具有 pinned Git objects 的 checkout 中，可以对 `git show COMMIT:PATH | sha256sum` 的结果逐条比对。复算的数据输入只有 `M` 的范围、admissible `p` 的两个同余以及 ordered-pair 定义。
