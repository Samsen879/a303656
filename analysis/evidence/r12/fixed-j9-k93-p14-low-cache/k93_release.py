# k93_low14.py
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
    ("(259,153,24,4,9)", "(157,101,14,2,9)"),
    ("(0,0,4)", "(7,0,9)"),
    ("(7,21,0,0,4)", "(85,70,7,0,9)"),
    ("(7,7,0,0,0,0)", "(5,1,0,0,0,0)"),
    ("(6,3,0,0)", "(3,0,0,0)"),
    ("(3,10,0,0,0,0,0)", "(2,8,0,0,0,0,0)"),
    ("(1+4*idx)%p", "(4+3*idx)%p"),
    ("L=(1,7,5,2,2)", "L=(1,7,6,1,1)"),
    ("if idx==1 else", "if idx==6 else"),
    ("if s!=1:", "if s!=6:"),
    ("2*(s-1)**2", "6*(s-6)**2"),
    ("assert i==6", "assert i==3"),
    ("    assert q[2]==0 and not any(q[4:])\n    u,v,w=q[0],q[1],q[3]",
     "    assert not any(q[3:])\n    u,v,w=q[:3]"),
    ("(10+4*u+9*v+6*w)%p", "(6+5*u+8*v+6*w)%p"),
    ("(6+7*u+3*v+5*w)%p", "(6+10*u+2*w)%p"),
    ("a2336aa7594c870d57fef09b75e8396cee0ef8a8c487669ff8ea64086c8d74bf",
     "e0dfd52a3f41bd96ac311d8e748cb9da4df37a2f27b613b1e36a50e6a5cb7569"),
    ("411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b",
     "e5679ce2ae2d3ea8f160e050a5d951c0481a6f829232afc4885ceade8d612576"),
    ("b58c93f9f6c704126850ae18b114111db5700df611b7ba31a1367071bac5edb7",
     "1a4ff991cbe2838d8d337362960827566e65ea052df1a98c96b7488dd262e794"),
]:
    change(old, new)
change("tailblocks=[]", 'rep("len(raw6)==1","len(raw6)==2")\ntailblocks=[]')
sys.argv = [parent, gate, reader, boot, stack]
exec(compile(src, "<K9(3) low-cache replay>", "exec"), {})
