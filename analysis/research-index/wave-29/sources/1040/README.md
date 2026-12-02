\(K_9(8)\) 和 \(K_9(9)\) 的完整 \(11^{14}\) 层都已复验，各有 \(231\cdot11^{38}\) 个原坐标根。加上先前九键，固定 **index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)** 的 \(K_9\) 十一键合计为
\[
\boxed{21\cdot11^{40}}.
\]
各键由原自由坐标模 \(11^3\) 唯一区分，计数可直接相加。此合计只含 \(K_9\)。第十五层仍限于先前 \(K_9(4)\) 的同块两点正反控。

### 两键共用的三槽标号

旧标号 \(u+6v+3w\) 在 \(K_9(8)\) 上仍有效，在 \(K_9(9)\) 上只给出 66 个互异的 \((\alpha,\beta)\) 对。实际块地址 \((0,3,3,0^{10})\) 与 \((1,4,8,0^{10})\) 都给旧配对 \((6,5)\)。

两键共用的新标号是
\[
\boxed{\beta=u+2v+9w}.
\]
对每键的 121 个存活图内块，\((\alpha,\beta)\) 都恰遍历 \(\mathbb F_{11}^2\)。我还穷尽了三槽上的 133 个射影线性标号。若 \(\beta=d_0u+d_1v+d_2w\)，则：

- \(K_9(8)\) 的有效标号满足 \(d_2=d_0+4d_1\)，去掉 \([1:0:1]\)。
- \(K_9(9)\) 的有效标号满足 \(d_2=6d_0+7d_1\)，去掉 \([1:8:7]\)。

两条射影直线唯一交于 \([1:2:9]\)。因此在**冻结的原块地址**上，共用线性标号在非零倍数意义下唯一。

### 第十四层覆盖和原式对照

