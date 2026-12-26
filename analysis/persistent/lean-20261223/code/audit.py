"""Run from the Lake root with python3 -B code/audit.py [--check | --incremental]."""
from pathlib import Path
import argparse
import json
from functools import cache
from hashlib import sha256
import re
import subprocess

here = Path(__file__).resolve().parent.parent
repo = here.parents[2]
parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true", help="verify the committed documents without writing")
parser.add_argument("--incremental", action="store_true",
                    help="during development reuse unchanged local Lean outputs in .lake")
args = parser.parse_args()
if args.check and args.incremental:
    parser.error("--check always re-runs all Lean directives")
refs = {
    "D": "analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md",
    "T": "analysis/persistent/n-tail-20261213/TARGET.md",
    "E": "analysis/persistent/n-tail-20261213/ENERGY.md",
    "Y": "analysis/persistent/n-tail-20261213/SHAPES.md",
    "R": "analysis/wave3/R4/card.md",
    "A2": "analysis/wave3/R2/card.md",
    "V": "analysis/wave3/R1/card.md",
    "P": "analysis/wave4/_seed/01_PROBLEM_DOSSIER.md",
    "A": "analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md",
    "M": "analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py",
}
entries = json.loads((here / "code/theorems.json").read_text())
allowed = {"propext", "Classical.choice", "Quot.sound"}
files = sorted((here / "A303656lean").glob("**/*.lean")) + [here / "A303656lean.lean"]
for file in files + sorted((here / "code").glob("*.lean")):
    source = file.read_text()
    banned = re.search(r"\b(sorry|admit|axiom|native_decide|sorryAx|implemented_by)\b", source)
    if banned:
        raise SystemExit(f"{file}: prohibited token {banned.group()}")

names = list(dict.fromkeys("AC." + n for row in entries
                          for n in [row["name"], *row["examples"]]))
if not names or any(not row["examples"] for row in entries):
    raise SystemExit("Every result requires a named example")
# Index our source declarations with their full Lean names. Named sections
# affect the stack of 'end' commands but never contribute a namespace.
locations = {}
for f in files:
    stack = []
    lines = f.read_text().splitlines()
    for index, line in enumerate(lines):
        scope = re.fullmatch(r"(namespace|section|end) ([\w.']+)", line)
        if scope:
            kind, label = scope.groups()
            if kind == "end":
                if not stack or stack.pop()[1] != label:
                    raise SystemExit(f"Unexpected scope ending at {f}:{index + 1}")
            else:
                stack.append((kind, label))
            continue
        decl = re.match(r"^(?:theorem|lemma) ([\w.']+)(?=\s|$|\(|\[)", line)
        if not decl:
            continue
        prefix = [label for kind, label in stack if kind == "namespace"]
        name = ".".join([*prefix, decl[1]])
        if name not in names:
            continue
        if name in locations:
            raise SystemExit(f"Duplicate declaration {name}")
        end = index
        marker = re.compile(r" :=(?: by\b|$)")
        while end < len(lines) and not marker.search(lines[end]):
            if end > index and lines[end] and not lines[end][0].isspace():
                break
            end += 1
        if end == len(lines) or not marker.search(lines[end]):
            raise SystemExit(f"Expected a proof delimiter for {name} at {f}:{index + 1}")
        literal = "\n".join([*lines[index:end], marker.split(lines[end])[0]]).strip()
        locations[name] = (f.relative_to(here), index + 1, literal)
    if stack:
        raise SystemExit(f"Unclosed source scope in {f}")

def locate(name):
    if name not in locations:
        raise SystemExit(f"Missing source declaration {name}")
    return locations[name]

# Optional development cache. The default and --check repeat every #print.
# Fingerprints cover the source and private proofs of all transitive local imports.
cache_file = here / ".lake" / "axiom-report.json"
cached = json.loads(cache_file.read_text()) if (args.incremental and cache_file.exists()) else {}
basis = b"".join((here / f).read_bytes() for f in
                 ["lake-manifest.json", "lean-toolchain", "lakefile.toml", "code/audit.py"])

@cache
def module_key(path):
    source = (here / path).read_bytes()
    digest = sha256(basis + source)
    lib = here / ".lake/build/lib/lean" / path.with_suffix(".olean")
    for file in (lib, Path(str(lib)+".private")):
        if file.exists():
            digest.update(file.read_bytes())
    for module in re.findall(r"^.*?import (A303656lean[.][A-Za-z_0-9.]+)", source.decode(), re.M):
        digest.update(module_key(Path(module.replace(".", "/") + ".lean")).encode())
    return digest.hexdigest()

keys = {n: module_key(locate(n)[0]) for n in names}
fresh = [n for n in names if cached.get(n, {}).get("key") != keys[n]]
directives = ["import A303656lean"]
for n in fresh:
    directives += [f"#check @{n}", f"#print axioms {n}"]
run = subprocess.run(["lake", "env", "lean", "--stdin"], input="\n".join(directives) + "\n",
                     text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=here)
if run.returncode:
    raise SystemExit(run.stdout)
proofs, types = {}, {}
text = run.stdout
for name in fresh:
    marker = f"'{name}' "
    check, sep, tail = text.partition(marker)
    if not sep:
        raise SystemExit(f"No #print axioms for {name}\n{text}")
    match = re.match(r"(does not depend on any axioms|depends on axioms:\s*\[[^\]]*\])", tail, re.S)
    if not match:
        raise SystemExit(tail)
    axioms = match[0]
    text = tail[match.end():].lstrip()
    proofs[name] = marker + axioms
    types[name] = check.strip()
    if axioms == "does not depend on any axioms":
        continue
    match = re.fullmatch(r"depends on axioms:\s*\[([^\]]*)\]", axioms, re.S)
    if not match or set(re.split(r",\s*", match[1])) - allowed:
        raise SystemExit(f"Unexpected dependencies for {name}\n{axioms}")
