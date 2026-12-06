# k910_low14.py
import sys
from hashlib import sha256
from pathlib import Path

parent, gate, reader, boot, stack = sys.argv[1:]
def pin(path, digest):
    assert sha256(Path(path).read_bytes()).hexdigest() == digest, path

pin(gate,   "11db6955bf9e930bfd7ae22a60179d83fa85fbe6e4eadf02dea4cbf699d6a83e")
pin(reader, "ba2405059d1a869adbf78a7d830a66d52da686fa7cea3d0d3755bb65aaf195a1")
pin(boot,   "cf0cf3808a5a28b730760b4abc0167e277b624729bd2d69019c682ec0b1b9168")
S = Path(stack)
pin(S/"thirteenth.py", "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916")
pin(S/"fourteenth.py",  "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697")
src = Path(parent).read_text().rstrip() + "\n"
assert sha256(src.encode()).hexdigest() == (
    "bd7237fcdb594fab05de5bdccda58d7b8b1fc11137410cb8a7dcb536a9403464")

def change(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)

for old, new in [
    ("(259,153,24,4,9)", "(208,127,19,3,9)"),
    ("(0,0,4)", "(9,0,1)"),
    ("(7,21,0,0,4)", "(101,51,9,0,1)"),
    ("(7,7,0,0,0,0)", "(7,0,0,0,0,0)"),
    ("(6,3,0,0)", "(9,3,0,0)"),
    ("(3,10,0,0,0,0,0)", "(8,5,0,0,0,0,0)"),
    ("(1+4*idx)%p", "(10-idx)%p"),
    ("L=(1,7,5,2,2)", "L=(1,8,7,3,2)"),
    ("if idx==1 else", "if idx==7 else"),
    ("if s!=1:", "if s!=7:"),
    ("2*(s-1)**2", "2*(s-7)**2"),
    ("assert i==6", "assert i==10"),
    ("    assert q[2]==0 and not any(q[4:])\n    u,v,w=q[0],q[1],q[3]",
     "    assert not any(q[3:])\n    u,v,w=q[:3]"),
    ("(10+4*u+9*v+6*w)%p", "(1+3*u+4*v+7*w)%p"),
    ("(6+7*u+3*v+5*w)%p", "(3+7*u+7*v+2*w)%p"),
    ("a2336aa7594c870d57fef09b75e8396cee0ef8a8c487669ff8ea64086c8d74bf",
     "db58bd3d600a92473f46887bc7c09ed7ed2c44511825f5fbfbb116588d826df1"),
    ("411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b",
     "0b8f6c6e7b212df66fc2d0cdbb438f50e3129ed4e0f07daaa2fa09fb12b94dab"),
    ("b58c93f9f6c704126850ae18b114111db5700df611b7ba31a1367071bac5edb7",
     "1c155dcd419bdf41a22f5d33cd96dee52b23e0e25183ffcb207909952c5ebacd"),
]:
    change(old, new)

change("tailblocks=[]", r'''
rep("get(1,0)*8%p","get(1,0)*2%p")
rep("R[1]=={a:9*c%p","R[1]=={a:3*c%p")
rep("    b=(u+6*v)%p","    b=(u+6*v+3*w)%p")
rep("idx==6 and not raw6","idx==7 and not raw6")
rep("if idx==6:","if idx==7:")
rep("len(raw6)==1","len(raw6)==2")
rep("    if not a:\n        assert not rr",
    """    if not a:
        assert not rr
        new=({**t0,1:1},)+T[1:]
        W={e-1:c%p for e,c in substitute((R[0],),new)[0].items()
           if c%p and (e&63)==1}
        assert {e:c for e,c in W.items() if e}=={64:5,4096:8,262144:6}
        singular.append(q)""")
singular=[]
tailblocks=[]
''')
src += "\nassert len(singular)==len(set(singular))==11\n"
src += "print('CONORMAL',len(singular),(5,8,6),flush=True)\n"
sys.argv = [parent, gate, reader, boot, stack]
exec(compile(src, "<K9(10) low-cache replay>", "exec"), {})