[#972 的冻结覆盖](https://github.com/Samsen879/a303656/blob/496b2ef5fb8feb2979b846988f9d0d0327e3fef0/analysis/native-j9-p13-complete-key-partition/remaining20.py) 在每键给出 1,221 张候选图和 11 张非空图。每键分别执行了 126 节点低缓存和原式高精度重算，逐图系数散列及计数一致。每键切出的 1,331 个块互异，原行 28–31 的末位共 5,324 个零多项式均经系数核对。计数保留每个约化根的 \(p^{25}\) 原坐标权重，其中 \(p=11\)。

| 键 | 唯一存活图 | 其余图的行 15 | 存活图的行 15 | 行 14 在平方根上的 \(t_5\) 系数 |
|---|---:|---|---|---|
| \(K_9(8)\) | \(s=5\) | \(6(s-5)^2\) | \(9\ell^2\)，\(\ell=t_1+2t_2+8t_3+9t_4+3+3u+6v+9w\) | \(\alpha=4+u+w\) |
| \(K_9(9)\) | \(s=0\) | \(10s^2\) | \(5\ell^2\)，\(\ell=t_0+5t_1+6t_2+9t_3+4t_4+1+5u+2v+w\) | \(\alpha=9+8u+9v+w\) |

\(K_9(8)\) 的平方主元实际是 \(t_1\)。将 \(t_0\) 主元写死会丢掉该键的正规形。两键的 110 个 \(\alpha\ne0\) 块均化为 \((\ell^2,y)\)。11 个 \(\alpha=0\) 块均化为 \((\ell^2,\ell y)\)。退化块的行 14 模 \(\ell^2\) 为 \(\ell W\)，其中 \(W\) 的线性部分在两键分别是 \(6t_0+2t_3+10t_4\) 和 \(2t_2+t_3+6t_4\)。这使 \(W\) 可以取代一个独立坐标。于是每键的原坐标计数为 \(p^{25}(110p^{13}+11p^{14})\)。

下列 \(V\) 是给冻结 `raw((1,47,9,0),V,14)` 的未约化整数。我另用有理数卷积及 \(C\) 递推复算了原 33 行。四点在模 \(p^{13}\) 均全零，负控的原 Jacobian 秩和增广秩为 \(27,28\)。

| 键 | \(V\) | 模 \(p^{14}\) 非零末位 |
|---|---|---|
| 8 | `(2177381,774991,249309,37013,12318)` | \((14,2),(15,7)\) |
| 8 | `(285538745,100915383,32704072,5087751,1408416)` | 无 |
| 9 | `(26251344,9315841,2787082,473457,51786)` | \((14,2),(15,10)\) |
| 9 | `(941463587,334144994,100594143,17023155,1931279)` | 无 |

### 内联复验

`PUB` 指向 [#1021 发布目录](https://github.com/Samsen879/a303656/tree/refs/pull/1021/head/analysis/evidence/r12/fixed-j9-k96-p14-low-cache)，`STACK` 指向冻结 `evidence/771` 栈。分别执行 `python -B k989_low14.py "$PUB" "$STACK" 8` 和末参数为 `9` 的命令。

```python
# k989_low14.py
import sys
from hashlib import sha256
from pathlib import Path

P, S = map(Path, sys.argv[1:3])
i = int(sys.argv[3])
assert i in (8, 9)
for path, h in {
    P/"k96_low14.py": "bd7237fcdb594fab05de5bdccda58d7b8b1fc11137410cb8a7dcb536a9403464",
    P/"k92_14.py": "4d0b34592eeea25d51acd8d6551216696975e44ef4368af1b2965ee18bdba789",
    P/"read2829.py": "ba2405059d1a869adbf78a7d830a66d52da686fa7cea3d0d3755bb65aaf195a1",
    P/"read15.py": "cf0cf3808a5a28b730760b4abc0167e277b624729bd2d69019c682ec0b1b9168",
    S/"thirteenth.py": "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916",
    S/"fourteenth.py": "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697",
}.items():
    assert sha256(path.read_bytes()).hexdigest() == h, path

base = ((259,153,24,4,9),(0,0,4),(7,21,0,0,4),
        (7,7,0,0,0,0),(6,3,0,0),(3,10,0,0,0,0,0))
if i == 8:
    anc = ((514,283,49,9,9),(10,0,8),(109,80,10,0,8),
           (7,0,0,0,0,0),(4,8,0,0),(6,8,0,0,0,0,0))
    addr = "(idx,1)+(0,)*8"
    live, dead, piv, scale = 5,6,1,9
    L, H, A = (0,1,2,8,9),(3,3,6,9),(4,1,0,1)
    W = {1:6,262144:2,16777216:10}
    old = "af59119fc881777a1dacf1e6b7b6eb087e1d6125b04594e037858422070ffc1b"
    total = "a3b8a42a0d0ae2a5923b193465a2c25ec982759c518db57d316bee91f3a223d4"
    nodes = "90ba35ddb9528bbbc9230ebee72859eb1e16520700a3f800744acc32c9f4c876"
else:
    anc = ((361,205,34,6,9),(4,0,10),(50,60,4,0,10),
           (4,9,0,0,0,0),(2,9,0,0),(10,3,0,0,0,0,0))
    addr = "(idx,0,(10+5*idx)%p)+(0,)*7"
    live, dead, piv, scale = 0,10,0,5
    L, H, A = (1,5,6,9,4),(1,5,2,1),(9,8,9,1)
    W = {4096:2,262144:1,16777216:6}
    old = "3c3de15bafaffeb5e6e7f4e24e1b44c8060defdaf6570ac5939f96e28affd3d2"
    total = "f2c3834172613f31f09f162a1bb98c5d80b049cb6cfb07e35eb0fd74b4e56f22"
    nodes = "1bf63b8616ac0ee14e987cb54df1d201bf72760a0ea2a86df7ee0af19eb761b7"

src = (P/"k96_low14.py").read_text()
def change(a,b):
    global src
    assert a in src, a
    src = src.replace(a,b)

for a,b in zip(base,anc):
    change(str(a).replace(" ",""), str(b).replace(" ",""))
for a,b in [
    ("if idx==1 else", f"if idx=={live} else"),
    ("assert i==6", f"assert i=={i}"),
    ("a2336aa7594c870d57fef09b75e8396cee0ef8a8c487669ff8ea64086c8d74bf",old),
    ("411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b",total),
    ("b58c93f9f6c704126850ae18b114111db5700df611b7ba31a1367071bac5edb7",nodes),
]:
    change(a,b)

law = r'''
LABELS=[]
def source_gate(G,q,s,m):
    packed=lambda e:sum(k<<(6*j) for j,k in enumerate(e))
    R=[{packed(e):c[j] for e,c in G.items() if c[j]} for j in range(6)]
    assert not any(R[2:])
    tailblocks.append((s,q,m))
    if s!=LIVE:
        assert m==14 and R[1]=={0:DEAD*(s-LIVE)**2%p}
        assert max(map(sum,G))==1
        return 0,(0,)*m
    assert m==15 and max(map(sum,G))==2 and not any(q[3:])
    v=lambda k:1<<(6*k)
    u0,u1,u2=q[:3]
    h=sum(x*y for x,y in zip(HFIT,(1,u0,u1,u2)))%p
    z={0:h,**{v(j):l for j,l in enumerate(L) if l}}
    assert R[1]=={k:BETA2*c%p for k,c in mul(z,z,p).items() if c%p}
    assert L[PIV]==1 and len(L)==5
    x0={0:-h%p,**{v(j):-l%p for j,l in enumerate(L) if j!=PIV and l}}
    T=tuple(x0 if j==PIV else {v(j):1} for j in range(m))
    f={k:c%p for k,c in substitute((R[0],),T)[0].items() if c%p}
    assert all(k==0 or k in [v(j) for j in range(m)] for k in f)
    a=f.get(v(5),0)
    assert a==sum(x*y for x,y in zip(AFIT,(1,u0,u1,u2)))%p
    pair=(a,(u0+2*u1+9*u2)%p)
    assert pair not in pairs
    pairs.add(pair)
    LABELS.append((q[:3],a))
    t=[0]*m
    t[PIV]=-h%p
    if a:
        t[5]=-f.get(0,0)*pow(a,-1,p)%p
    else:
        assert not f
        T=tuple({**x0,v(PIV):1} if j==PIV else {v(j):1} for j in range(m))
        W={k-v(PIV):c%p for k,c in substitute((R[0],),T)[0].items()
           if c%p and (k>>(6*PIV))&63==1}
        assert {k:c for k,c in W.items() if k}==WL
        singular.append(q)
    return p**(13 if a else 14),tuple(t)

'''
change("tailblocks=[]", f'''
LIVE,DEAD,PIV,BETA2={live,dead,piv,scale!r}
L,HFIT,AFIT={L,H,A!r}
WL={W!r}
singular=[]
rep("q0==(idx,(1+4*idx)%p)+(0,)*8","q0=={addr}")
rep("idx==6 and not raw6","idx=={live} and not raw6")
rep("if idx==6:","if idx=={live}:")
rep("len(raw6)==1","len(raw6)==2")
start=src.index("def source_gate(")
stop=src.index("def inspect13(",start)
src=src[:start]+{law!r}+src[stop:]
tailblocks=[]
''')
sys.argv = [str(P/"k96_low14.py"),str(P/"k92_14.py"),
            str(P/"read2829.py"),str(P/"read15.py"),str(S)]
e = {}
exec(compile(src,"<K9(8/9) low-cache>","exec"),e)
p = 11
labels = e["LABELS"]
assert len(e["singular"])==len(set(e["singular"]))==11
rays = [(1,j,k) for j in range(p) for k in range(p)]
rays += [(0,1,k) for k in range(p)] + [(0,0,1)]
def image(d):
    return len({(a,sum(x*y for x,y in zip(q,d))%p) for q,a in labels})
good = {d for d in rays if image(d)==121}
slope, intercept, miss = (4,1,0) if i==8 else (7,6,8)
expected = {(0,1,slope)}
expected |= {(1,v,(intercept+slope*v)%p) for v in range(p) if v!=miss}
assert good==expected
print("TRANSPORT",i,len(labels),len(good),image((1,6,3)),image((1,2,9)))
```

两键均输出 `PAIRED 121`、`TAIL-ZERO 5324` 和 `TOTAL14` 根数 `864040333574268170839705887938941208893311`。末行分别为 `TRANSPORT 8 121 11 121 121` 和 `TRANSPORT 9 121 11 66 121`。

全十一键的逐键第十四层回执散列如下。前九键沿用既有完整回执，本轮新增第 8、9 键。按 `(i,231*11**38,回执散列)` 的紧凑 JSON 数组加换行聚合，SHA256 为 `9dab47528f5a2420547b2021e7d4ace3dbd3c005e249738cf67e163b332f8a3d`。

```text
 0  178b3d988e00ddd9907a34583c480c74cfda7d0d74154951ee9a00ba139a4b2f
 1  0ab8601c7102eeca1ebe60b355e3e662f3934e3d1fde40e8d8986bc4c79595a2
 2  70fea54e44506fe59539c918f35ed76e316d29af3075bea39f9e5b3f391d26d9
 3  e5679ce2ae2d3ea8f160e050a5d951c0481a6f829232afc4885ceade8d612576
 4  49263556c5975eee21757790cd6bdb7fe063640101f6648a00df3bed51e93d11
 5  9ed87a88bcb5a1a6e472a962a13247262bf78d035f9248db1614567c6f6740a4
 6  411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b
 7  074caa548b30bbc3dc69bd8935c4e9e5fc2770aceae0d8ed9c9950f401dd0931
 8  a3b8a42a0d0ae2a5923b193465a2c25ec982759c518db57d316bee91f3a223d4
 9  f2c3834172613f31f09f162a1bb98c5d80b049cb6cfb07e35eb0fd74b4e56f22
10  0b8f6c6e7b212df66fc2d0cdbb438f50e3129ed4e0f07daaa2fa09fb12b94dab
```

发布端独立重放了两键的完整低缓存证书，并对回执里的六个原始控件另用有理数卷积复核。可运行 `python3 -I -S -B raw_k989_p14.py k98_low14.out`，对 `k99_low14.out` 重复，然后运行 `python3 -I -S -B k9_join.py` 检查十一键聚合。前九键为已经独立复验的固定来源，不计入 K5。
