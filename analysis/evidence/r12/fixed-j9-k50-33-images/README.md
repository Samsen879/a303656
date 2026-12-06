\(K_5(0)\) 新增 **三个完整祖系、33 张图**的 \(11^{14}\) 计数，总计
\[
\boxed{3\cdot11^{36}}.
\]
与 [#979 已验的 11 张图](https://github.com/Samsen879/a303656/pull/979) 去重后，\(K_5(0)\) 已覆盖 44 张第十三层非空图，其第十四层合计 \(4\cdot11^{36}\)。另有 **167 张非空图**尚未计数。更可移用的结果是，**同一个四行修正规则适用于 #972 的十个 \(K_5\) 键**。

### 四行修正规则

设 \(p=11\)，固定 index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)。令 \(z\) 为单位图截面模 \(p^{11}\) 的整数代表，\(R,T\) 分别表示 27 个主元方程和六个剩余方程，\(P,f\) 表示主元和自由坐标。记
\[
C=J_{TP}J_{RP}^{-1},\qquad E=J_{Tf}-CJ_{Rf}\pmod{p^3}.
\]
若 \(y\) 是同一截面提升到模 \(p^{14}\) 的点，\(y_f-z_f=p^{11}d\)，则
\[
F_T(y)=F_T(z)-CF_R(z)+p^{11}Ed\pmod{p^{14}}.
\]
这是原式一次 Taylor 展开后消去主元改变量的恒等式。二次增量含 \(p^{22}\)。所需 Jacobian 模 \(p^3\) 在每个固定的原坐标类上恒定。

