from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

U = Path(sys.argv[1] if len(sys.argv) > 1
         else "a303656-codex-audit/updates").resolve()
D = U / "wave-295/sources"

def read(p, h):
    b = p.read_bytes()
    assert sha256(b).hexdigest() == h, p
    return b.decode()

def edit(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b, 1)

atanh = read(D/"inherited-independent-tail.py",
    "f39d52fda5ff7ca28fd547cf27da2b53c5385affd834c98cfb2b8f633c58a6f1")
power = read(D/"s62_tail.py",
    "4fa6be5a0101803f6a0f9af01d94217c5a8e6a7cd2557bc85a850ae452a58ab5"
).split("\nZ,H3,H5,LZ =")[0]
P = U/"wave-306/sources/2451/replay.py"
replay = read(P,
    "a963b575c07ad2f244341e4b2cc5098f343d7d4ac7bc1ed509e66a7bc22d60d0"
).split("\nreplay(True)")[0]

# L, Z, sqrt(H3), sqrt(H5), paid tail, both payments, both mesh ceilings
cases = [
    (3650, 28*2**55, 32768, 13000, 1710000000,
     1159828505, 1050357370, 1704123528, 1700246939),
    (3550, 27*2**55, 32768, 13500, 1740000000,
     1180081682, 1068922941, 1736251464, 1732322264),
    (2048, 2**59, 27554, 15092, 2620000000,
     1663207049, 1515164503, 2618767959, 2612952226),
]

def smooth(F, r, c, l, G, M):
    T = F(5,37)*G
    a, b = F(91,100)*c, F(621,1000)*c
    return (r(F(3,2)*(M*(1/a+1/b)+F(3,8)*T/b**2))
            + r(F(3,4)*T)/b, T/(2*c*l-1))

def prefix(F, r, c, S, Phi):
    return (r(F(3,4)*Phi)+r(3*S)/(F(91,100)*c)
            + r(F(9,8)*S)/(F(621,1000)*c))**2

def kernels(a, b):
    a = edit(a, "    high = (root(BH)+root(EH))**2+26*(1+2*u)/c",
             "    e,r=smooth(F,root,c,l,Gs,5*Gs/37-2*Sm/15)\n"
             "    high=(root(BH)+e)**2+r")
    b = edit(b, "    high=(sqrtq(BH)+sqrtq(EH))**2+26*(1+2*uc)/c",
             "    e,r=smooth(Q,sqrtq,c,lc,G,MH)\n"
             "    high=(sqrtq(BH)+e)**2+r")
    a = edit(a, "f*Phi/t**2,f*signed",
             "f*prefix(F,root,c,S,Phi)/t**2,f*signed")
    b = edit(b, "f*Phi/t**2,f*signed",
             "f*prefix(Q,sqrtq,c,SQ,Phi)/t**2,f*signed")
    if ELL == 2**61:
        a = edit(a, "d.append(PhiI)", "d.append(F(47,500)*PhiI)")
        b = edit(b, "ds.append(PhiI)", "ds.append(Q(47,500)*PhiI)")
    return a, b

def tails(L, Z, i, j, B, ea, ep):
    threshold = "F(251,100)*8" if L == 2048 else "F(250637,12000)"
    guard = ("assert LZ>40\n"
             "    assert ln(F(3))[0]-log2[1]/H3>F(2197,2000)\n"
             "    assert ln(F(H3))[0]+ln(F(2197,2000))[0]>" + threshold)
    sa = edit(atanh, "assert LZ>40 and ln(F(H3))[0]>F(251,12)", guard)
    sp = power
    if L == 2048:
        sa = edit(sa, "ALPHA/10+F(3,185)", "ALPHA/10+F(5,296)")
        sp = edit(sp, "alpha/10 + F(3,185)", "alpha/10 + F(5,296)")
    aa, pp = {"__name__":"audit"}, {"__name__":"audit"}
    exec(sa, aa)
    exec(sp, pp)
    e = Z.bit_length()-1
    t = 1-F(2**e,Z)
    lower = e*pp["L2"] + sum(t**v/v for v in range(1,65))
    v = aa["for_point"](Z, i*i, j*j, sub=24)
    w = pp["tail"](Z, i*i, j*j, lower, True)
    assert (v[-1], w[-1]) == (ea, ep) and max(ea, ep) < B
    print("complete tails", L, v, w, flush=True)

def window(L, Z, i, j, B, safe, tight):
    global ELL
    ELL = F(L*2**50)
    point = (61 if L == 2048 else 62, Z, i, j, B)
    r = edit(replay, "}[earlier]", "}.get(earlier,expected)")
    key = '    keys = ("caps_safe_K42_lt_2_over_3", "caps_finite_K42_lt_277_over_1000")'
    snippet = """
    cases=(point,)
    expected=((safe,),(tight,))
    marker='    ns, nt ='+chr(34)*3
    src=swap(src,marker,"    a,b=kernels(a,b)"+chr(10)+marker)
    src=swap(src,'"__name__":"hybrid", "edit":edit}',
                 '"__name__":"hybrid", "edit":edit,"kernels":kernels}')
    line='data = json.loads(read(posterior,'
    src=swap(src,line,'ns.update(smooth=smooth,prefix=prefix)'+chr(10)
                      +'nt.update(smooth=smooth,prefix=prefix)'+chr(10)+line)
    src=swap(src,"assert c>=2**55 and a>b","assert c>=2**55 and a>b>Z")
"""
    r = edit(r, key, snippet+key)
    ex = '    exec(compile(src, str(wrapper), "exec"), env)'
    r = edit(r, ex,
             '    env.update(kernels=kernels,smooth=smooth,prefix=prefix)\n'+ex)
    sys.argv = [str(P), str(U)]
    ns = dict(__name__="audit", point=point, safe=safe, tight=tight,
              kernels=kernels, smooth=smooth, prefix=prefix)
    exec(compile(r, str(P), "exec"), ns)
    if L != 2048:
        # Use the already audited upper budgets at 1887, 960 and 904.
        ns["ct"] = (lambda c: lambda A,s: c(A,62))(ns["ct"])
        assert (((Z-1)//2)**32).bit_length()-1 <= 1887
        assert ((j*j)**32).bit_length()-1 <= 904
    ns["replay"](L == 2048, 0 if L == 2048 else 4096-L)

for L, Z, i, j, B, safe, tight, ea, ep in cases:
    window(L, Z, i, j, B, safe, tight)
    tails(L, Z, i, j, B, ea, ep)

window(2048, 2**59, 27554, 15092, 0, 1314044300, 1166001755)
