#!/usr/bin/env python3
"""Check the X00 CLI and compare the sieve with the frozen reference."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

TOOLS = Path(__file__).resolve().parents[2] / "tools"
sys.path.insert(0, str(TOOLS))
import fibrekit as fk
from fk_batch import period_rows


def cli(*args):
    return subprocess.run([sys.executable, "-IB", str(TOOLS / "fk.py"), *map(str, args)],
                          text=True, capture_output=True)


def output(*args):
    result = cli(*args)
    result.check_returncode()
    return json.loads(result.stdout)


def main():
    cutoff = 100_000
    expected = [
        (p, *fk.periods(p), fk.top_prime(p), fk.top_prime_power(p), max(fk.periods(p)))
        for p in fk.inert_primes(7, cutoff)
    ]
    assert list(period_rows(cutoff)) == expected
    print(f"PASS {len(expected)} period rows against frozen fibrekit through {cutoff}")

    assert output("periods", 19) == dict(h3=9, h5=9, supp=[3], top_prime=3, top_prime_power=9)
    assert output("weights", 7) == {"00": "2/9", "01": "1/3", "10": "1/3", "11": "2/9"}
    assert output("fibre", 7, "01", 0) == [[0, 1], [1, 0], [2, 2]]
    assert output("slice", 31, "00", 5, 3, 0, 0) == [0, 1, 1]
    assert cli("slice", 31, "00", 5, 1, 0, 0).returncode == 2
    assert cli("periods", 15).returncode == 2

    # Evaluate the original congruences on the entire 15-by-15 torus.
    targets = {7: 3, 11: 2}
    expected_uncovered = sum(
        all((pow(9, a, p) + pow(25, b, p)) % p != z for p, z in targets.items())
        for a in range(15) for b in range(15)
    )
    with tempfile.TemporaryDirectory() as directory:
        target_file = Path(directory) / "targets.json"
        target_file.write_text(json.dumps(targets))
        assert output("cover", "00", target_file) == expected_uncovered
        target_file.write_text('{"7": 3, "7": 2}')
        assert cli("cover", "00", target_file).returncode == 2
        target_file.write_text('{"473899": 0}')
        assert "too large" in cli("cover", "00", target_file).stderr

    print("PASS all five CLI commands, direct torus check, and invalid-input guards")


if __name__ == "__main__":
    main()
