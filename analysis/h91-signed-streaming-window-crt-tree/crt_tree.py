from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys

SOURCE = (
    "69b52a47db68b093644636f8b7e8fd0b1e3000adc432a21dfaebbda054a97d17",
    "c2bb20cafe56260538ed6d7effed32f68f7f690e59ef4a0a9559c0f12a7cd67c",
)
ROOTS = "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a"
LONG_DEPTH = "29f1418933657e6a48e4324b357d0c0d8732888f589c96a022c59629486dfe83"
WINDOW = {
    "offset": (1000001234567, 1000101234567,
        "abd1585c9743695f04bd977509d5a423c74e136eff9d4324af9b36099c6ba641",
        "6a691fcc7cb2c7cebcf3dc7f448866a8cad6b17c3cc3bd6cb98146326c64a883",
        345, 88060649),
    "long": (0, 10**12, LONG_DEPTH,
        "b89395ad4881b092623ffd57f3f6491b3316b164d52c72493d1119daad8d68d3",
        558, 880605995813),
}

def digest(obj):
    return sha256(repr(obj).encode()).hexdigest()

def checked(path, expected):
    data = Path(path).read_bytes()
    assert sha256(data).hexdigest() == expected, path
    return data.decode("utf-8")

def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new, 1)

def prefix(moment_path, verify_path, frozen, A, B, depth_sha):
    source = checked(moment_path, SOURCE[0])
    v = {}
    exec(compile(checked(verify_path, SOURCE[1]), verify_path, "exec"), v)
    marker = "\nN,J = Counter(),Counter()"
    assert source.count(marker) == 1
    source = source.split(marker, 1)[0]
    old_loop = (
        "for p in range(3,65001,4):\n"
        "    if any(p%d == 0 for d in range(2,isqrt(p)+1)):\n"
        "        continue\n"
        "    T,S = orbit(p)\n"
        "    if not S:\n"
        "        continue"
    )
    for old, new in (
        ('v = run_path("verify.py")', ''),
        ("H = 10**12", "H = B-A"),
        ("return (H-1-a)//m-(-1-a)//m",
         "return (B-1-a)//m-(A-1-a)//m"),
        (old_loop, "for p,(T,S,_) in frozen:"),
        (LONG_DEPTH, depth_sha),
    ):
        source = replace_once(source, old, new)
    ns = dict(v=v, frozen=frozen, A=A, B=B)
    exec(compile(source, moment_path + ":pinned-prefix", "exec"), ns)
    assert ns["roots_log"] == frozen
    return ns

def components(rows, frozen, count, join):
    scope = {p: p*T for p, (T, _, _) in frozen}

    def multiply(left, right):
        result = Counter()
        for (a, m), c in left.items():
            for (b, n), d in right.items():
                v = join(a, m, b, n)
                if v is not None and count(*v):
                    result[v] += c*d
        return {v: c for v, c in result.items() if c}

    todo = set(rows)
    answer = []
    while todo:
        group = {min(todo)}
        while True:
            larger = group | {p for p in todo
                              if any(gcd(scope[p], scope[q]) > 1
                                     for q in group)}
            if larger == group:
                break
            group = larger
        todo -= group
        product = {(0, 1): 1}
        for p in sorted(group):
            factor = Counter({(0, 1): 1})
            for a, m, c in rows[p]:
                factor[a, m] -= c
            product = multiply(product, factor)
        union = Counter({(0, 1): 1})
        union.subtract(product)
        answer.append((sorted(group), {v: c for v, c in union.items() if c}))
    return answer

def tree(A, U, count, join, cut):
    work = Counter()

    def visit(a, m, start, depth):
        work["nodes"] += 1
        n = count(a, m)
        if not n or start == len(U):
            return n, n
        if n == 1:
            work["point"] += 1
            k = A + (a-A) % m
            z = int(not any(sum(c for (b, q), c in G.items() if k % q == b)
                            for G in U[start:]))
            return z, z
        lo = hi = n
        total = largest = 0
        for i in range(start, len(U)):
            child = Counter()
            for (b, q), c in U[i].items():
                work["joins"] += 1
                v = join(a, m, b, q)
                if v is not None and count(*v):
                    child[v] += c
            hit = sum(c*count(*v) for v, c in child.items())
            assert 0 <= hit <= n
            if hit == n:
                return 0, 0
            if not hit:
                continue
            if depth == cut:
                total += hit
                largest = max(largest, hit)
                continue
            for (b, q), c in child.items():
                if c:
                    l, h = visit(b, q, i+1, depth+1)
                    lo -= max(c*l, c*h)
                    hi -= min(c*l, c*h)
        if depth == cut:
            return max(0, n-total), n-largest
        return max(0, lo), min(n, hi)

    return visit(0, 1, 0, 0), work

def work_cap(sizes, depth):
    e = [1] + [0]*(depth+1)
    for s in sizes:
        for j in range(depth+1, 0, -1):
            e[j] += s*e[j-1]
    return sum(e[:-1]), sum(e[1:])

def raw_control(ns, frozen, A, length):
    R, M, pell = (ns["v"][key] for key in ("R", "M", "pell"))
    W = ns["W"]
    banned = set()
    for p, _ in frozen:
        u, z = pell(2*(R+M*A), p)
        g, h = pell(2*M, p)
        for i in range(length):
            if W(z) % p == 0:
                e, q = 1, p*p
                while W(pell(2*(R+M*(A+i)), q)[1]) % q == 0:
                    e, q = e+1, q*p
                if e % 2:
                    banned.add(i)
            u, z = (u*g+250*z*h) % p, (u*h+z*g) % p
    return length-len(banned)

def main():
    mode, ledger_path, moment_path, verify_path, depth = sys.argv[1:]
    A, B, depth_sha, component_sha, terms, known = WINDOW[mode]
    raw = json.loads(Path(ledger_path).read_text(encoding="utf-8"))
    frozen = [(p, (T, S, first)) for p, (T, S, first) in raw]
    assert digest(frozen) == ROOTS
    assert len(frozen) == 103 and sum(len(S) for _, (_, S, _) in frozen) == 221
    ns = prefix(moment_path, verify_path, frozen, A, B, depth_sha)
    C = components(ns["rows"], frozen, ns["count"], ns["join"])
    assert digest([(P, sorted(G.items())) for P, G in C]) == component_sha
    U = [G for _, G in C if G]
    assert len(U) == 92 and sum(map(len, U)) == terms
    for G, J in combinations(U, 2):
        assert all(gcd(m, n) == 1 for _, m in G for _, n in J)
    product = 1
    mins = sorted(min(m for _, m in G) for G in U)
    for d, m in enumerate(mins, 1):
        product *= m
        if product >= B-A:
            break
    print("root/depth/component", ROOTS, depth_sha, component_sha)
    print("singleton depth", d, "smallest moduli", mins[:d])
    cut = None if depth == "exact" else int(depth)
    assert cut is None or cut >= 0
    if cut is not None:
        print("node/join caps", work_cap(list(map(len, U)), min(d, cut)))
    interval, work = tree(A, U, ns["count"], ns["join"], cut)
    print("survivor interval", interval, "work", dict(work))
    assert interval[0] <= known <= interval[1]
    if cut is None:
        assert interval == (known, known)
    if mode == "offset":
        assert raw_control(ns, frozen, A, 4096) == 3625
        print("original Pell control: 3625 survivors in first 4096")

if __name__ == "__main__":
    main()
