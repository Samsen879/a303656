#!/usr/bin/env python3
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import lzma
from pathlib import Path
import re
import subprocess
from urllib.parse import quote
from urllib.request import urlopen

BASE = "0d2986aa7aeba37d9f40a87f31aae860998838cc"
LEDGER_HASH = "33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c"
ROUTES = ("PADIC_LIFTS", "BOOLEAN_SIEVE", "ALGEBRAIC")
REPO = "Samsen879/a303656"
PREFIX = "analysis/consolidation"
TASK = Path(__file__).resolve().parent
ROOT = TASK.parents[2]
REF = re.compile(r"\[#(\d+)\]")
LINK = re.compile(r"^\[#(\d+)\]: (\S+)$", re.M)
QUOTED_RESULT = re.compile(
    r"^- \*\*(\w+) · (\w+)\*\*。.*原文 「\x60([^\x60]+)\x60」 \[#(\d+)\]$", re.M
)


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def pinned(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{PREFIX}/{path}"], cwd=ROOT)


def json_lines(raw):
    return [json.loads(line) for line in raw.splitlines()]


def frontier(rows):
    return [
        row for row in rows
        if row["status"] in {"SPINE_CANDIDATE", "SUPPORTING"}
        and not row["superseded_by"]
        and row["claim_type"] in {"PROVED", "CONDITIONAL", "FINITE"}
    ]


def tally(rows, field):
    counts = Counter(row[field] for row in rows)
    return "，".join(f"{name} {count}" for name, count in sorted(counts.items()))


def ledger_stats(rows):
    first, last = rows[0], rows[-1]
    lines = [
        f"按 `created_at`（UTC），首条为 [#{first['pr']}]（`{first['created_at']}`），"
        f"末条为 [#{last['pr']}]（`{last['created_at']}`）。共 **{len(rows)}** 条 PR 记录。",
        "",
        "| 字段 | 有记录的取值及计数 |",
        "| --- | --- |",
    ]
    for field in ("status", "claim_type", "polarity", "verification"):
        lines.append(f"| `{field}` | {tally(rows, field)} |")
    lines.extend(["", f"Ledger 中带 `defects` 的记录有 **{sum(bool(row['defects']) for row in rows)}** 条。"])
    return "\n".join(lines)


def frontier_stats(rows):
    return (
        f"按 ledger 规则共有 **{len(rows)}** 条。{tally(rows, 'status')}。"
        f"{tally(rows, 'claim_type')}。以下按创建时间列最近五条。"
        "完整 PR 清单可由 [REPLAY.md](REPLAY.md) 重查。"
    )


def source_url(entry, raw=False):
    path = quote(entry["path"], safe="/")
    revision = entry["head_sha"]
    if raw:
        return f"https://raw.githubusercontent.com/{REPO}/{revision}/{path}"
    return f"https://github.com/{REPO}/blob/{revision}/{path}#L{entry['line']}"


def verify_source(entry):
    number = entry["pr"]
    with urlopen(source_url(entry, raw=True), timeout=30) as response:
        payload = response.read()
    require(sha256(payload).hexdigest() == entry["sha256"], f"#{number}: source SHA256 mismatch")
    lines = payload.decode("utf-8").splitlines()
    require(1 <= entry["line"] <= len(lines), f"#{number}: source line outside file")
    if "quote" in entry:
        require(entry["quote"] in lines[entry["line"] - 1], f"#{number}: verbatim quote mismatch")


def verify_checksums():
    listed = {}
    for line in (TASK / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        require(name not in listed, f"duplicate checksum for {name}")
        listed[name] = digest
    files = {path.name for path in TASK.iterdir() if path.is_file() and path.name != "SHA256SUMS"}
    require(set(listed) == files, "SHA256SUMS file set mismatch")
    for name, digest in listed.items():
        require(sha256((TASK / name).read_bytes()).hexdigest() == digest, f"{name}: SHA256 mismatch")


def check_summary(route, rows, source_index):
    summary = (TASK / f"ROUTE_SUMMARY_{route}.md").read_text()
    current = frontier(rows)
    require(ledger_stats(rows) in summary, f"{route}: timeline or counts mismatch")
    require(frontier_stats(current) in summary, f"{route}: frontier counts mismatch")
    frontier_section = summary.split("## 5. Frontier\n", 1)[1].split("## 6. ", 1)[0]
    latest = [int(n) for n in re.findall(r"^- .+ \[#(\d+)\]$", frontier_section, re.M)]
    require(latest == [row["pr"] for row in current[-5:]], f"{route}: latest frontier mismatch")

    key_section = summary.split("## 3. 最强结果\n", 1)[1].split("## 4. ", 1)[0]
    results = QUOTED_RESULT.findall(key_section)
    require(
        1 <= len(results) <= 10 and len(results) == key_section.count("\n- "),
        f"{route}: strongest result or quote formatting mismatch",
    )
    by_pr = {row["pr"]: row for row in rows}
    for claim_type, verification, excerpt, n in results:
        number = int(n)
        row = by_pr[number]
        require((row["claim_type"], row["verification"]) == (claim_type, verification),
                f"#{n}: claim type or verification mismatch")
        require(len(excerpt.split()) <= 25, f"#{n}: quote exceeds 25 words")
        require(source_index[number].get("quote") == excerpt, f"#{n}: quote register mismatch")

    body = LINK.sub("", summary)
    cited = set(map(int, REF.findall(body)))
    links = [(int(n), url) for n, url in LINK.findall(summary)]
    require(len(cited) == len(links) and cited == {n for n, _ in links},
            f"{route}: source references and links differ")
    for number, url in links:
        require(url == source_url(source_index[number]), f"#{number}: citation URL mismatch")
    print(f"{route}: {len(rows)} ledger rows, {len(current)} frontier, "
          f"{len(cited)} cited PR files, {len(results)} quotes")
    return current, cited


def main():
    parser = argparse.ArgumentParser(description="Recheck K04b-G4 against its frozen source.")
    parser.add_argument("--sources", action="store_true", help="Fetch and verify cited historical file bytes")
    parser.add_argument("--frontiers", action="store_true", help="Print full frontier IDs and ledger defect IDs")
    args = parser.parse_args()
    verify_checksums()
    ledger = pinned("K03c/ledger.jsonl")
    require(sha256(ledger).hexdigest() == LEDGER_HASH, "Frozen ledger SHA256 mismatch")
    ledger_rows = json_lines(ledger)
    by_pr = {row["pr"]: row for row in ledger_rows}
    require(len(by_pr) == len(ledger_rows), "Duplicate PR in frozen ledger")

    sources = json.loads((TASK / "SOURCES.json").read_bytes())
    source_index = {entry["pr"]: entry for entry in sources}
    require(len(source_index) == len(sources), "Duplicate PR in source register")
    digests = json_lines(lzma.decompress(pinned("_seed/seed/digests.jsonl.xz")))
    digest_index = {digest["pr"]: digest for digest in digests}
    for entry in sources:
        number = entry["pr"]
        for field, ledger_field in (("head_sha", "head_sha"), ("path", "main_doc")):
            require(
                entry[field] == by_pr[number][ledger_field] == digest_index[number][ledger_field],
                f"#{number}: {field} differs from the frozen ledger or digest",
            )
        require(re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]), f"#{number}: invalid source SHA256")

    all_cited = set()
    for route in ROUTES:
        rows = sorted((r for r in ledger_rows if r["route"] == route),
                      key=lambda r: (r["created_at"], r["pr"]))
        current, cited = check_summary(route, rows, source_index)
        all_cited.update(cited)
        if args.frontiers:
            print("  frontier PRs:", " ".join(f"#{r['pr']}" for r in current))
            print("  ledger defect PRs:", " ".join(f"#{r['pr']}" for r in rows if r["defects"]))
    require(all_cited == set(source_index), "Source register includes an uncited file or misses a citation")
    if args.sources:
        with ThreadPoolExecutor(max_workers=8) as workers:
            list(workers.map(verify_source, sources))
        print(f"Verified {len(sources)} exact historical file SHA256 values and quoted source lines.")
    print("K04b-G4 checks passed.")


if __name__ == "__main__":
    main()
