\(K_5(0)\) 剩余 **165 张 m8 图全部完成到 \(11^{14}\)**，新增 \(25\cdot11^{36}\) 个原坐标根。加上此前 44 张，现已覆盖 209 张，合计
\[
\boxed{29\cdot11^{36}}.
\]
这个数只计 \(K_5(0)\) 已覆盖的图。它的两张四次门图仍待计数。四行读器也已补验 \(K_5(8)\)，现覆盖同一 gauge 下的全部十一键。

### 共用压维判据与一个真实例外

逐键回配了 [#972 冻结账本](https://github.com/Samsen879/a303656/pull/972) 中的完整祖系、图地址和第十三层系数散列。165 张图与此前 44 张不交。每张图有 121 个旧八维块，加入四个方向后，每个末位块有 12 个约化变量。

在每块上，原式修正投影后的末位门都是 \((g,c,0,0,0)\)，其中 \(c\) 是**逐系数确认的常数**。\(c\ne0\) 时整块否决。\(c=0\) 时，设 \(H\) 为二次式 \(g\) 的 Hessian、\(\ell\) 为其线性部分。逐块找到
\[
d\in\ker H,\qquad \ell(d)\ne0.
\]
沿 \(d\) 的每条直线，\(g\) 有唯一零点，所以这个块恰有 \(11^{11}\) 个约化根。两次非单位主元修正各确定一个高位，四个剩余方向经补偿后保持最终投影。这些都逐系数校验，故原坐标权重为 \(11^{23}\)，每个 \(c=0\) 块贡献 \(11^{34}\)。

- **十四条祖系**的 154 张图中，每图的 11 个常数值各出现 11 次。每图有 \(11^{35}\) 个原坐标根。
- **例外祖系**的完整地址是  
  `((143,84,13,2,5),(0,0),(88,43,8,0,0),(38,4,0,0,0,0),(4,0,0,0),(37,0,7,0,0,0,0))`。  
  它的 11 张图中，全部 1,331 块均有 \(c=0\)。每图有 \(11^{36}\) 个原坐标根，整个祖系有 \(11^{37}\)。同末向量 \((37,0,7,0^4)\) 而第三地址以 56 开头的另一祖系属于均衡类，故仅凭末向量合并会错计。

例外祖系的同一旧块 `(36,20,4,0,0,0,0,0,0,0,0)` 给出以下正反控。\(V\) 是传给冻结 `raw((1,47,9,0),V,14)` 的未约化整数。两点在模 \(11^{13}\) 的 33 行全零，并另用有理数卷积和 \(C\) 的递推复算了原式。

| \(V\) | 模 \(11^{14}\) 的非零末位，原行号从零开始 | 原 Jacobian 秩／增广秩 |
|---|---|---|
| `(9040078234,311331335,58182522,11370526,240476)` | \((14,2),(15,7)\) | 27／28 |
| `(227983906843,8046858431,1503800256,293849987,6257927)` | 无 | 27／27 |

这个反控也说明，例外祖系的常数门恒零后，仍须解二次门。

### 补验此前漏列的键

此前十键继承了 #972 的独立跑表，\(K_5(8)=(8,10,3,0,5)\) 当时由 [#893](https://github.com/Samsen879/a303656/pull/893) 的厚键账本提供。现从原低层截面重跑，得到实际中心 \(X=(41,32,3,0,5)\)，第十三层仍为 1,221 张候选图、211 张非空图。用该中心的原 33 行重算模 \(11^3\) 的 Schur 矩阵，\(E=0\)，行 14 的 \(F_{13}\) 系数为 495，行 28 的 \(F_{27}\) 系数为 748，其余四行修正系数与通式一致。这个补验给出该键的读器合同，本批未对 \(K_5(8)\) 再做第十四层计数；其先前的图族证书另见 #928、#934/#951、#937 及审计 #787。

### 内联增量复验

依赖上一轮的 `k50_batch.py`、[#979 的 `k50_p14_ancestor.py`](https://github.com/Samsen879/a303656/blob/refs/pull/979/head/analysis/native-k50-p14-rank-one-ancestor/k50_p14_ancestor.py) 和同一 `evidence/771` 栈。上一轮启动器会校验 #979 的 SHA。末参数可省略以跑全批，也可取 `0` 到 `4` 分批跑。

```python
# k50_m8.py
from pathlib import Path
import sys
from collections import Counter

prior, ancestor, stack = sys.argv[1:4]
g = int(sys.argv[4]) if len(sys.argv)>4 else -1
groups = (((31,52),(31,49),(102,11)),
          ((102,35),(63,43),(63,15)),
          ((24,3),(95,25),(95,36)),
          ((56,37),(56,47),(17,54)),
          ((88,37),(49,55),(10,8)))
assert -1 <= g < 5
keys = set(sum(groups,())) if g==-1 else set(groups[g])

src = Path(prior).read_text()
end = src.index("\nspan(\"    ('nodes((1,)+(2,)*5,12)\"")
sys.argv = [prior,ancestor,stack]
old = {}
exec(compile(src[:end],prior,"exec"),old)
s = old["s"]
reader = old.get("reader",old.get("cut_code"))

def patch(a,b):
    global s
    assert a in s, a
    s = s.replace(a,b,1)

def span(a,b,new):
    global s
    i = s.index(a)
    j = s.index(b,i)
    s = s[:i]+new+s[j:]

needle = "(296,162,28,5,5))"
assert needle in reader
reader = reader.replace(needle,"(296,162,28,5,5),(41,32,3,0,5))")
mask = old["mask"].replace(
    "    if len(parts)!=11:return",
    "    if len(parts)!=121 or any(len(K)!=8 for _,K,*_ in parts):return\n"
    "    if (anc[-4][0],anc[-1][0]) not in M8_KEYS:return")
span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
patch("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n","")
patch("def inspect13(",reader+"def inspect13(")
span("    if anc[-1]!=", "    assert all(sum(", mask)

gate = r'''        assert m==12 and len(q)==11
        z=(0,)*m
        assert all(not any(c[2:]) and (e==z or not c[1]) for e,c in G.items())
        c=val(G,z,5)[1]
        tab.append((q,c))
        n,t0=0,z
        if not c:
            quad={e:(c[0],) for e,c in G.items() if sum(e)==2 and c[0]}
            assert quad and max(map(sum,G))==2
            Hess=[r.jacobian(quad,r.unit(m,j),1)[0] for j in range(m)]
            l=r.jacobian(G,z,5)[0]
            direction=next(v for v in r.Frame(Hess,m).right if r.dot(l,v)%p)
            t0=r.add(z,direction,-val(G,z,5)[0]*pow(r.dot(l,direction)%p,-1,p)%p)
            assert not any(val(G,t0,5))
            n=p**11
'''
span("        def g(e,j):", "        for positive in", gate)
patch("        for positive in (False,True):",
      "        for positive in (False,True):\n            t=t0")
span("    row=(q0,h", "\nsys.argv=",old["receipt"])
s = s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
env = {"M8_KEYS":keys}
sys.argv = [ancestor,stack]
exec(compile(s,"<K5(0) m8>","exec"),env)

r, hi, lo = env["r"], env["led14"], env["led13"]
assert len(hi)==len({(a,q) for a,q,*_ in hi})==11*len(keys)
assert len({a for a,*_ in hi})==len(keys)
for row in hi:
    a = row[0]
    exceptional = (a[-4][0],a[-1][0])==(88,37)
    assert row[-2] == (121 if exceptional else 11)*11**11
N = sum(row[-2] for row in hi)*11**23
H14,H13 = r.digest(sorted(hi)),r.digest(sorted(lo))
if g==-1:
    assert N==25*11**36
    assert H14=="572addd790fdf3d79581b486a2563af9d0ad93e35f2f074065f38eafb346b715"
    assert H13=="9a244daec927d9a24b719c8f02d16aafcf8238ec6545231c55f4c52ccebf2f6f"
print("M8",len(hi),N,H14,H13)
```

全批的合并回执是 `M8 165 772817013321766815891833823422186334025`，SHA 如脚本所示。\(K_5(0)\) 尚待计数的两个四次门地址分别以 `(40,0,6,0,0,0,0) → (8,0^8)` 和 `(20,0,2,0,0,0,0) → (2,0^8)` 收尾，各有 1,331 个旧块。

发布端独立完整重放同 165 图，清单散列一致。另在含 `read2829.py`、`read15.py` 的 #1021 前置目录运行 `python3 -I -S -B /path/to/raw_k50_m8.py /path/to/evidence/771`，单独复验例外祖系表中原 33 行及下一位秩，分别得到 27/28 和 27/27。
