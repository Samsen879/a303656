from pathlib import Path
from math import gcd, isqrt, lcm, prod
rows_expected = [[5,0],[7,0],[11,0],[19,0],[31,0],[47,0],[71,1],[83,51],[103,69],[131,37],[151,45],[163,77],[191,0],[239,202],[263,223],[311,111],[331,159],[347,133],[383,189],[463,427],[467,213],[503,219],[751,349],[971,477],[1187,575],[2203,1089],[2467,2435],[2579,1275],[2963,2922],[3323,1390],[4259,2093]]
base=Path(__file__).with_name("verify47.py").read_text()
pre, rest=base.split("N = 30*lcm(",1)
rest=rest.split("\ndef mul",1)[1].split("\ndef rootset",1)[0]
exec(pre+"N=30*prod(p*p for p,t in rows_expected if p!=5)\ndef mul"+rest)
B=n+66*(T//67)+67*T*21513
V=67*T*479**2*3559**2
for p,r in rows_expected:
    if p==5:
        assert raw(pw(g,B,D,5),1,0,5)==r
    else:
        assert p%4==3 and gcd(2*D,p)==1
        assert all(p%d for d in range(2,isqrt(p)+1))
        assert pw(g,4*V,D,p*p)==(1,0)
        assert raw(pw(g,B,D,p),1,0,p)==r
    print(p,r)
