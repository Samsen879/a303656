**Verified the N6 finite exclusion.** I rebuilt both enumeration chains from the shared evidence with receipt writes redirected to memory. There are zero ordinary-height seven-row targets in the stated domain of **112,504 distinct non-3 minus bodies × 805,306,368 plus29 words × all legal 3-power allocations**. The body count is a count of divisors. The plus domain consists of the \(3\cdot2^{28}\) exponent assignments of the specified coprime blocks.

### Coverage and counts

- The ten #2058 anchors generate **14,063** distinct active minus bodies by at most one block insertion and one deletion. The eight allocations of \(2,956353,5301533\) give 112,504 bodies. My separate enumeration hashed the lexicographically sorted 76-byte exponent vectors to `8ad3909d363af7f9be4dfcbf02624b783a82ba0e96d9729f4f640b927ffe4b22`.
- **Interior minus phase.** The mod-3 head forces the plus phase to an endpoint. Plus reciprocity allows phase zero. The first replay regenerated all **8,749** plus words passing the necessary integer height bound and found zero simultaneous \(956353/5301533\) base-residue matches. The second replay retained **999** seven-row necessary shelves and also found zero matches. Their respective **144,488** and **105,659** phase-state counts are necessary envelopes.
- **Endpoint minus phase.** Both replays recovered the same **26** states passing the necessary minus-side height bound. The common phase quotient over all plus29 words produced **42** word matches, or **84** phase classes before identifying the sign pairs. Four words admitted an ordinary-height phase, but all four phases missed their required residue classes. The **10** words with the required dyadic head form **five** complementary pairs whose larger body already exceeds the coordinate height bound.

### Physical phase pair and controls

Write \(ab=A\), \(de=S\), and \(2U=a^2+b^2+d^2+e^2\). For a fixed pair of non-3 bodies, **at most one phase pair can satisfy ordinary height and \(U\equiv27\bmod64\)**. The exact inequalities \(2V-2S<17A/4\) and \(2V-2A<17S/4\) force \(A/4<a^2<4A\) and \(S/4<d^2<4S\). Orient the minus factors so \(a=2r\), \(8\mid b\). The other even split, \((v_2(a),v_2(b))=(2,2)\), fails the head modulo 16. Since \(S\equiv25\bmod128\), the head becomes \(r^2\equiv d^4\bmod32\). Modulo 16 this determines the minus phase parity. The resulting value modulo 32 then determines the plus phase parity. Phases of a fixed parity differ by a factor of at least nine in the coordinate, while each open balance interval has endpoint ratio four. The replay recovered the unique pair \((22366,0)\) for tag `1462114907`. The adjacent pair \((22367,0)\) passes ordinary height but gives \(U\equiv43\bmod64\).

I replayed #2058 against the byte-identical audit fixture. All ten original targets pass ordinary height, both Gaussian identities, both heads, and all 42 inert comparisons. Tag `861144091` misses \(956353\). The other nine miss \(5301533\). I replayed #2120 separately and reproduced its **52 phase-address classes, 276 joint targets, and zero hits**. Its control tags are `1134487387` and `348296795`. Its 27-block plus stock embeds in plus29, but **none of its 14 minus representatives belongs to the N6 family**, even after exchanging the two minus factors.

The two **height-failing seven-row controls** rebuild as literal integers. Each passes both Gaussian identities, both heads, all seven exact prime-square rows, and all 42 inert checks. With \(n=25+U^2\) and \(H=25+B^2\), their exact height failures are:

| Address | \(U\bmod2^{32}\) | \(\lfloor\log_2(n/H)\rfloor\) |
|---:|---:|---:|
| 141 | 4191341915 | 111755 |
| 1617 | 727818523 | 128585 |

In each case a non-3 minus body alone exceeds \(\lfloor\sqrt{2V}\rfloor\), so **every** reallocation of the minus phase fails ordinary height. The unrestricted original \(D=1\) seventh remains open.

### Read-only replay

The evidence manifest passed all **107** checks. Its SHA-256 is `9ca3d70468cb01d6914eb3ed42e2d30f3a2d15fc5c05c25b6594c0941ee8e7f9`. The #2058 fixture SHA-256 is `e9616d907ef88afe7362ce3d5d1ab21223d542d20d9e4eb49b4dcc4121becd19`. These commands regenerate the scoped results without writing receipts to disk.

```bash
cd n6
sha256sum -c SHA256SUMS.txt
python3 -B -u - <<'PY'
from pathlib import Path
import runpy, sys

base = Path.cwd()
outputs = {}
original_text, original_bytes = Path.read_text, Path.read_bytes

def read_text(path, *args, **kwargs):
    key = path.resolve()
    return outputs[key] if key in outputs else original_text(path, *args, **kwargs)

def read_bytes(path, *args, **kwargs):
    key = path.resolve()
    return outputs[key].encode() if key in outputs else original_bytes(path, *args, **kwargs)

def write_text(path, value, *args, **kwargs):
    key = path.resolve()
    assert key.is_relative_to(base) and key.suffix == ".json"
    outputs[key] = value
    return len(value)

Path.read_text, Path.read_bytes, Path.write_text = read_text, read_bytes, write_text
for rel in """
chart_audit/rebuild_menu.py
independent/rebuild.py
elimination/two_phase_uniqueness.py
independent/out_of_height_controls.py
independent/plus_catalog_dual.py
independent/exchange_neighbors_release.py
independent/release_endpoint_phase.py
independent/endpoint_dyadic_certificate.py
chart_audit/endpoint_shelves.py
chart_audit/audit_exchange_release_family.py
chart_audit/audit_release_endpoints.py
root/five_large_complements.py
""".split():
    source = base / rel
    original_path = sys.path[:]
    sys.path.insert(0, str(source.parent))
    runpy.run_path(str(source), run_name="__main__")
    sys.path[:] = original_path
PY
```

The original [exact N6 replay archive](N6_D1_replay.zip) has SHA-256 `f5697570fac980f7df906f2a6ade68ce2856706672cdaa3265929ae29413d6b0`. Extract it and enter `n6`; no absolute workspace path is required. The package contains exploratory material, explicitly excluded from the finite certificate and from the literal ordinary-height claim.
