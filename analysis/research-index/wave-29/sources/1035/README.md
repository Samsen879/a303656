\(K_9(4)\) 的完整第十四层已复验。在固定 **index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)** 下，键 \(K_9(4)=(4,1,10,10,9)\) 的 11 张第十三层非空图中，只有 \(s=1\) 能提升，且
\[
\boxed{N_{14}(K_9(4))=231\cdot11^{38}}.
\]
126 节点低缓存与原式高精度重算的逐图系数散列和计数一致。三槽标号和两类坐标环正规形都能复用。同一退化块中还找到了两个真实 \(11^{14}\) 父点，其第十五层子点数分别是 \(0\) 和 \(11^5\)。

### 完整覆盖与跨键正规形

[#972 的冻结分类器](https://github.com/Samsen879/a303656/blob/496b2ef5fb8feb2979b846988f9d0d0327e3fef0/analysis/native-j9-p13-complete-key-partition/remaining20.py) 对本键给出 1,221 张候选图、11 张非空图和 \(N_{13}=21p^{36}\)。这里 \(p=11\)。11 张图的未约化公共祖系及其末地址为

```text
((565,309,54,10,9), (1,0,0), (15,6,1,0,0),
 (3,3,0,0,0,0), (4,5,0,0), (10,5,0,0,0,0,0))
(s, (8+6s) mod 11, 0^8), 0 <= s < 11
```

原自由坐标的变化带 \(p^3U\)，单位主元截面按 \(3\to6\to9\to11\) 修正。总次数至少 5 的项含 \(p^{15}\)，所以五变量六行包只需 126 个四阶 Newton 节点。每个节点核对了旧模 \(p^9\) 包，以及行 28、29 的模 \(p^{10}\) 修正读数与更深截面的一致性。在全部 1,331 个互异块上，末位的行 28–31 逐系数为零。省略的五个高位方向经系数校验，约化域点到原坐标的权重仍为 \(p^{25}\)。

原行号从零开始。\(s\ne1\) 时，行 15 末位恒为 \(10(s-1)^2\)，直接否决。\(s=1\) 时，记旧块地址前三槽为 \(u,v,w\)，行 15 为 \(3\ell^2\)，其中
\[
\ell=t_0+4t_1+t_2+5t_3+4t_4+1+6u+3v+2w.
\]
代入 \(\ell=0\) 后，行 14 是仿射式，\(t_5\) 系数为 \(\alpha=10+6u+4v+9w\)。逐块验证 \((\alpha,\beta)\) 恰遍历 \(\mathbb F_{11}^2\)，其中沿用 \(K_9(10)\) 的 \(\beta=u+6v+3w\)。省掉 \(3w\) 后只有 66 个互异配对。

- \(\alpha\ne0\) 的 110 块中，模掉 \(\ell^2\) 后，行 14 关于 \(t_5\) 的系数是单位 \(\alpha+c\ell\)。用该行替换 \(t_5\)，理想化为 \((\ell^2,y)\)，每块有 \(p^{13}\) 个域点。
- \(\alpha=0\) 的 11 块中，行 14 模 \(\ell^2\) 为 \(\ell W\)。逐块核对 \(W\) 的线性部分恒为 \(7t_1+9t_2+4t_3+8t_4\)。用 \(W\) 替换 \(t_1\)，理想化为 \((\ell^2,\ell y)\)，每块有 \(p^{14}\) 个域点。

因此三键 \(K_9(3),K_9(4),K_9(10)\) 共享这两类**末位约化门**的坐标环正规形。本键原坐标总数是 \(p^{25}(110p^{13}+11p^{14})\)。

### 同块第十五层正反控

取 \(s=1,\ (u,v,w)=(4,9,2)\)，此时 \(\alpha=0\)。以下是同一块、同一截面上 \(t_1=0,7\) 的两个点。\(V\) 是传给冻结 `raw((1,47,9,0),V,15)` 的未约化整数。两点均通过全部 33 条原方程到模 \(p^{14}\)。我另用有理数卷积和 \(C\) 递推独立重算了原 33 行与增广秩。

| \((t_0,t_1)\) | \(V\) | 模 \(p^{15}\) 非零末位 | 原 Jacobian 秩／增广秩 | 该模 \(p^{14}\) 点的子点数 |
|---|---|---|---|---:|
| \((10,0)\) | `(284773845,101285746,30873908,4957809,861529)` | \((14,10),(15,2)\) | 27／28 | 0 |
| \((4,7)\) | `(345274087,122998712,37265491,6099565,956030)` | 无 | 27／27 | \(11^5\) |

这是同一退化块内的真实进位分裂。第十四层坐标环正规形本身无法决定第十五层的相容性。

### 内联增量复验

下面直接使用已核对字节的 [#1021 发布目录](https://github.com/Samsen879/a303656/tree/refs/pull/1021/head/analysis/evidence/r12/fixed-j9-k96-p14-low-cache)。将该目录记为 `PUB`，冻结 `evidence/771` 栈记为 `STACK`。运行 `python -B k94_low14.py "$PUB" "$STACK"`。最后一段会单独重构两个第十五层原坐标，并检查全部 33 行。

```python
# k94_low14.py
import sys
from hashlib import sha256
from pathlib import Path

P, S = map(Path, sys.argv[1:])
for path, h in {
    P/"k96_low14.py": "bd7237fcdb594fab05de5bdccda58d7b8b1fc11137410cb8a7dcb536a9403464",
    P/"k92_14.py": "4d0b34592eeea25d51acd8d6551216696975e44ef4368af1b2965ee18bdba789",
    P/"read2829.py": "ba2405059d1a869adbf78a7d830a66d52da686fa7cea3d0d3755bb65aaf195a1",
    P/"read15.py": "cf0cf3808a5a28b730760b4abc0167e277b624729bd2d69019c682ec0b1b9168",
    S/"thirteenth.py": "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916",
    S/"fourteenth.py": "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697",
}.items():
    assert sha256(path.read_bytes()).hexdigest() == h, path

src = (P/"k96_low14.py").read_text()
def change(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)

for old, new in [
    ("(259,153,24,4,9)", "(565,309,54,10,9)"),
    ("(0,0,4)", "(1,0,0)"),
    ("(7,21,0,0,4)", "(15,6,1,0,0)"),
    ("(7,7,0,0,0,0)", "(3,3,0,0,0,0)"),
    ("(6,3,0,0)", "(4,5,0,0)"),
    ("(3,10,0,0,0,0,0)", "(10,5,0,0,0,0,0)"),
    ("(1+4*idx)%p", "(8+6*idx)%p"),
    ("L=(1,7,5,2,2)", "L=(1,4,1,5,4)"),
    ("2*(s-1)**2", "10*(s-1)**2"),
    ("assert i==6", "assert i==4"),
    ("    assert q[2]==0 and not any(q[4:])\n    u,v,w=q[0],q[1],q[3]",
     "    assert not any(q[3:])\n    u,v,w=q[:3]"),
    ("(10+4*u+9*v+6*w)%p", "(10+6*u+4*v+9*w)%p"),
    ("(6+7*u+3*v+5*w)%p", "(1+6*u+3*v+2*w)%p"),
    ("a2336aa7594c870d57fef09b75e8396cee0ef8a8c487669ff8ea64086c8d74bf",
     "da5a68f531e9188c9d228f702ec052e52bc8495c321b9796799b05bf58fffc9a"),
    ("411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b",
     "49263556c5975eee21757790cd6bdb7fe063640101f6648a00df3bed51e93d11"),
    ("b58c93f9f6c704126850ae18b114111db5700df611b7ba31a1367071bac5edb7",
     "b06c0b54b2b3ac467223f8141c9571b264d506622ba51507d3eeace2c7140a6b"),
]:
    change(old, new)

change("tailblocks=[]", r'''
rep("get(1,0)*8%p","get(1,0)*2%p")
rep("R[1]=={a:9*c%p","R[1]=={a:3*c%p")
rep("    b=(u+6*v)%p","    b=(u+6*v+3*w)%p")
rep("idx==6 and not raw6","idx==1 and not raw6")
rep("if idx==6:","if idx==1:")
rep("len(raw6)==1","len(raw6)==2")
rep("    if not a:\n        assert not rr",
    """    if not a:
        assert not rr
        new=({**t0,1:1},)+T[1:]
        W={e-1:c%p for e,c in substitute((R[0],),new)[0].items()
           if c%p and (e&63)==1}
        assert {e:c for e,c in W.items() if e}=={64:7,4096:9,262144:4,16777216:8}
        singular.append(q)""")
singular=[]
tailblocks=[]
''')
sys.argv = [str(P/"k96_low14.py"), str(P/"k92_14.py"),
            str(P/"read2829.py"), str(P/"read15.py"), str(S)]
e = {}
exec(compile(src, "<K9(4) low-cache replay>", "exec"), e)
assert len(e["singular"]) == len(set(e["singular"])) == 11
print("CONORMAL", 11, (7,9,4,8))

raw, F, r = (e["ns"][name] for name in ("raw", "F", "r"))
p = 11
q, m = p**14, p**15
for V, bad, h in (
    ((284773845,101285746,30873908,4957809,861529),
     [(14,10),(15,2)], "54b32b6027b2238214fbfae09de6878b0cff083d63eac53961be6c750db9614c"),
    ((345274087,122998712,37265491,6099565,956030),
     [], "92c0b6ef208acfab7993584151364d7e5dffdaaac2434299a2b2633552b42281"),
):
    _, x = raw((1,47,9,0), V, 15)
    f = F(x, m)
    assert len(f) == 33 and all(z % q == 0 for z in f)
    assert r.digest(x) == h
    assert [(j,z//q) for j,z in enumerate(f) if z] == bad
    cols = [tuple((z-u)%m//q for z,u in
                  zip(F(r.add(x,r.unit(32,j),q),m),f))
            for j in range(32)]
    J = list(zip(*cols))
    R = r.Frame(J,32).rank
    A = r.Frame([row+(z//q,) for row,z in zip(J,f)],33).rank
    assert (R,A) == (27,28 if bad else 27)
    print("PROBE15",h,bad,R,A,0 if bad else p**(32-R))
```

关键回执如下。`LEDGER` 来自另行执行的 `remaining20.py "$STACK" 9 4`。

```text
LEDGER 1221 2f50b08ce299ffd83ab2bfb067a4aa927dc8a6922c78c6adfe5eb79b5b7b0d7f
LOW-NODES 126 b06c0b54b2b3ac467223f8141c9571b264d506622ba51507d3eeace2c7140a6b
TOTAL14 11 864040333574268170839705887938941208893311 49263556c5975eee21757790cd6bdb7fe063640101f6648a00df3bed51e93d11 PAIRED 121
TAIL-ZERO 5324
CONORMAL 11 (7, 9, 4, 8)
```

第十五层只确证表中两个具体父点。\(K_9(4)\) 的全键第十五层、\(K_9(8),K_9(9)\) 的第十四层，以及整数 Gram 存在性仍未判定。

发布端另以独立有理数卷积和模 11 消元复算上述两个原始第十五层点。下载 #1021 的冻结启动器后，在含 `read2829.py` 和 `read15.py` 的目录运行 `python3 -I -S -B /path/to/raw_k94_p15.py /path/to/evidence/771`，得到 `27/28 -> 0` 与 `27/27 -> 161051`。
