import sys
from pathlib import Path

path = sys.argv.pop(1)
s = Path(path).read_text()

def edit(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b, 1)

for a, b in (
    ("2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f",
     "24ec6642ea937e03024983f708fe9554be37776fb48f9ee0b2e86d0252bc09da"),
    ("origin==(9,)+(0,)*8", "origin==(2,2)+(0,)*7"),
    ("((a-5)%11,(5*(a-5)+3*(b-7))%11)",
     "((a-8)%11,(5*(a-8)+3*(b-9))%11)"),
    ("(10,7,3,1,6,6,1,4)+(0,)*10", "(4,1,5,4,6,6,1,9)+(0,)*10"),
    ("(8,4,3,9,8,8,5,8)+(0,)*10", "(9,5,10,3,8,8,5,9)+(0,)*10"),
    ("e51fc12edcf6bb9bdff06a2705481d34c2eb26309dd7106bbd23ebfea4fffb3b",
     "8decaeae90798f98fea850f765ab984b516a4e978363c9d9033981efd4f8aaa6"),
    ("ed55b7681ea9d77b7bb52c6ef759e9590089718852b42a144599caefaa13a37a",
     "cd8d5edbaad2a84e43f627210bad55c9b261c973b0441334d0634005fe63d28d"),
    ("868caf08e82ae93bcb4f362ec542ba2fcccc41bfc8cb2bc2e40725a16fed6b10",
     "1f08d40fd1da520d66bad62380253782a9b41753dc57d3736b759d9872dc4f3b"),
):
    edit(a, b)

edit(
    "        assert out==tuple({0:c} if c else {} for c in (1,9,1,0,3,8))",
    """        assert out==tuple({0:c} if c else {} for c in (0,5,3,4,9,3))
        assert tuple(g.get(0,0)%p for g in U)==(1,8,2,3,10)
        assert all(not e or v%p==0 for g in U for e,v in g.items())
        print("CORNER-INPUT",tuple(g.get(0,0)%p for g in U),flush=True)""",
)
exec(compile(s, path, "exec"), {})
