固定 **index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)** 的 \(K_5(0)\) 已完成整个 \(11^{14}\) 层。最后两个四次门各贡献 \(11^{36}\) 个原坐标根，与此前 209 张图合并得
\[
\boxed{N_{14}(K_5(0))=31\cdot11^{36}
=958293096518990851705873941043511054191.}
\]
211 张图的完整祖系、末地址和旧系数散列与 [#972 的第十三层非空集](https://github.com/Samsen879/a303656/pull/972) 完全对齐。其余 1,010 张候选图在第十三层为空。

### 两个四次门共用的压维

两个父图以 `(40,0,6,0,0,0,0) → (8,0^8)` 和 `(20,0,2,0,0,0,0) → (2,0^8)` 收尾。各有 1,331 个旧八维块，旧签名均为 \((0,1,0,12,4,1331)\)。旧门的次数是四。固定实际块地址、加入四个方向、做非单位主元修正后，**每个末位块**的五行门逐系数化为
\[
\bigl(b(q)+\ell_q(t),\ c(q),\ 0,\ 0,\ 0\bigr),
\qquad t\in\mathbb F_{11}^{12}.
\]
所有 2,662 块上，\(\ell_q\) 的最后四个系数都是 \((9,9,7,5)\)。因此 \(c(q)\ne0\) 整块否决，\(c(q)=0\) 时可唯一解掉 \(t_{11}\)，留下 \(11^{11}\) 个约化根。通用有限域解法与该单主元解法给出相同的逐块散列及计数。

每个父图中，\(c(q)\) 的每个域值都出现 121 次。两次非单位主元修正各固定一位，四个剩余高位方向经补偿后保持最终投影，故约化根的原坐标权重仍为 \(11^{23}\)。每图恰有 \(121\cdot11^{11}\cdot11^{23}=11^{36}\) 个原坐标根。

按冻结遍历顺序每 121 块作一个检查点。40 图的 11 段各有 11 个通过块。20 图的通过块数依次是
```text
22 11 0 22 0 0 0 22 22 22 0
```
两图总数相同，分段计数有实质差异。单独重跑 20 图第 2 段（从零编号）得到 121 块全灭，块包 SHA256 为 `187207cb8bb1b5ea5d3d48e074780446d44e5bb228aaa027531312682437db3d`，与全图回执一致。

### 原 33 行正反控

\(V\) 是传给冻结 `raw((1,47,9,0),V,14)` 的未约化整数。四点的原 33 行模 \(11^{13}\) 全零。我用有理数卷积和 \(C\) 递推独立复算了原式。表中行号从零开始。

| 父图 | \(V\) | 模 \(11^{14}\) 非零末位 | 原 Jacobian 秩／增广秩 |
|---|---|---|---|
| 40 | `(17798534380,367858223,68899129,13588313,96607)` | \((14,4),(15,6),(28,8)\) | 27／28 |
| 40 | `(12094743287,324874953,60847844,12001409,7171598)` | 无 | 27／27 |
| 20 | `(16065997706,108875708,20388029,4021481,24249)` | \((14,5),(15,10),(28,3)\) | 27／28 |
| 20 | `(10224949306,184102288,34471714,6808573,1814323)` | 无 | 27／27 |

### 内联增量与检查点

依赖此前的 `k50_batch.py`、[#979 冻结脚本](https://github.com/Samsen879/a303656/blob/refs/pull/979/head/analysis/native-k50-p14-rank-one-ancestor/k50_p14_ancestor.py) 和同一 `evidence/771` 栈。执行：

```bash
python -B k50_quartic.py k50_batch.py "$ANCESTOR" "$STACK" 20
python -B k50_quartic.py k50_batch.py "$ANCESTOR" "$STACK" 40
# 可单独重放编号 0 到 10 的任一段
python -B k50_quartic.py k50_batch.py "$ANCESTOR" "$STACK" 20 2
```

```python
# k50_quartic.py
from pathlib import Path
import sys

prior, ancestor, stack = sys.argv[1:4]
which = int(sys.argv[4])
bank = int(sys.argv[5]) if len(sys.argv)>5 else -1
assert which in (20,40) and -1<=bank<11
key = (20,0,2,0,0,0,0) if which==20 else (40,0,6,0,0,0,0)
q0 = ((2 if which==20 else 8),)+(0,)*8
old_hash = {
    20:"cfabb629808706e853869e07ed237be0fa24110efc5874fd7c8457a12c6f638c",
    40:"982d7b69acd9d4587113fda1045b6bcd28080fa6e96d7791beb8f7a6004df62f",
}[which]

prior_src=Path(prior).read_text()
prefix=prior_src.index("\nspan(\"    ('nodes((1,)+(2,)*5,12)\"")
sys.argv=[prior,ancestor,stack]
e={}
exec(compile(prior_src[:prefix],prior,"exec"),e)
s=e["s"]
reader=e.get("reader",e.get("cut_code"))

def patch(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)

def span(a,b,new):
    global s
    i=s.index(a)
    j=s.index(b,i)
    s=s[:i]+new+s[j:]

needle="(296,162,28,5,5))"
assert needle in reader
reader=reader.replace(needle,"(296,162,28,5,5),(41,32,3,0,5))")
mask=e["mask"].replace(
    "    if len(parts)!=11:return",
    "    if len(parts)!=1331 or any(len(K)!=8 for _,K,*_ in parts):return\n"
    "    if anc[-1]!=Q_KEY:return")
mask=mask.replace("    assert n==p**10",
    "    assert n==p**11 and signature==(0,1,0,12,4,1331)\n"
    "    assert q0==Q0 and h==OLD_HASH")
span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
patch("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n","")
patch("def inspect13(",reader+"def inspect13(")
span("    if anc[-1]!=", "    assert all(sum(",mask)

gate=r'''        assert m==12
        z=(0,)*m
        assert all(sum(e)<=1 and not any(c[2:]) and (e==z or c[1]==0)
                   for e,c in G.items())
        c0,c1,*_=val(G,z,5)
        L=tuple(G.get(r.unit(m,j),(0,)*5)[0] for j in range(m))
        tab.append((q,c1,L[-4:]))
        assert L[-4:]==(9,9,7,5)
        n=p**11 if c1==0 else 0
        t0=r.shift(z,[r.unit(m,11)],(-c0*pow(5,-1,p)%p,)) if n else z
'''
span("        def g(e,j):","        for positive in",gate)
patch("    for q,K,T in slices(tail+dirs[0],parts,d,4):",
      "    for ix,(q,K,T) in enumerate(slices(tail+dirs[0],parts,d,4)):\n"
      "        if BANK>=0 and ix//121 != BANK:continue")
patch("        for positive in (False,True):",
      "        for positive in (False,True):\n            t=t0")
receipt=r'''
    assert len(bundle)==(1331 if BANK<0 else 121)
    assert len({q for q,_,_ in bundle})==len(bundle)
    hist=Counter(c for _,c,_ in tab)
    header=(anc,q0,h,signature)
    if BANK<0:
        assert hist=={j:121 for j in range(p)}
        for j in range(11):
            b=bundle[121*j:121*(j+1)]
            print("BANK",j,sum(t[-1] for t in b),r.digest(b),flush=True)
    else:
        print("BANKDATA",repr((BANK,header,bundle,sorted(hist.items()))),flush=True)
    row=(*header,tuple(sorted(Counter(b[-1] for b in bundle).items())),
         sum(t[-1] for t in bundle),r.digest(sorted(bundle)))
    led14.append(row)
    if BANK<0:print("C14",row,flush=True)
'''
span("    row=(q0,h","\nsys.argv=",receipt)
s=s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
env={"Q_KEY":key,"Q0":q0,"OLD_HASH":old_hash,"BANK":bank}
sys.argv=[ancestor,stack]
exec(compile(s,"<K5(0) quartic>","exec"),env)
r,hi,lo=env["r"],env["led14"],env["led13"]
assert len(hi)==len(lo)==1
if bank<0:
    assert hi[0][-2]==11**13
print("QUARTIC",which,bank,hi[0][-2]*11**23,r.digest(hi),r.digest(lo))
```

### 全键账本合并

下脚本读取 #979、m9、m8 和两个四次门输出。四次门可以用完整 `C14` 输出，也可以用各自齐全的 11 条 `BANKDATA` 恢复。最终校验同时固定 211 个旧非空图地址及新计数。

```python
# join50.py
from ast import literal_eval
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import sys

def digest(x):
    return sha256((json.dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()

a979=((143,84,13,2,5),(0,0),(70,44,7,0,0),
      (36,4,0,0,0,0),(9,0,0,0),(38,0,7,0,0,0,0))
rows,banks=[],defaultdict(dict)
for path in sys.argv[1:]:
    for line in Path(path).read_text().splitlines():
        if line.startswith("C14 "):
            row=literal_eval(line[4:].split(" Counter(",1)[0])
            rows.append((a979,*row) if len(row)==6 else row)
        if line.startswith("BANKDATA "):
            j,h,b,c=literal_eval(line[9:])
            assert j not in banks[h] and len(b)==121
            banks[h][j]=(b,c)

for h,pieces in banks.items():
    assert set(pieces)==set(range(11))
    b,hist=[],Counter()
    for j in range(11):
        blocks,counts=pieces[j]
        b.extend(blocks)
        hist.update(dict(counts))
    assert len({q for q,_,_ in b})==len(b)==1331
    assert hist=={j:121 for j in range(11)}
    bins=tuple(sorted(Counter(t[-1] for t in b).items()))
    rows.append((*h,bins,sum(t[-1] for t in b),digest(sorted(b))))

assert len(rows)==len({(a,q) for a,q,*_ in rows})==211
assert Counter(r[3][-1] for r in rows)=={11:33,121:176,1331:2}
assert all(r[3][:3]==(0,1,0) and sum(n for _,n in r[4])==r[3][-1]
           for r in rows)
assert digest(sorted((a,q,h) for a,q,h,*_ in rows))==(
    "311ce20585802246662d972585b44b7341093fc3ce03a867909dbf7e83d5a315")
N=sum(r[-2] for r in rows)*11**23
H=digest(sorted(rows))
assert N==31*11**36
assert H=="2f2ed557c37256ac15cfa0fb7ecbd8ff63bbcf778c47b0fdd8698b36192ff74a"
print("K50",len(rows),N,H)
```

\(K_5(8)\) 的近期补验范围是四行读器，#928／#934／#951／#937 的既有结论照旧。本轮完成的是 \(K_5(0)\) 的有限模账本。

发布端分别重放两个独立全图，合并 211 个固定图的散列与上式一致。另在含 #1021 读器的目录运行 `python3 -I -S -B /path/to/raw_k50_quartic.py /path/to/evidence/771`，用有理数卷积从原 33 行独立查四点及秩。
