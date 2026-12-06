#!/usr/bin/env python3
"""Derive a scan-only side of the exact six-prime enumerator."""
from hashlib import sha256
from pathlib import Path
from sys import argv

PIN="9d284cbc06bb26ad5a3cf89473605b6a442bced7b6f3a24c32ae48ceca3479d6"

def derive(raw):
    assert sha256(raw).hexdigest()==PIN
    text=raw.decode()
    position=text.index("// Count the full eight-gate set")
    tail=text.index("struct Line {",position)
    text=text[:position]+text[tail:]
    remove="        const AllBandRank complete(base, wheel, gates[6], gates[7], d);\n"
    assert text.count(remove)==1
    text=text.replace(remove,"")
    a=text.index("            std::array<std::array<U,3>,64> totals{};")
    b=text.index("            std::array<Atom,64> atoms{};",a)
    text=text[:a]+'''            U prefix = 0;
            if (!go) return 2;
            for (U i = 0; i < count; ++i) {
                U x, tag;
                if (!(std::cin >> x >> tag) || x < lo || x > hi || !tag || tag >= 64
                    || marked[x % STEP]) return 2;
                marked[x % STEP] = 1;
                const mpz_class u = a + b * x;
                const U n = 1 + (hi - x) / STEP;
                if (n > MAX_VISITS - prefix) return 2;
                prefix += n;
                lines.push_back({x, tag, n, wheel.root(u), u});
            }
            std::cout << "X " << id << ' ' << prefix << '\\n';
'''+text[b:]
    text=text.replace("            if (visits != sum[2] || hits != full[0]) return 3;\n",
                      "            if (hits > visits || visits > prefix) return 3;\n")
    text=text.replace("                if (atoms[t].count != full_by_mask[t]) return 3;\n","")
    # The emission function, both scalar last gates, atom updates, six wheel,
    # step normalization, span/visit limits and per-job guards are unchanged.
    assert "full_by_mask" not in text and "AllBandRank" not in text
    return text.encode()

if __name__=="__main__":
    assert __debug__
    Path(argv[2]).write_bytes(derive(Path(argv[1]).read_bytes()))
