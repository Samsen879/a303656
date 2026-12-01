from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1
            else "a303656-codex-audit/updates").resolve()
p = root / "wave-295/sources"
path = root / "wave-305/sources/2447/replay.py"
blob = path.read_bytes()
assert sha256(blob).hexdigest() == (
    "0aa350897b408aebaf33062e850861485d633d715d116a182cde1250d2605358"
)

def swap(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new, 1)

def smooth(F, rt, c, log_c_lower, G, M):
    T = F(5, 37)*G
    a, b = F(91, 100)*c, F(621, 1000)*c
    e = (rt(F(3, 2)*(M*(1/a+1/b)+F(3, 8)*T/b**2))
         + rt(F(3, 4)*T)/b)
    return e, T/(2*c*log_c_lower-1)

def prefix(F, rt, c, S, Phi):
    a, b = F(91, 100)*c, F(621, 1000)*c
    return (rt(F(3, 4)*Phi)+rt(3*S)/a+rt(F(9, 8)*S)/b)**2

def edit_kernels(a, b):
    a = swap(a, "    high = (root(BH)+root(EH))**2+26*(1+2*u)/c",
             "    e,r=smooth(F,root,c,l,Gs,5*Gs/37-2*Sm/15)\n"
             "    high=(root(BH)+e)**2+r")
    b = swap(b, "    high=(sqrtq(BH)+sqrtq(EH))**2+26*(1+2*uc)/c",
             "    e,r=smooth(Q,sqrtq,c,lc,G,MH)\n"
             "    high=(sqrtq(BH)+e)**2+r")
    a = swap(a, "f*Phi/t**2,f*signed",
             "f*prefix(F,root,c,S,Phi)/t**2,f*signed")
    b = swap(b, "f*Phi/t**2,f*signed",
             "f*prefix(Q,sqrtq,c,SQ,Phi)/t**2,f*signed")
    return tuple(swap(swap(s, "*2**s", "*ELL"),
                      "2**(s-13)", "ELL/2**13") for s in (a, b))

def replay(L, k, j5, B, paid):
    Z, ell = k*2**55, F(L*2**50)
    qc = (((Z-1)//2)**32).bit_length()-1
    hc = ((j5*j5)**32).bit_length()-1
    s = blob.decode()
    s = swap(s, "[32*j-1 for j in range(24,60)]+[960]",
                "[32*j-1 for j in range(24,50)]+[960,qc]")
    s = swap(s, "make(h24,[904])", "make(h24,[hc])")
    lo = s.index("assert t24[1887]")
    hi = s.index("def cutoff_table", lo)
    s = s[:lo] + ("assert t24[qc]==802131219569 and "
                  "t24[960]==798423334454\n\n") + s[hi:]
    s = swap(s, "max(t24[1887],t24[960],t5[904])",
                "max(t24[qc],t24[960],t5[hc])")
    loc = '    ns, nt ="""'
    s = swap(s, loc, "    a,b=edit_kernels(a,b)\n"+loc)
    s = swap(s, '"__name__":"hybrid", "edit":edit}',
                '"__name__":"hybrid", "edit":edit,"edit_kernels":edit_kernels}')
    s = swap(s, 'ns,nt = env["gates"]()', '''ns,nt = env["gates"]()
ns.update(ELL=ELL,smooth=smooth,prefix=prefix)
nt.update(ELL=ELL,smooth=smooth,prefix=prefix)''')
    s = swap(s, "F(693147,10**6)*2**s", "F(693147,10**6)*ELL")
    s = swap(s, "assert c>=2**55 and a>b", "assert c>=2**55 and a>b>Z")
    lo = s.index("    cases =")
    hi = s.index("    for (s,Z,j3,j5,B),paid", lo)
    s = s[:lo] + "    cases=(case,)\n" + s[hi:]
    s = swap(s, "(1177345991,)", repr((paid[0],)))
    s = swap(s, "(1074534816,)", repr((paid[1],)))
    sys.argv = [str(path), str(p/"wave290/window.py"), str(p/"posterior.json")]
    ctx = dict(__name__="__main__", __file__=str(path),
               case=(62, Z, 32768, j5, B), qc=qc, hc=hc, ELL=ell,
               smooth=smooth, prefix=prefix, edit_kernels=edit_kernels)
    exec(compile(s, str(path), "exec"), ctx)

replay(3650, 28, 13000, 1710000000, (1159828505, 1050357370))
replay(3550, 27, 13500, 1740000000, (1180081682, 1068922941))
