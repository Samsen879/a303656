# K01-B13 复验

在包含本任务文件的 checkout 的仓库根目录执行。以下命令核对冻结 seed、获取超出 digest 的引文所在 PR 对象、运行严格 validator，并校验任务文件。

~~~bash
set -euo pipefail
S=analysis/consolidation/_seed
T=analysis/consolidation/K01-B13
git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
test "$(git rev-parse 'consolidation-seed^{commit}')" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --quiet consolidation-seed HEAD -- "$S"
git fetch --no-tags origin \
  '+refs/pull/463/head:refs/pr/463' \
  '+refs/pull/551/head:refs/pr/551' \
  '+refs/pull/556/head:refs/pr/556' \
  '+refs/pull/569/head:refs/pr/569' \
  '+refs/pull/585/head:refs/pr/585' \
  '+refs/pull/887/head:refs/pr/887'
python3 -B - "$T/rows.jsonl" <<'PY'
import json
import subprocess
import sys

required = {463, 551, 556, 569, 585, 887}
with open(sys.argv[1], encoding="utf-8") as rows:
    for line in rows:
        row = json.loads(line)
        if row["pr"] in required:
            sha = row["head_sha"]
            if subprocess.run(
                ["git", "cat-file", "-e", f"{sha}^{{commit}}"],
                stderr=subprocess.DEVNULL,
            ).returncode:
                subprocess.run(["git", "fetch", "--no-tags", "origin", sha], check=True)
PY
python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" \
  --batch B13 --repo . --strict "$T/rows.jsonl"
(cd "$T" && sha256sum --check SHA256SUMS)
~~~

预期 validator 结果为 101 行、0 errors、0 warnings。要重新提取阅读用 digest 和未分类的 skeleton，可运行以下命令。分类本身来自逐条语义判断，提交的 `rows.jsonl` 是复验输入。

~~~sh
S=analysis/consolidation/_seed
mkdir -p /tmp/work
python3 -B "$S/tools/extract_batch.py" --batch B13 --out /tmp/work
~~~
