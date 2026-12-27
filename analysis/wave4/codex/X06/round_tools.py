"""X06 card normalization, reviewed replay, and round artifact checks."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import shlex
import stat
import subprocess
import sys
import tempfile
import uuid
import zipfile

WAVE = Path(__file__).resolve().parents[2]
IMAGE = "python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
# The archive is built on the host from reviewed, path-checked bytes.
BOOTSTRAP = """
import io
import os
import sys
import zipfile

os.chdir("/replay")
with zipfile.ZipFile(io.BytesIO(sys.stdin.buffer.read())) as archive:
    archive.extractall()
os.execv(sys.executable, [sys.executable, "-IB", *sys.argv[1:]])
"""
FIELDS = {
    "Claim ID": "claim_id",
    "Lane / sub-task / target": "assignment",
    "Headline (one sentence)": "headline",
    "Claim type": "claim_type",
    "Polarity": "polarity",
    "Exact statement(s)": "statements",
    "Hypotheses / conditions (verbatim)": "conditions",
    "Depends on (repo results with commit, earlier claim IDs, external theorems with exact references)": "depends_on",
    "Proof location (section numbers of this report)": "proof_location",
    "Most fragile step": "fragile_step",
    "Numerical checks done (what, code location, result)": "numerical_checks",
    "What this does NOT show": "does_not_show",
    "Inputs still missing for the target": "missing_inputs",
    "Suggested target status": "suggested_target_status",
    "Proposed next sub-task (at most 3 lines)": "next_subtask",
}
LABEL = re.compile(r"^(" + "|".join(map(re.escape, FIELDS)) + r"):[ \t]*(.*)$")


def read_json(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def write_new(path, contents):
    with path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(contents)


def parse_card(text, metadata):
    lines = text.strip().splitlines()
    if not lines or lines[0] != "=== RESULT CARD ===" or lines[-1] != "=== END CARD ===":
        raise ValueError("card.md must contain a standalone RESULT CARD")
    fields = {}
    key = None
    for line in lines[1:-1]:
        match = LABEL.fullmatch(line)
        if match:
            key = FIELDS[match[1]]
            if key in fields:
                raise ValueError(f"duplicate card field: {match[1]}")
            fields[key] = []
            line = match[2]
        if key is None:
            raise ValueError("unexpected content before Claim ID")
        fields[key].append(line)
    if list(fields) != list(FIELDS.values()):
        raise ValueError("card fields must follow P00 order")
    card = {key: "\n".join(value).strip() for key, value in fields.items()}
    identity = re.fullmatch(r"W4-R([0-9]{2})-(S[1-5])", card["claim_id"])
    if not identity:
        raise ValueError("expected a result claim ID")
    lane, subtask, target = map(str.strip, card.pop("assignment").split("/"))
    card.update(schema_version="wave4-card-1", round=int(identity[1]), slot=identity[2],
                lane=lane, subtask=subtask, target_id=target, verification="NONE")
    card["claim_type"] = card["claim_type"].replace(" ", "_")
    if card["claim_type"] == "FINITE_COMPUTATION":
        card["claim_type"] = "FINITE"
    card["suggested_target_status"] = card["suggested_target_status"].replace("-", "_")
    card["polarity"] = {
        "POSITIVE (toward (N))": "POSITIVE",
        "NEGATIVE (toward a covering, or against a method)": "NEGATIVE",
    }.get(card["polarity"], card["polarity"])
    for key in ("statements", "conditions"):
        card[key] = [card[key]] if card[key] else []
    for key in ("depends_on", "numerical_checks"):
        card[key] = json.loads(card[key])
    if set(metadata) != {"session", "referee", "ledger"}:
        raise ValueError("metadata must supply session, referee and ledger")
    card.update(metadata)
    return card


def validate(card, targets):
    subprocess.run([sys.executable, "-I", str(WAVE / "tools/validate_card.py"),
                    str(card), str(targets)], check=True, timeout=15)


def record(log, event, **details):
    log.write(json.dumps(dict(event=event, **details), ensure_ascii=True) + "\n")
    log.flush()


def stage_inputs(slot, staging, files):
    total = 0
    for name, checksum in files.items():
        if not re.fullmatch(r"code/(?:[A-Za-z0-9_-][A-Za-z0-9_.-]*/)*[A-Za-z0-9_-][A-Za-z0-9_.-]*", name):
            raise ValueError(f"invalid replay input path: {name!r}")
        source = slot / name
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"expected a regular, non-symlink input: {name!r}")
        with source.open("rb") as stream:
            data = stream.read(4 * 1024 * 1024 - total + 1)
        total += len(data)
        if total > 4 * 1024 * 1024 or hashlib.sha256(data).hexdigest() != checksum:
            raise ValueError(f"input budget exceeded or reviewed hash changed: {name!r}")
        output = staging / name
        output.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
        output.write_bytes(data)
        output.chmod(0o444)


def cap_output():
    resource.setrlimit(resource.RLIMIT_FSIZE, (65536, 65536))


def run_sandbox(staging, argv):
    name = "x06-" + uuid.uuid4().hex
    with tempfile.TemporaryDirectory(prefix="x06-docker-") as config, \
            tempfile.TemporaryFile() as stdout, tempfile.TemporaryFile() as stderr, \
            tempfile.TemporaryFile() as payload:
        with zipfile.ZipFile(payload, "w") as archive:
            for path in staging.rglob("*"):
                if path.is_file():
                    archive.write(path, path.relative_to(staging))
        payload.seek(0)
        docker = ["docker", "--config", config]
        command = docker + [
            "run", "--rm", "-i", "--name", name, "--pull=never", "--network=none",
            "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
            "--user=65534:65534", "--cpus=1", "--memory=128m", "--memory-swap=128m",
            "--pids-limit=16", "--ulimit=cpu=5:5", "--ulimit=nofile=64:64",
            "--ulimit=core=0:0", "--log-driver=none",
            "--tmpfs=/replay:size=8m,noexec,nosuid,nodev,mode=1777",
            "--entrypoint=/usr/local/bin/python3", IMAGE, "-IB", "-c", BOOTSTRAP, *argv,
        ]
        try:
            result = subprocess.run(command, stdin=payload, stdout=stdout,
                                    stderr=stderr, timeout=20, preexec_fn=cap_output)
            status = result.returncode
        except subprocess.TimeoutExpired:
            status = "TIMEOUT"
        finally:
            subprocess.run(docker + ["rm", "-f", name], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=10)
        stdout.seek(0)
        stderr.seek(0)
        return status, stdout.read().decode("utf-8", "replace"), stderr.read().decode("utf-8", "replace")


def replay(slot, card, review, log):
    checks = card["numerical_checks"]
    approvals = review["replays"]
    if len(approvals) != len(checks):
        raise ValueError("provide one review entry per numerical check")
    verified = []
    for check, approval in zip(checks, approvals):
        command = check["command"]
        try:
            if approval is None:
                raise ValueError("no reviewer approval")
            mode = approval["mode"]
            if (approval["command"] != command or approval["result"] != check["result"]
                    or mode not in {"SELF_CHECK", "INDEPENDENT_REPLAY"}
                    or not approval["reviewer"].strip()):
                raise ValueError("review does not match the card")
            executable = command
            if mode == "INDEPENDENT_REPLAY":
                executable = approval["checker_command"]
                if executable == command:
                    raise ValueError("independent checker must have a separate command")
                original = shlex.split(command)
                checker = shlex.split(executable)
                if len(checker) < 3 or set(original[2:]) & set(approval["files"]):
                    raise ValueError("independent checker must use separate reviewed files")
            argv = shlex.split(executable)
            if len(argv) < 3 or argv[:2] != ["python3", "-I"] or argv[2] not in approval["files"]:
                raise ValueError("expected python3 -I with a reviewed code/ entry point")
            with tempfile.TemporaryDirectory(prefix="x06-input-") as directory:
                staging = Path(directory)
                staging.chmod(0o755)
                stage_inputs(slot, staging, approval["files"])
                status, stdout, stderr = run_sandbox(staging, argv[2:])
            matches = (status == 0 and stdout == approval["stdout"] and not stderr
                       and len(stdout.encode("utf-8")) < 65536)
            record(log, "REPRODUCED" if matches else "FAILED", command=command,
                   executed=executable, reviewer=approval["reviewer"], mode=mode, files=approval["files"],
                   image=IMAGE, status=status, stdout=stdout, stderr=stderr)
            verified.append(mode if matches else "NONE")
        except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
            record(log, "BLOCKED", command=command, reason=str(error))
            verified.append("NONE")
    if not verified or "NONE" in verified:
        return "NONE"
    return "SELF_CHECK" if "SELF_CHECK" in verified else "INDEPENDENT_REPLAY"


def integrate(slot, metadata, targets, review):
    card = parse_card((slot / "card.md").read_text(encoding="utf-8"), metadata)
    if review["claim_id"] != card["claim_id"]:
        raise ValueError("review claim ID does not match card")
    registered = {target["id"] for target in read_json(targets)["targets"]}
    drift = []
    if card["target_id"] not in registered:
        drift.append("unregistered target")
    assignment = [card[k] for k in ("lane", "subtask", "target_id")]
    if review["assignment"] != assignment:
        drift.append("card does not match planned lane, sub-task and target")
    if review.get("drift_reason"):
        drift.append(review["drift_reason"])
    if card["ledger"]["status"] == "DRIFT" and not drift:
        raise ValueError("existing DRIFT status requires a reason")
    if drift:
        card["ledger"]["status"] = "DRIFT"
    card_path = slot / "card.json"
    log_path = slot / "replay.log"
    if card_path.exists() or log_path.exists():
        raise ValueError("use a fresh staging slot for a replay attempt")
    with tempfile.TemporaryDirectory(prefix="x06-card-") as directory:
        candidate = Path(directory) / "card.json"
        candidate.write_text(json.dumps(card), encoding="utf-8")
        with log_path.open("x", encoding="utf-8") as log:
            if drift:
                record(log, "DRIFT", claim_id=card["claim_id"], reasons=drift)
            try:
                validate(candidate, targets)
            except subprocess.SubprocessError as error:
                record(log, "INVALID_CARD", reason=str(error))
                raise
            card["verification"] = replay(slot, card, review, log)
        contents = json.dumps(card, ensure_ascii=False, indent=2) + "\n"
        candidate.write_text(contents, encoding="utf-8")
        validate(candidate, targets)
        write_new(card_path, contents)
    return int(bool(card["numerical_checks"]) and card["verification"] == "NONE")


def manifest(root):
    rows = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        mode = path.lstat().st_mode
        if not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)):
            raise ValueError(f"non-regular round entry: {relative!r}")
        if relative == "SHA256SUMS" or stat.S_ISDIR(mode):
            continue
        if re.search(r"[\\\x00-\x1f\x7f]", relative):
            raise ValueError(f"unsafe checksum path: {relative!r}")
        with path.open("rb") as stream:
            checksum = hashlib.file_digest(stream, "sha256").hexdigest()
        rows.append(f"{checksum}  {relative}\n")
    if not rows:
        raise ValueError("round folder contains no files")
    return "".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    slot = commands.add_parser("slot")
    for argument in ("slot", "metadata", "targets", "review"):
        slot.add_argument(argument, type=Path)
    for action in ("seal", "verify-seal"):
        commands.add_parser(action).add_argument("round", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "slot":
            return integrate(args.slot.resolve(), read_json(args.metadata), args.targets,
                             read_json(args.review))
        expected = manifest(args.round)
        path = args.round / "SHA256SUMS"
        if args.action == "seal":
            write_new(path, expected)
        elif path.read_bytes() != expected.encode("utf-8"):
            raise ValueError("SHA256SUMS does not match the current round files")
        print("SHA256SUMS OK" if args.action == "verify-seal" else "SHA256SUMS written")
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        parser.exit(2, f"X06: {error}\n")


if __name__ == "__main__":
    sys.exit(main())
