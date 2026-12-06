\(K_5(1)=(1,6,9,10,5)\) 的 **211 张非空图已全部数到 \(11^{14}\)**。在固定 index 14、\(j=9\)、twist \(=1\)、\(x_0=1\) 下，
\[
\boxed{N_{14}(K_5(1))=31\cdot11^{36}
=958293096518990851705873941043511054191.}
\]
用真实中心 \(X=(551,292,53,10,5)\) 独立复跑了 [#972 的第十三层覆盖](https://github.com/Samsen879/a303656/pull/972)。1,221 张候选图中有 211 张非空。六批新账本逐键对齐了这 211 张图的完整祖系、末地址和旧系数散列。

### 可迁移的判据

| 旧图类型 | 图数 | 修正后可用的压维 | 每图原坐标根数 |
|---|---:|---|---:|
| m8，均衡 | 165 | 常数门留下 11 块，逐块用 Hessian 核 | \(11^{35}\) |
| m8，例外 | 11 | 常数门在 121 块全零，逐块用 Hessian 核 | \(11^{36}\) |
| m9 | 33 | 每图 11 块，先解仿射门，再用 Hessian 核 | \(11^{35}\) |
| 四次旧门 | 2 | 末位只余常数门和仿射方程，各留下 121 块 | \(11^{36}\) |

具体判据是先用系数矩阵解仿射行。若还剩一个二次式 \(g\)，就在仿射行线性部分与 \(g\) 的 Hessian 的共同核中找方向 \(v\)，要求 \(g\) 的线性部分在 \(v\) 上非零。沿每条 \(v\) 方向直线恰可解掉一位。上述全部相容块用这个判据或一个仿射主元即完成计数。

新例外祖系的完整地址为
```text
((551,292,53,10,5),(0,0),(77,42,7,0,0),
 (61,8,0,0,0,0),(8,0,0,0),(15,0,0,7,0,0,0))
```
其常数门在 \(11\cdot121\) 个块全零。末向量同为 `(15,0,0,7,0,0,0)`、第三地址以 91 开头的祖系属于均衡类。可移用的是**逐块常数和核方向判据**；识别例外时需要完整祖系。

四行 Schur 读器在新中心恢复了高位六行包，126 个节点逐个核对旧精度。两次非单位主元修正各确定一位，四个补偿后的高位方向保持最终投影，故每个约化根仍有 \(11^{23}\) 的原坐标权重。每个通过块有 \(11^{11}\) 个约化根。

### 原 33 行对照

下面是例外祖系同一旧块 `(54,9,9,0,0,0,0,0,0,0,0)` 的两个点。\(V\) 是给 `raw((1,47,9,0),V,14)` 的未约化整数。另用有理数卷积和 \(C\) 递推核对了全部 33 行。两点在模 \(11^{13}\) 均全零，行号从零开始。

| \(V\) | 模 \(11^{14}\) 非零末位 | 原 Jacobian 秩／增广秩 |
|---|---|---|
| `(8044709146,160217294,29884633,5877904,12072)` | \((14,8),(15,9)\) | 27／28 |
| `(40952805271676,9875676102,1841790905,362426184,714840)` | 无 | 27／27 |

### 内联复验

使用已交付的 `k50_batch.py`、[#979 冻结祖先脚本](https://github.com/Samsen879/a303656/blob/refs/pull/979/head/analysis/native-k50-p14-rank-one-ancestor/k50_p14_ancestor.py) 和同一 `evidence/771` 栈。运行 `python -B k51.py k50_batch.py "$ANCESTOR" "$STACK" 0`，末参数取 `0` 到 `5` 可独立分批重放，省略则跑全键。每批输出一个压缩的完整逐图账本。#979 的源 SHA 由前驱启动器验证。

```python
# k51.py
from pathlib import Path
import base64, json, sys, zlib

prior, ancestor, stack = sys.argv[1:4]
g = int(sys.argv[4]) if len(sys.argv)>4 else -1
assert -1<=g<6
src = Path(prior).read_text()
end = src.index("\nspan(\"    ('nodes((1,)+(2,)*5,12)\"")
sys.argv = [prior,ancestor,stack]
old = {}
exec(compile(src[:end],prior,"exec"),old)
s = old["s"]
reader = old.get("reader",old.get("cut_code"))

def patch(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)

def span(a,b,new):
    global s
    i=s.index(a)
    j=s.index(b,i)
    s=s[:i]+new+s[j:]

a=reader.index("    centers=")
try:
    b=reader.index("\n    d=p**3",a)
except ValueError:
    b=reader.index("\n    dot=lambda",a)
reader=reader[:a]+"""    assert X==(551,292,53,10,5)
    x,pi,fc,rs,ts,Ai,rows=schur(a,X,raw,F)"""+reader[b:]
reader=reader.replace(
    "997a5841c1a9f1c3395cdff0208bb5bf83685da8822351afa4b2bdde2715b1a5",
    "88412b15ec84c54fba1af2cd5cb30bbfd5743be353d748fd62a553f60a2f3f28")

mask=r'''    if len(parts)==121:
        group=anc[-1][0]%4
    elif len(parts)==11:
        group=4
    elif len(parts)==1331:
        group=5
    else:
        raise AssertionError((anc,q0,len(parts)))
    if GROUP>=0 and group!=GROUP:return
    assert anc[0]==(551,292,53,10,5)
    ev=cache14(a,X,sys._getframe(1).f_locals['Q'],raw,F)
    assert (B.rank,D.rank,H.rank,len(H.right))==(0,1,0,4)
    assert len(D.pivots)==1
    h=r.digest(tuple(sorted(P.items())))
    signature=(B.rank,D.rank,H.rank,d,max(map(sum,P)),len(parts))
    n=sum(p**len(N) for _,N,*_ in parts)
    assert n==p**(11 if group==5 else 10)
    led13.append((anc,q0,h,signature,n,p**23))
'''
patch("v1==(143,84,13,2,5)","v1==(551,292,53,10,5)")
span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
patch("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n","")
patch("def inspect13(",reader+"def inspect13(")
span("    if anc[-1]!=", "    assert all(sum(",mask)

gate=r'''        assert m==(13 if group==4 else 12)
        z=(0,)*m
        deg=tuple(max((sum(e) for e,c in G.items() if c[j]),default=-1)
                  for j in range(5))
        f=val(G,z,5)
        J=r.jacobian(G,z,5)
        I=[j for j,k in enumerate(deg) if k<=1]
        N=[j for j,k in enumerate(deg) if k>1]
        A=r.Frame([J[j] for j in I],m)
        x=A.solve(tuple(-f[j]%p for j in I))
        n,t0,kind=0,z,"constant"
        if x is not None and not N:
            t0,n,kind=x,p**(m-A.rank),"affine"
        elif x is not None:
            assert len(N)==1 and deg[N[0]]==2
            i=N[0]
            quad={e:(c[i],) for e,c in G.items() if sum(e)==2 and c[i]}
            Hess=[r.jacobian(quad,r.unit(m,j),1)[0] for j in range(m)]
            B0=r.Frame([J[j] for j in I]+Hess,m)
            w=next(w for w in B0.right if r.dot(J[i],w)%p)
            k=-val(G,x,5)[i]*pow(r.dot(J[i],w)%p,-1,p)%p
            t0,n,kind=r.add(x,w,k),p**(m-A.rank-1),"radical"
        else:
            assert any(deg[j]==0 and f[j] for j in I)
        assert not n or not any(val(G,t0,5))
        tab.append((kind,deg,f[1] if deg[1]<=0 else None,n))
'''
span("        def g(e,j):","        for positive in",gate)
patch("        for positive in (False,True):",
      "        for positive in (False,True):\n            t=t0")
receipt=r'''
    exceptional=(anc[2][0],anc[-1])==(77,(15,0,0,7,0,0,0))
    if group<4:
        target={("radical",(2,-1,-1,-1,-1),0,p**11):121 if exceptional else 11}
        if not exceptional:
            target.update({("constant",(2,0,-1,-1,-1),j,0):11 for j in range(1,p)})
    elif group==4:
        target={("radical",(2,1,-1,-1,-1),None,p**11):11}
    else:
        target={("affine",(1,-1,-1,-1,-1),0,p**11):121}
        target.update({("constant",(1,0,-1,-1,-1),j,0):121 for j in range(1,p)})
    assert Counter(tab)==target,(anc,q0)
    row=(anc,q0,h,signature,tuple(sorted(Counter(t[-1] for t in bundle).items())),
         sum(t[-1] for t in bundle),r.digest(sorted(bundle)))
    led14.append(row)
'''
span("    row=(q0,h","\nsys.argv=",receipt)
s=s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
env={"GROUP":g}
sys.argv=[ancestor,stack]
exec(compile(s,"<K5(1)>","exec"),env)
r,hi,lo=env["r"],env["led14"],env["led13"]
assert len(hi)==len({(a,q) for a,q,*_ in hi})==len(lo)
assert len(hi)==(211 if g<0 else (44,22,55,55,33,2)[g])
N=sum(t[-2] for t in hi)*11**23
assert N==(31 if g<0 else (4,2,5,15,3,2)[g])*11**36
print("K51",g,len(hi),N,r.digest(sorted(hi)),
      r.digest(sorted(t[:3] for t in hi)))
data=json.dumps(sorted(hi),separators=(',',':')).encode()
print("LEDGER64",base64.b64encode(zlib.compress(data)).decode())
```

用六份日志运行下面的合并检查。两个 SHA 分别锁定从 #972 重跑取得的旧地址集合，以及本轮完整的第十四层账本。

```python
# join51.py
import base64, hashlib, json, sys, zlib
from pathlib import Path

def digest(x):
    return hashlib.sha256(
        (json.dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()

rows=[]
for name in sys.argv[1:]:
    [payload]=[l[9:] for l in Path(name).read_text().splitlines()
               if l.startswith("LEDGER64 ")]
    rows.extend(json.loads(zlib.decompress(base64.b64decode(payload))))
rows.sort()
assert len(rows)==len({digest(row[:2]) for row in rows})==211
assert digest([row[:3] for row in rows])==(
    "7e02e2fa4cebfed496ee41f6a351ac3e957cc10097a17c506c6d29f400859bd3")
assert digest(rows)==(
    "5acde32afc4a4951187c82c4b71994a508e7b6a687b86b1817a0a31988315855")
N=sum(row[-2] for row in rows)*11**23
assert N==31*11**36
print("K51",len(rows),N,digest(rows))
```

本轮范围是 \(K_5(1)\) 的完整有限模 \(11^{14}\) 账本。例外的识别规则仍需逐祖系验证。

发布端另完整重跑 211 图并聚合 `k51_full.out`，在 #1021 固定读器目录用 `python3 -I -S -B /path/to/raw_k51.py /path/to/evidence/771` 复验例外祖系两个原点的有理数卷积和秩。
