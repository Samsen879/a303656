# K01-B15 复验

从含本任务目录的干净 checkout 的仓库根目录运行。这里使用冻结种子校验已提交的分类。下面的 40 个 PR head 只为 digest 之外的引文提供原文。

```bash
set -euo pipefail
S=analysis/consolidation/_seed
T=analysis/consolidation/K01-B15
seed_sha=0edeb6280e93a646435948b27e6ac60c786fc49a

git merge-base --is-ancestor "$seed_sha" HEAD
git diff --exit-code "$seed_sha" -- "$S"

while read -r pr head; do
  if ! git cat-file -e "${head}^{commit}" 2>/dev/null; then
    git fetch --no-tags origin "+refs/pull/${pr}/head:refs/pr/${pr}"
  fi
  if ! git cat-file -e "${head}^{commit}" 2>/dev/null; then
    git fetch --no-tags origin "$head"
  fi
  git cat-file -e "${head}^{commit}"
done <<'PR_HEADS'
1985 b288d384b1d82e279a2ae1b20c078a266111a84a
2285 8cca02420d64ac975a1d942ff9877f9f6a47f9c4
3505 53435ccbf51a27bf3d52172116360eef6fc27aec
3507 563de382a4336e1c1b9bad487c0940e353784150
3512 442a6ccee3f46a1c8bb07cdb9adab7bb275f7a7d
3516 2479aa52d0b0eabbe06f847a96257ab14b5625ce
3536 836925fcd701228b11ccfadc9731c90cf5fc2ea4
3543 fb4926999395df92fc1ebf6646d0a8d12ec1a91e
3552 65c09bbd15bc01086754a79abbe3c0f91d626a6d
3569 d60451eee997c05a936afb636c46af5f9a0eefb5
3572 d8919c48fe7272170d38d7ce349cd41079892cd0
3575 46fe9c0f5dc3fc0f3b8d080fa1fc70b190b098c6
3577 a296087f64ff52ee92965d4d769453b6de6835f3
3581 722010c3158b218915c55775de75bd063615cd4a
3585 2571fbc3b83be395bb1ad7b42331b9232271b44e
3588 7f315ff77cd07d3244c3623d643d01e0e8b4b27f
3593 b20bb6a62ffe39d960989d4a34cc4838858f5735
3596 b116841e3f651e0b9e34f02033ed02ecd7ede402
3600 f00a5175a4b2ad3d7aa1f8d61f82e185c7fcefea
3605 3ba63151612fdb7bda59cac0d51f785aac034fa8
3624 b9fc2d1dff7228734ef33a0fbe254bd8357ce474
3640 691faedfc177d95e339cf2b1ee6ef0a825a192b7
3644 c66fd1bfb4cf502840a7834db3b98ecef9e65725
3648 0e4ae1261ab6791e2826e997721ccc4d210de0b9
3651 2f9f0546aa0f1de5c77e11617f7d35a79e0fd5f0
3655 c735023e07e42905c288d8f2672ba211365a1b9d
3658 2d67e0eb913d09f9d39f49289274d86d1a32c473
3660 6af7972aadd02dda25e8da1d866ec3ff02036e53
3665 9cf60a051188e4f2abd9511df1a614888743fa93
3671 78d3385c334352395aa145597a2cfb2c7afe6f95
3676 3daff210294b711feb5217154ee7e7039be6e991
3682 b9503110f22dd1e7956bdc02c77c4986ce549225
3686 47eb5c2d45cb16f43ea2eaa70195232f810cd7af
3689 33cce3418addf80130555562ee1520eab7d98e0d
3693 6e744ec9fcd032d9e8d9514288f56ec7552aa6e0
3696 7a3f365bb297fb8ad9c03108fdb97094d20e3641
3703 9e3f6df404a2d331906696315aab001e2d4978e3
3708 9d2d2b8503aae3bf2c0356b8e1bd4f8783e2c9d1
3711 813ef2e0d9f12e5ce14ee7aa9a46aa861dd3e730
3714 b0f89911e89318fcfe427bf65e0b82e60a4a7684
PR_HEADS

python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B15 --repo . --strict "$T/rows.jsonl"
(cd "$T" && sha256sum --check SHA256SUMS)
```

从冻结清单重新提取审核用的 digest 和 skeleton 可运行以下命令。ledger 的 semantic fields 来自逐条人工判读。

```sh
S=analysis/consolidation/_seed
out=$(mktemp -d /tmp/k01-b15-replay.XXXXXX)
python3 -B "$S/tools/extract_batch.py" --batch B15 --out "$out"
```
