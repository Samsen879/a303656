# B22 复核

在包含本批四个文件的干净 checkout 根目录执行。命令按冻结 SHA 获取九个含 digest 外引用的 PR head，复核本批文件哈希并以 strict 模式校验全部 70 行。

```sh
git merge-base --is-ancestor 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD -- analysis/consolidation/_seed
git fetch --no-tags origin \
  47303b22b6c44821727e479ee5fbe1982f7f6524 \
  709c61f6f81878af9fa646b9c94c900c1027a2bc \
  0853111e07d2e4fdd9a0bd9ed8c0edd6e4ef760e \
  ca4b56c3dc01726c726a6a0629daf848607d4f17 \
  cd93b7402a017abd1fec9013baf36f590e703c0d \
  aaac3249ae5f394900181f35cc8973f78ef464f0 \
  53ca9da64bcec9bb263952403434f74821ebdacf \
  e327106f092e12035ab3c0352e7bb139aec245c4 \
  7d887a895b4cf0587303312ce7439e383d65a00d
s=analysis/consolidation/_seed
d=analysis/consolidation/K01-B22
(cd "$d" && sha256sum -c SHA256SUMS)
PYTHONDONTWRITEBYTECODE=1 python3 "$s/tools/validate_ledger.py" --strict \
  --seed "$s/seed/ledger_seed.jsonl.xz" \
  --digests "$s/seed/digests.jsonl.xz" \
  --batches "$s/seed/batches.json" --batch B22 --repo . "$d/rows.jsonl"
```

预期结果为 70 行、0 errors、0 warnings。校验清单列出三个内容文件，校验清单本身由 Git commit 覆盖。
