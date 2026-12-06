import sys
from pathlib import Path

path = sys.argv.pop(1)
s = Path(path).read_text()

def edit(a,b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a,b,1)

for a,b in (
 ("2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f",
  "c68ac248422db49a5ae86529fd9b936e1ac095c6c145558dd8e8f972f0a1594a"),
 ("origin==(9,)+(0,)*8","origin==(7,1)+(0,)*7"),
 ("((a-5)%11,(5*(a-5)+3*(b-7))%11)",
  "((a-7)%11,(5*(a-7)+3*(b-4))%11)"),
 ("(10,7,3,1,6,6,1,4)+(0,)*10","(3,0,9,10,6,6,1,8)+(0,)*10"),
 ("(8,4,3,9,8,8,5,8)+(0,)*10","(0,7,2,2,8,8,5,0)+(0,)*10"),
 ("e51fc12edcf6bb9bdff06a2705481d34c2eb26309dd7106bbd23ebfea4fffb3b",
  "e8ba6b6191d4e279c7e727fa75f7edd8484e2fcc6b1d6d0c62d02f1291ecd5fa"),
 ("ed55b7681ea9d77b7bb52c6ef759e9590089718852b42a144599caefaa13a37a",
  "ff4a3b1c68e1e562136a7c3ef76687855d0023122482ec5f95abea7c487fe107"),
 ("868caf08e82ae93bcb4f362ec542ba2fcccc41bfc8cb2bc2e40725a16fed6b10",
  "6246188d276db15cdf740ac873e2a89061ac9e2e099b464e8d39ff615c0a98b4"),
):
    edit(a,b)

a = "        assert out==tuple({0:c} if c else {} for c in (1,9,1,0,3,8))"
edit(a,'''        assert out==tuple({0:c} if c else {} for c in (4,8,3,10,3,4))
        assert tuple(g.get(0,0)%p for g in U)==(8,1,7,4,10)
        assert all(not e or v%p==0 for g in U for e,v in g.items())
        print("CORNER-INPUT",tuple(g.get(0,0)%p for g in U),flush=True)''')
a = '    print("GATE16",q,ab,(x,y),c,L,flush=True)'
edit(a,'''    cx=(0,1,2,7,5,1,4,6,3,8,7)
    cy=(0,10,8,8,2,10,7,1,4,4,6)
    assert c==(cx[x] if x else cy[y])
'''+a)
exec(compile(s,path,"exec"),{})
