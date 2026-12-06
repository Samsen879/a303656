"""One real low-coordinate refinement of the fixed R12 additive ledger."""
import weighted as W

BLOCKED = {
    (0, 1, 3, 4): -69731153,
    (0, 1, 4, 6): -125683339,
    (1, 3, 4, 6): -56408299,
}
CHOSEN = W.SELECTED | {1063}

def margin(row, S):
    return row[3] - sum(row[4][p] for p in S)

def main():
    original = W.make_states()
    A = next(r for r in original if r[:3] == (1, 6, (1, 2, 7, 8)))
    U = sorted((v,p) for p,v in A[4].items() if p not in W.SIX)
    assert W.SIX | {p for v,p in U[:40]} == CHOSEN
    assert len(CHOSEN) == 46
    assert {(c,d,E):margin(r, CHOSEN)
            for r in original for c,d,E in [r[:3]] if margin(r, CHOSEN) <= 0} == {
                (1,6,E):m for E,m in BLOCKED.items()}
    old_domains = W.domains
    def choose(c,d):
        for E,cut in old_domains(c,d):
            if (c,d) == (1,6) and E in BLOCKED:
                yield tuple(r for r in E if r != 4), cut
            else:
                yield E,cut
    W.domains = choose
    try:
        refined = W.make_states()
    finally:
        W.domains = old_domains
    delta = [(before[:3],after[:3],margin(after,CHOSEN))
             for before,after in zip(original,refined) if before[:3]!=after[:3]]
    assert len(delta)==3
    min_margin = min((margin(r,CHOSEN), *r[:3]) for r in refined)
    assert min_margin[0]>0
    assert next(r for r in refined if r[:3]==A[:3])==A
    assert U[40][0]>margin(A,CHOSEN)
    print("replaced domains:",delta)
    print("PASS: 46 rows on the full refined 180-branch selector",min_margin)
    print("47 impossible for the revised fixed additive ledger, keeping six")

if __name__ == '__main__':
    main()
