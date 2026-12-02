"""Check this seal and reproduce both the original failure and repaired receipts."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from pathlib import Path
from subprocess import run
from sys import executable

HERE = Path(__file__).resolve().parent


def main():
    p = ArgumentParser()
    p.add_argument("--full", action="store_true")
    full = p.parse_args().full
    manifest = loads((HERE/"manifest.json").read_text())
    for file, digest in manifest.items():
        assert sha256((HERE/file).read_bytes()).hexdigest() == digest, file
    raw = (HERE/"C2-replay.py").read_text()
    fixed = raw.replace("root(root(D**3))", "root(root(D**3,grid=10**60))")
    assert raw.count("root(root(D**3))") == 1
    assert fixed == (HERE/"C2-directed-repair.py").read_text()
    commands = [("C2-replay.py", "C2-replay.txt", 1, []),
                ("C2-directed-repair.py", "C2-directed-repair.txt", 0, []),
                ("diagnose.py", "diagnose.txt", 0, []),
                ("bands.py", "bands.txt", 0, [])]
    if full:
        commands.append(("check.py", "controls.txt", 0, ["--full"]))
    for name, receipt, rc, args in commands:
        proc = run([executable, "-I", "-B", name, *args], cwd=HERE, capture_output=True)
        assert proc.returncode == rc, (name, proc.stderr)
        assert proc.stdout == (HERE/"receipts"/receipt).read_bytes(), name
        if rc:
            assert proc.stderr.rstrip().endswith(b"AssertionError")
        print("PASS", name, "(expected assertion failure)" if rc else "")


if __name__ == "__main__":
    main()