在 [#972 的 \(K_5\) 键](https://github.com/Samsen879/a303656/pull/972) 上逐键重算，均得 \(E=0\)。若键是 \(K_5(i)\)，则 \(CF_R(z)\) 的全部非零行如下，原行号从零开始。

| 输出行 | 从原式读出的修正 |
|---|---|
| 14 | \(242F_{12}+(374-484i)F_{13}\) |
| 15 | \(363F_{13}\) |
| 28 | \(363F_{26}+(506+363i)F_{27}\) |
| 29 | \(847F_{27}\) |
| 30、31 | \(0\) |

六个剩余行读模 \(p^{14}\)。修正源行 12、26 只需模 \(p^{12}\)，行 13、27 只需模 \(p^{13}\)。下面的复验仍调用完整原式评价器。对一个真实 \(p^{14}\) 正控，直接在模 \(p^{11}\) 截面上评价，行 \(14,15,28,29\) 给出末段误差 \(p^{11}(781,484,836,242)\)。这四个值经修正后全零。

### 新批的覆盖与计重

在 \(K_5(0)=(0,7,2,2,5)\) 内，选取 #972 全覆盖中**每张恰有 11 个九维块**的全部非空图。共三条祖系，每条 11 张图，其末祖系向量分别是
\[
(10,4,0^5),\quad(53,0,9,0^4),\quad(24,0,4,0^4).
\]
它们和 #979 的末祖系 \((38,0,7,0^4)\) 不交。低缓存的 126 节点与直接原式高精度版在全部 33 张图上的系数散列、根数相同。

每张图的秩为 \((0,1,0)\)。在两级修正上，逐系数检查同一非单位主元给出单位斜率，并检查其余四个高位方向经补偿后保持最终投影。两位被确定，故每个约化根的原坐标权重为 \(p^{25-2}=p^{23}\)。

最终每块有 13 个约化变量，只剩一个二次式 \(g_0\) 和一个非恒定仿射式 \(g_1\)。全部 363 块都通过了同一个免枚举判据。设 \(H_0\) 是 \(g_0\) 二次部分的 Hessian，\(\ell_0,\ell_1\) 是两个线性部分，则存在
\[
d\in\ker H_0\cap\ker\ell_1,\qquad \ell_0(d)\ne0.
\]
在 \(g_1=0\) 的 12 维仿射空间内，每条 \(d\) 方向的直线恰有一个 \(g_0=0\) 的点。因此每块有 \(p^{11}\) 个约化根，每张图有 \(p^{35}\) 个原坐标根，每条祖系有 \(p^{36}\) 个。

同一实际块的原式对照如下。\(V\) 是传给冻结 `raw((1,47,9,0),V,14)` 的未约化整数。两点的原 33 行在模 \(p^{13}\) 全零，另用有理数卷积和 \(C\) 递推复算了第十四层。

| \(V\) | 模 \(p^{14}\) 的非零末位 | 原 Jacobian 秩／增广秩 |
|---|---|---|
| `(19348945,24341052083,1896600,429673,49)` | \((15,6),(28,6)\) | 27／28 |
| `(1007387150,248590075235,98542930,22477688,49)` | 无 | 27／27 |

### 可执行增量

运行 `python -B k50_batch.py /path/to/k50_p14_ancestor.py /path/to/evidence/771`。祖先脚本取 [#979 冻结版本](https://github.com/Samsen879/a303656/blob/refs/pull/979/head/analysis/native-k50-p14-rank-one-ancestor/k50_p14_ancestor.py)。以下增量保留其原始截面、两次非单位修正和原坐标回建。

```python
# k50_batch.py
from pathlib import Path
from hashlib import sha256
import sys

source, stack = sys.argv[1:]
f = Path(source).read_bytes()
assert sha256(f).hexdigest() == (
    "4c97e34f8507470e51d4851e471d414dd5ed0307e58105ece6cf78b91ae0b606")
s = f.decode()

def span(a,b,new):
    global s
    i = s.index(a)
    j = s.index(b,i)
    s = s[:i]+new+s[j:]

reader = r'''
CACHE={}
def schur(a,X,raw,F):
    env=dict(zip(raw.__code__.co_freevars,
                 (c.cell_contents for c in raw.__closure__)))
    pi,fc,rs,ts=(env[k] for k in ("pi","fc","rs","out"))
    assert len(pi)==len(rs)==27 and ts==(14,15,28,29,30,31)
    _,x=raw(a,X,14)
    d=p**3
    f=F(x,d*d)
    J=list(zip(*(tuple((w-b)%(d*d)//d for w,b in
         zip(F(r.add(x,r.unit(32,j),d),d*d),f)) for j in range(32))))
    A=[[J[j][k] for k in pi]+[int(i==t) for t in range(27)]
       for i,j in enumerate(rs)]
    for j in range(27):
        k=next(k for k in range(j,27) if A[k][j]%p)
        A[j],A[k]=A[k],A[j]
        u=pow(A[j][j],-1,d)
        A[j]=[t*u%d for t in A[j]]
        for i in range(27):
            if i!=j:
                u=A[i][j]
                A[i]=[(t-u*z)%d for t,z in zip(A[i],A[j])]
    Ai=[row[27:] for row in A]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    C=[[dot([J[j][k] for k in pi],col)%d for col in zip(*Ai)] for j in ts]
    E=[[(J[j][k]-dot(c,[J[t][k] for t in rs]))%d for k in fc]
       for j,c in zip(ts,C)]
    assert not any(v for row in E for v in row)
    i=X[0]%p
    rows=({12:242,13:(374-484*i)%d},{13:363},
          {26:363,27:(506+363*i)%d},{27:847},{},{})
    assert tuple({j:v for j,v in zip(rs,row) if v} for row in C)==rows
    return x,pi,fc,rs,ts,Ai,rows

def cache14(a,X,Q,raw,F):
    if CACHE:
        assert CACHE["X"]==X
        return CACHE["ev"]
    centers=((143,84,13,2,5),(551,292,53,10,5),(398,214,38,7,5),
             (245,136,23,4,5),(92,58,8,1,5),(500,266,48,9,5),
             (347,188,33,6,5),(194,110,18,3,5),(449,240,43,8,5),
             (296,162,28,5,5))
    assert X==centers[0]
    data=[schur(a,Y,raw,F) for Y in centers]
    print("SCHUR",len(data),flush=True)
    x,pi,fc,rs,ts,Ai,rows=data[0]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    samples=[]
    def at(v):
        M=p**14
        y=[b%p**3 for b in x]
        for k,u,w in zip(fc,v,X):
            y[k]=(x[k]+p*p*(u-w))%p**11
        for e,b in ((3,6),(6,9),(9,11)):
            f=F(y,p**b)
            rr=[f[j] for j in rs]
            assert not any(u%p**e for u in rr)
            rr=[u//p**e for u in rr]
            for k,row in zip(pi,Ai):
                y[k]+=p**e*(-dot(row,rr)%p**(b-e))
        f=F(y,M)
        assert not any(f[j]%p**11 for j in rs)
        w=tuple((f[j]-sum(k*f[t] for t,k in row.items()))%M
                for j,row in zip(ts,rows))
        assert not any(z%p**4 for z in w)
        out=tuple(z//p**4 for z in w)
        assert tuple(z%p**9 for z in out)==Q(v)
        if v==X or v==r.add(X,(2,0,0,0,0),p):
            assert raw(a,v,14)[0]==w
        samples.append((tuple(v),out))
        return out
    ev=taylor(at,X)
    assert len(samples)==len({v for v,w in samples})==126
    assert r.digest(samples)=="997a5841c1a9f1c3395cdff0208bb5bf83685da8822351afa4b2bdde2715b1a5"
    CACHE.update(X=X,ev=ev)
    print("CACHE14",len(samples),r.digest(samples),flush=True)
    return ev

'''
mask = r'''    if len(parts)!=11:return
    ev=cache14(a,X,sys._getframe(1).f_locals['Q'],raw,F)
    assert anc[0]==(143,84,13,2,5) and anc[-1]!=(38,0,7,0,0,0,0)
    assert (B.rank,D.rank,H.rank,len(H.right))==(0,1,0,4)
    assert len(D.pivots)==1
    h=r.digest(tuple(sorted(P.items())))
    signature=(B.rank,D.rank,H.rank,d,max(map(sum,P)),len(parts))
    n=sum(p**len(N) for _,N,*_ in parts)
    assert n==p**10
    led13.append((anc,q0,h,signature,n,p**23))
'''
gate = r'''        assert m==13
        degree=tuple(max((sum(e) for e,c in G.items() if c[j]),default=-1)
                     for j in range(5))
        assert degree==(2,1,-1,-1,-1)
        z=(0,)*m
        quad={e:(c[0],) for e,c in G.items() if sum(e)==2 and c[0]}
        Hess=[r.jacobian(quad,r.unit(m,j),1)[0] for j in range(m)]
        J=r.jacobian(G,z,5)
        A=r.Frame([J[1],*Hess],m)
        direction=next(v for v in A.right if r.dot(J[0],v)%p)
        c1=val(G,z,5)[1]
        y=r.Frame([J[1]],m).solve((-c1%p,))
        assert y is not None
        k=-val(G,y,5)[0]*pow(r.dot(J[0],direction)%p,-1,p)%p
        t0=r.add(y,direction,k)
        assert not any(val(G,t0,5))
        n=p**(m-2)
'''
receipt = r'''    row=(anc,q0,h,signature,tuple(sorted(Counter(b[-1] for b in bundle).items())),
         sum(t[-1] for t in bundle),r.digest(sorted(bundle)))
    led14.append(row)
    print("C14",row,flush=True)
'''

span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
s = s.replace("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n", "")
i = s.index("def inspect13(")
s = s[:i]+reader+s[i:]
span("    if anc[-1]!=", "    assert all(sum(", mask)
span("        def g(e,j):", "        for positive in", gate)
s = s.replace("        for positive in (False,True):",
              "        for positive in (False,True):\n            t=t0")
span("    row=(q0,h", "\nsys.argv=", receipt)
s = s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
sys.argv = [source, stack]
env = {}
exec(compile(s,"<K5(0) m9>", "exec"),env)
p, r = 11, env["r"]
lo, hi = env["led13"], env["led14"]
assert len(hi)==len({(a,q) for a,q,*_ in hi})==33
assert len({a for a,*_ in hi})==3
assert all(row[-2]==p**12 for row in hi)
assert sum(row[-2] for row in hi)*p**23==3*p**36
assert r.digest(sorted(lo))=="9950e3694d543889da03cc34198ad9863831112613ddb538acdf65b8f0322ccf"
assert r.digest(sorted(hi))=="a4514ec08a1da382a80f71ed1ecaadad6a864ccda0d11d1c4450222f8609b528"
print("TOTAL",len(hi),3*p**36,r.digest(sorted(hi)),r.digest(sorted(lo)))
```

回执为 `SCHUR 10`、`CACHE14 126` 和 `TOTAL 33 92738041598612017907020058810662360083`，两层账本 SHA 如脚本所示。剩余 167 张是 165 张每图有 121 个八维块的图，以及两张四次门图。读器在十键上的覆盖只涉及六行包的恢复。第十四层计数仍限于上述已覆盖图。 

这十个键为 i=0,1,2,3,4,5,6,7,9,10；不含 K5(8)。独立重放得到全部 33 图相同摘要；另用 `python3 -I -S -B raw_k50_batch.py k50_batch.out` 独立有理数卷积重算了一个原始正控和一个严格否决。`k50_979_pinned.py` 为 #979 的固定输入原件。
