#!/usr/bin/env python3
"""Build the X3 Markdown summary and lossless per-index table."""

import argparse
from collections import defaultdict
import csv
from fractions import Fraction
import gzip
import io
from pathlib import Path


def maxima(directory):
    for filename in ("census_small.csv", "census_wide.csv", "index2.csv"):
        with (directory / filename).open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                m, p, n = map(int, (row["M"], row["p"], row["Nmax"]))
                yield filename, m, p, (p - 1) // m, n, (
                    int(row["Ndiff"]) if "Ndiff" in row else None
                )


def update_peak(table, key, n, witness):
    current, at, ties = table.get(key, (0, witness, 0))
    if n > current:
        table[key] = n, witness, 1
    elif n == current:
        table[key] = n, min(at, witness), ties + 1


def display_peak(entry):
    if entry is None:
        return "— | — | —"
    n, (k, p), ties = entry
    return f"{n} | ({k}, {p}) | {ties}"


def by_index_file(path, indexes):
    with path.open("wb") as file:
        with gzip.GzipFile(filename="", fileobj=file, mode="wb", mtime=0) as compressed:
            with io.TextIOWrapper(compressed, encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream, lineterminator="\n")
                writer.writerow(("k", "ratio", "M", "p", "Nmax", "bound"))
                for k, (ratio, (m, p, n)) in sorted(indexes.items()):
                    writer.writerow((k, str(ratio), m, p, n, (m + 1) // 2))


def build(directory):
    per_m = {}
    per_m_non2 = {}
    per_k = {}
    total = 0
    nontrivial_ratio = Fraction(0)
    nontrivial_witnesses = []
    per_file = defaultdict(lambda: [0, 0, 0, 0, 0])
    for filename, m, p, k, n, different in maxima(directory):
        stats = per_file[filename]
        stats[0] += 1
        stats[1] += n == (m + 1) // 2
        stats[2] += n > (m + 1) // 2
        if different is not None:
            stats[3] += different == (m - 1) // 2
            stats[4] += different > (m - 1) // 2
        # The small part of wide lies completely inside small, and the
        # part of index2 with M <= 2,000 is covered by small or wide.
        if (filename == "census_wide.csv" and m <= 211
                or filename == "index2.csv" and m <= 2_000):
            continue
        total += 1
        update_peak(per_m, m, n, (k, p))
        if k >= 6:
            update_peak(per_m_non2, m, n, (k, p))
        ratio = Fraction(n, (m + 1) // 2)
        witness = (m, p, n)
        if m > 3 and k >= 6:
            if ratio > nontrivial_ratio:
                nontrivial_ratio = ratio
                nontrivial_witnesses = []
            if ratio == nontrivial_ratio:
                nontrivial_witnesses.append(witness)
        previous = per_k.get(k)
        if previous is None or ratio > previous[0] or ratio == previous[0] and witness < previous[1]:
            per_k[k] = ratio, witness

    by_index_file(directory / "by_index.csv.gz", per_k)
    with (directory / "summary.md").open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(
            "# X3 统计汇总\n\n"
            f"三组 CSV 的并集包含 {total:,} 个不同的 `(M,p)`，覆盖 "
            f"{len(per_m):,} 个 `M` 和 {len(per_k):,} 个 `k`。"
            "所有比率均以约分后的有理数表示。\n\n"
            "| CSV | 行数 | SC 取等 | SC 超界 | L4 取等 | L4 超界 |\n"
            "| --- | ---: | ---: | ---: | ---: | ---: |\n"
        )
        for filename, (count, same_equal, same_over, diff_equal, diff_over) in per_file.items():
            if filename == "index2.csv":
                diff_equal, diff_over = count, 0
            stream.write(f"| `{filename}` | {count:,} | {same_equal:,} | {same_over:,} | "
                         f"{diff_equal:,} | {diff_over:,} |\n")
        stream.write(
            "\n`index2.csv` 的 L4 列由 [README](README.md) 中的 index-2 公式计算。\n"
        )
        if nontrivial_witnesses:
            m, p, n = min(nontrivial_witnesses)
            stream.write(
                f"\n在 `M > 3, k ≥ 6` 的实测范围内，最坏 SC 比率为 `{nontrivial_ratio}`，"
                f"由 {len(nontrivial_witnesses)} 个不同的 `(M,p)` 达到。"
                f"字典序最小的见证为 `(M,p,Nmax) = ({m},{p},{n})`。\n"
            )
        stream.write(
            "\n## 按 M\n\n"
            "合并三组范围并按 `(M,p)` 去重。并列时展示字典序最小的 `(k,p)`，"
            "并列数为达到该最大值的不同 `p` 数量。\n\n"
            "| M | Nmax | (k, p) | 并列数 | k ≥ 6 的 Nmax | (k, p) | 并列数 |\n"
            "| ---: | ---: | --- | ---: | ---: | --- | ---: |\n"
        )
        for m, peak in sorted(per_m.items()):
            stream.write(f"| {m} | {display_peak(peak)} | {display_peak(per_m_non2.get(m))} |\n")
        stream.write(
            "\n## 按 k\n\n"
            "每个实测 index 的最坏比率及其见证见 [by_index.csv.gz](by_index.csv.gz)。"
            "并列时记录字典序最小的 `(M,p)`。"
            "以下列出 `k ≤ 400` 的全部实测 index。\n\n"
            "| k | 最坏 Nmax / ((M+1)/2) | M | p | Nmax |\n"
            "| ---: | ---: | ---: | ---: | ---: |\n"
        )
        for k, (ratio, (m, p, n)) in sorted(per_k.items()):
            if k > 400:
                break
            stream.write(f"| {k} | {ratio} | {m} | {p} | {n} |\n")
    print(f"summary: {total} unique (M,p), {len(per_m)} M values, {len(per_k)} k values")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path(__file__).resolve().parent)
    build(parser.parse_args().directory)


if __name__ == "__main__":
    main()
