"""Render exact-panel statistics. Decimal endpoints are rounded outwards."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import periods_and_margins, read_csv


def bound(x, upper=False):
    scaled = Q(x)*1000
    value = -((-scaled)//1) if upper else scaled//1
    sign = "-" if value < 0 else ""
    return f"{sign}{abs(value)//1000}.{abs(value)%1000:03d}"


def interval(xs):
    return f"[{bound(min(xs))}, {bound(max(xs), True)}]"


def main():
    data = Path(__file__).resolve().parent / "data"
    diagnostics = []
    print("| Panel | Primes | Post-head greedy inflation by order (prime / pp) | "
          "Moment ratio, all / greedy | BBMST pass, all / greedy | Greedy margin by schedule | "
          "Worst all-target uniform margin |")
    print("|---|---:|---|---|---|---|---:|")
    for path in sorted(data.glob("F*")):
        primes, universal = periods_and_margins(path)
        rounds = read_csv(path / "rounds.csv")
        finals = read_csv(path / "final.csv")
        greedy = [r for r in finals if r["strategy"] == "greedy"]
        ratios = [Q(r["sum_E_alpha2"])/Q(r["sum_M2"]) for r in finals]
        greedy_ratios = [Q(r["sum_E_alpha2"])/Q(r["sum_M2"]) for r in greedy]
        margins = [Q(r["margin"]) for r in greedy]
        post = []
        for order in ("prime", "pp"):
            values = [Q(r["inflation"]) for r in rounds if r["strategy"] == "greedy"
                      and r["order"] == order and int(r["k"]) > 3 and r["inflation"]]
            post.append(interval(values) if values else "—")
        margins_by_schedule = []
        for schedule in ("0.05", "0.1", "0.25", "0.5", "c1", "c2"):
            selected = [Q(r["margin"]) for r in greedy if r["schedule"] == schedule]
            margins_by_schedule.append(f"{schedule} {interval(selected)}")
        total_pass = sum(Q(r["margin"]) > 0 for r in finals)
        greedy_pass = sum(x > 0 for x in margins)
        print(f"| {path.name} | {len(primes)} | {' / '.join(post)} | {interval(ratios)} / {interval(greedy_ratios)} | "
              f"{total_pass}/{len(finals)} · {greedy_pass}/{len(greedy)} | "
              f"{'<br>'.join(margins_by_schedule)} | {min(universal)} |")
        counts = {}
        for order in ("prime", "pp"):
            keys = ("c", "order", "schedule")
            subset = [r for r in rounds if r["strategy"] == "greedy" and r["order"] == order]
            for r in subset:
                key = tuple(r[k] for k in keys)
                if key not in counts or Q(r["E_alpha2"]) > Q(counts[key]["E_alpha2"]):
                    counts[key] = r
        dominant = sorted({(r["order"], int(r["power"]), int(r["axis"])) for r in counts.values()})
        group = [r for r in rounds if r["strategy"] == "greedy"]
        diagnostics.append((path.name, dominant,
                                  sum(int(r["shared_positive"]) for r in group),
                                  sum(int(r["shared_pairs"]) for r in group),
                                  sum(int(r["other_positive"]) for r in group),
                                  sum(int(r["other_pairs"]) for r in group)))
    print()
    print("| Panel | Rounds that maximize greedy second moment (order, power, axis) | "
          "Positive covariance, shared 3 or 5 | Positive covariance, other pairs |")
    print("|---|---|---:|---:|")
    for panel, dominant, sp, st, op, ot in diagnostics:
        text = ", ".join(f"{o}/{p}/{a}" for o, p, a in dominant)
        print(f"| {panel} | {text} | {sp}/{st} | {op}/{ot} |")


if __name__ == "__main__":
    main()