for name in names:
    if name not in fresh:
        types[name] = cached[name]["type"]
        proofs[name] = cached[name]["proof"]
    else:
        cached[name] = {"key": keys[name], "type": types[name], "proof": proofs[name]}
if not args.check:
    cache_file.write_text(json.dumps(cached, ensure_ascii=False))
if set(proofs) != set(names):
    raise SystemExit("The audit output did not cover every requested theorem")

def citation(spec):
    key, span = spec.split(":")
    first, *end = map(int, span.split("-"))
    last = end[0] if end else first
    path = refs[key]
    lines = (repo / path).read_text().splitlines()
    if not (0 < first <= last <= len(lines)):
        raise SystemExit(spec)
    excerpt = "\n".join(lines[first-1:last])
    return (f"[`{path}` L{first}–{last}](../../../{path}#L{first}-L{last})\n\n"
            f"~~~~text\n{excerpt}\n~~~~")

statement = ["# 主定理逐项对照",
             "源文件摘录保留 Lean 原文。其下的 `#check @…` 给出包含节变量的完整类型。原文行号对应基准提交 `746e4ff051208df29c8ecaf2069cc1875ced14c8`。"]
audit = ["# 公理与实例审计",
         "在项目目录执行 `lake build && python3 -B code/audit.py --check`。下列文本直接来自 Lean 的 `#print axioms`，含传递依赖。脚本只接受 `propext`、`Classical.choice`、`Quot.sound` 或空集，并扫描项目 Lean 源文件。",
         f"共 {len(entries)} 个主定理条目，连同实例共检查 {len(names)} 个不同声明。"]
def append_obligations():
    source = (here / "A303656lean/Limit.lean").read_text()
    cut = source.index("def finite ")
    lines = source[cut:source.index("end AC.Limit")].strip()
    path = "analysis/triage_wave_2026_11_14/source/full_reports/"
    statement.extend([
        "## F8 · A2、V 的目标陈述（未证）",
        "下列 Prop 定义只陈述目标。已证明的条件推论列在后文，未将目标充当公理。",
        "[AC.Limit 的极限空间及归一化 Haar 测度](A303656lean/Zhat.lean) 由正整数索引的相容剩余类构成。"
        "[以下定义](A303656lean/Limit.lean) 直接使用 F7 的 Local.f 与 IntCRT.exceptional。",
        f"```lean\n{lines}\n```", citation("A2:9-9"), citation("V:17-21"), citation("P:46-54"),
        "A2 对应 [主定理 A 与式 (1)、(2)](../../../" + path + "a303656_lane_a2_report.pdf#page=3)"
        "及 [定理 12 和命题 13](../../../" + path + "a303656_lane_a2_report.pdf#page=12)。"
        "这里使用 f∞=πF。阶乘序列逐点取 limUnder 再截到非负，Limit.limit_agrees 证明在收敛点是原极限。"
        "A2 包含二次均值和几乎处处收敛、积分以及零集等式。不在此定义中宣称输出测度的构造结果。",
        "V 对应 [式 (1)](../../../" + path + "a303656_lane_v_audit_20261112.pdf#page=4)"
        "和 [§7.2](../../../" + path + "a303656_lane_v_audit_20261112.pdf#page=30)。"
        "指标为自然数，闭区间 [X,2X] 的分母为 X。X=0 的取值不影响上极限。"
        "该表述以阶乘序列指定的极限代表计算零集，需另外核实 Convergence。",
    ])


listed_examples = set()
obligations_shown = False
for row in entries:
    if row["goal"] == "F8" and not obligations_shown:
        append_obligations()
        obligations_shown = True
    name = "AC." + row["name"]
    file, line, src = locate(name)
    heading = f'## {row["goal"]} · `{name}`'
    statement.extend([heading, f"[`{file}` L{line}]({file}#L{line})", f"```lean\n{src}\n```",
                      f"```text\n{types[name]}\n```"])
    statement.extend(citation(spec) for spec in row["refs"])
    statement.append(row["comparison"])
    ex = ["AC." + e for e in row["examples"]]
    statement.append("实例见 " + "、".join(f"`{e}`" for e in ex) + "。")
    audit.extend([heading, f"```text\n#print axioms {name}\n{proofs[name]}\n```", row["test"]])
    for e in ex:
        if e in listed_examples:
            audit.append(f"共用前文实例 `{e}`。")
            continue
        listed_examples.add(e)
        example_file, example_line, _ = locate(e)
        audit.extend([f"[`{e}`]({example_file}#L{example_line})",
                      f"```text\n{types[e]}\n#print axioms {e}\n{proofs[e]}\n```"])
for extra in ["fibrekit-output.md", "model-output.md"]:
    audit.append((here / "code" / extra).read_text().strip())
for doc, paragraphs in [("STATEMENTS.md", statement), ("AUDIT.md", audit)]:
    expected = "\n\n".join(paragraphs) + "\n"
    if args.check:
        if (here / doc).read_text() != expected:
            raise SystemExit(f"Stale {doc}")
    else:
        (here / doc).write_text(expected)
print(f"Checked {len(entries)} statements and {len(names)} axiom lists ({len(fresh)} fresh).")
