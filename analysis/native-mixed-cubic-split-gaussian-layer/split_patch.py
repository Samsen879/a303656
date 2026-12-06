# split_patch.py
from pathlib import Path
import re

src = Path("qr.cpp").read_text()
src, count = re.subn(
    r"(constexpr int n\s*=\s*)10\s*;", r"\g<1>20;", src
)
assert count == 1 and src.count("const Vec g=S;") == 1
assert src.count("39000") == 1
src = src.replace("39000", "18981").replace("const Vec g=S;", r"""
    I root=2;
    for (int bits=1; bits<depth; bits*=2) {
        I mod,inv,den=2*root;
        mpz_pow_ui(mod.get_mpz_t(),five.get_mpz_t(),std::min(depth,2*bits));
        assert(mpz_invert(inv.get_mpz_t(),den.get_mpz_t(),mod.get_mpz_t()));
        root=(root-(root*root+1)*inv)%mod;
        if (root<0) root+=mod;
    }
    assert((root*root+1)%P==0);
    for (int i=0; i<10; ++i) {
        S[i+10]=S[i]*root%P;
        B[i+10][i+10]=1;
    }
    const Vec g=S;""")
Path("qr20.cpp").write_text(src)
