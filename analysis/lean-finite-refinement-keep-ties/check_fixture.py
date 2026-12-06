#!/usr/bin/env python3
"""Independent exact oracle for the pinned synthetic inputs."""
import csv
from fractions import Fraction
from pathlib import Path


def main():
    rows = {}
    fixture = Path(__file__).with_name("fixture.csv")
    with fixture.open(newline="") as handle:
        for row in csv.DictReader(handle):
            key, seen, weight, hit = (int(row[k]) for k in ("key", "seen", "weight", "hit"))
            known, pending = rows.setdefault(key, ([], []))
            (known if seen else pending).append((weight, hit))

    def weight(atoms):
        return sum(mass for mass, _ in atoms)

    def hits(atoms):
        return sum(mass * hit for mass, hit in atoms)

    totals = {key: weight(known + pending) for key, (known, pending) in rows.items()}
    true_scores = {
        key: Fraction(hits(known + pending), totals[key])
        for key, (known, pending) in rows.items()
        if totals[key]
    }
    assert true_scores == {10: Fraction(1, 2), 20: Fraction(1, 2), 30: Fraction(1, 5)}
    eligible = list(true_scores)
    for _, pending in rows.values():
        pending[:] = [(mass, hit) for mass, hit in pending if mass]
    initial = sum(weight(pending) for _, pending in rows.values())
    discarded, spent, revealed = 0, 0, 0
    weak_cut_tie = False

    while True:
        lower = {key: Fraction(hits(rows[key][0]), totals[key]) for key in eligible}
        upper = {
            key: Fraction(hits(rows[key][0]) + weight(rows[key][1]), totals[key])
            for key in eligible
        }
        if 10 in lower and 20 in upper and not rows[10][1] and rows[20][1]:
            weak_cut_tie |= upper[20] == lower[10] == true_scores[10] == true_scores[20]
        survivors = [key for key in eligible if all(upper[key] >= lo for lo in lower.values())]
        discarded += sum(weight(rows[key][1]) for key in eligible if key not in survivors)
        eligible = survivors
        next_key = next((key for key in eligible if rows[key][1]), None)
        if next_key is None:
            break
        known, pending = rows[next_key]
        atom = pending.pop(0)
        known.append(atom)
        spent += atom[0]
        revealed += 1

    assert eligible == [key for key, val in true_scores.items() if val == max(true_scores.values())]
    assert (initial, revealed, spent, discarded) == (8, 5, 7, 1)
    assert weak_cut_tie
    print("Oracle OK: maxima [10, 20]; 5 reveals; 7 mass resolved; 1 mass pruned")
    print("Oracle OK: weak cutoff would prune an exact maximum tie; key 40 has zero eligible mass")


if __name__ == "__main__":
    main()
