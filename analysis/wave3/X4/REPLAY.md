# X4 · Replay

在此目录运行以下命令。文件已随候选交付到 `wave3-deliverables/X4/`，接入仓库后对应目录为 `analysis/wave3/X4/`。验证现有证明只需要 Python 标准库。实测使用 CPython 3.12.16、Git 2.56.1 和 GNU `sha256sum` 9.7。SAT 使用预编译 PySAT wheel，版本见 `tool_versions.json`。环境中 GCC 为 Debian 14.2.0-19，本次没有编译步骤。

## 解包与校验交付物

```sh
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS
base64 -d certificates.tar.gz.b64 | tar -xz
sha256sum -c DATA.sha256
python3 verify_cover.py certificates/*
python3 verify_results.py
```

前两项校验一般低于 2 秒。`verify_results.py` 用独立实现完整校验 58 个实例和 60 个证明文件或记录，云端耗时约 1–2 分钟，取决于 CPU 共享情况。

## 复核 pinned inputs

在包含此目录的 checkout 中执行。若使用独立候选目录，请把 `repo` 设为另一个已检出的 `Samsen879/a303656` 仓库的绝对路径。缺少固定 commit 时，命令只读取远端并获取本地 Git objects。

```sh
repo=$(git rev-parse --show-toplevel)
source_pin=4548059e32dbbec29cc6bf597bea3591698a380c
base_pin=21ca85cc4eb2058ea165ceedabeb60425532a54d
git -C "$repo" cat-file -e "$source_pin^{commit}" || git -C "$repo" fetch origin "$source_pin"
git -C "$repo" cat-file -e "$base_pin^{commit}" || git -C "$repo" fetch origin "$base_pin"
python3 audit_inputs.py --git "$repo"
```

如果原始附件也可用，额外指定 `--attachment /path/to/a303656_wave3.zip`，同一命令会核对 ZIP 与 X4 brief 的原始 SHA-256。源文件已在本地 Git 时，检查低于 2 秒。下载时间取决于 checkout 和网络。

## 重建输出并比较

以下命令把 dependency 和重建输出写到同一个新建临时目录。建议使用 CPython 3.12。安装需要访问 PyPI，其余步骤可以离线执行。

```sh
x4_replay=$(mktemp -d)
python3 -m pip install --disable-pip-version-check --no-cache-dir --only-binary=:all: \
  --index-url https://pypi.org/simple --target "$x4_replay/deps" \
  'python-sat==1.9.dev25' 'six==1.17.0'
export PYTHONDONTWRITEBYTECODE=1
PYTHONPATH="$x4_replay/deps" python3 run.py --output "$x4_replay/generated"
python3 verify_results.py "$x4_replay/generated"
diff -r certificates "$x4_replay/generated/certificates"
for file in instances.json bounds.json sat_stats.json; do
  diff -u "$file" "$x4_replay/generated/$file" || exit 1
done
python3 - "$x4_replay/generated/results.csv" <<'PY'
import csv
import sys

def load(path):
    with open(path, newline="", encoding="utf-8") as source:
        return [{key: value for key, value in row.items() if key != "seconds"}
                for row in csv.DictReader(source)]

assert load("results.csv") == load(sys.argv[1]), "result mismatch"
PY
```

两次重建实测耗时约 31 秒和 53 秒，随后独立验证约 1–2 分钟。`results.csv` 的 `seconds` 是实际 wall-clock 时间，每台机器会不同。`tool_versions.json` 的 Python 版本反映运行环境。每个实例的上限为 1200 秒，超过后标为 UNKNOWN。两个 SAT 搜索都使用 seed 0，当前所有输出都可用有限的整数或有理数计算验证。
