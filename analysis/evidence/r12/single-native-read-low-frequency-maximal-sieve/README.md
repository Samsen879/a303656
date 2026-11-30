**一条真实旁读的非零频率 \(0<|a|\le X^{.050}\) 可以从签名单点和中扣除。** 在下述硬门分支，扣除项为
\[
O\!\left(VH\,\mathcal B\,X^{-.003}\right),
\qquad
\mathcal B=\prod_{i=0}^{3} B(e_i)^2,
\]
其中 \(B(e_i)\) 是原 Vaughan 权。证明在同一个实际地址上保留其余七条真读，把所选旁读的各项硬门编成素数区间，然后在区间内先作带符号频率求和。这个范围只涉及一条旁读的低频部分。高频余项及 #367 的全局界仍待估计。

### 原硬门的区间表示

固定四个实际 \(e_i\)、外层 \(D\) 和低模相位，保留小 \(g\)、双锚单点及八素数互异的支持。设左侧所选旁读的本原式为 \(F_i(Z)=A_i+B_iZ\)，正在变化的读素数为 \(\ell\)，其实际伴侣为 \(r\)。固定 \((Z,k)\)、其余七个真读及其伴侣，再固定 \(r\)。该分支对 \(\ell\) 的门具有如下形式。

- 两端原肩部乘积界、\(\ell<r\)、真实目标 \(X<4c\ell r+s\le2X\) 和大乘积门各给出一个区间。外层的 \(4De_i+t\) 门独立保留。固定 \(r\) 后，低模乘积门给出一个固定模数 \(W\) 下的剩余类。
- 互异、单位及全远条件删除 \(O(1)\) 个点或区间。特别是 \(\ell\mid mn\) 只删除锚余商乘积的 \(O(1)\) 枚大素因子。同端不同原生式无法共享一枚合格读素数，所以同端余商 gcd 门可直接由原仿射值计算，在真读处精确一致。
- 对每个其他固定余商 \(u\)，长关系门禁掉
  \[
  |aF_i(Z)-bu\ell|\le T\ell,\qquad 1\le a,b\le X^{.02}.
  \]
  每个 \((a,b)\) 给出一个实区间，整数端点用向上、向下取整保留。因此长关系门至多增加 \(O(X^{.04})\) 个区间。

这些规则给出一个在未命中点也定义的乘子。所选读门 \(\mathbf1_{\ell\mid F_i(Z)}\) 保留为独立因子，整个原项在真命中处精确恢复。以下结论适用于这些门，以及与所选 \(\ell\) 无关的附加硬门。若另加依赖 \(\ell\) 的筛选，须将它造成的区间数计入预算。 [原生提升、外层目标与硬窗](https://github.com/Samsen879/a303656/pull/948/files)

### 带真窗的极大二阶矩

设 \(r_\ell\equiv-A_i\overline{B_i}\pmod\ell\)，对候选素数定义
\[
L_\ell(Z)=\frac{\chi_4(\ell)}{\ell}
 \sum_{0<|a|\le K}e\!\left(\frac{a(Z-r_\ell)}{\ell}\right),
\qquad 2K<P_{\min}.
\]
这是该旁读在原 \(Z\) 坐标的精确非零低频块。设 \(\mathcal M_J(Z)\) 为在任一 \(W\) 类内、任意至多 \(J\) 个互不相交素数区间上，\(\left|\sum_\ell L_\ell(Z)\right|\) 的最大值。则在任意实际长度为 \(V\) 的整数窗上，
\[
\sum_Z \mathcal M_J(Z)^2
 \ll J(\log X)^2(V+P_{\max}^2)\frac K{P_{\min}}.
\tag{1}
\]

证明是按素数序号建二进树。一个区间每层至多用两个节点，\(J\) 个区间共用 \(O(J\log X)\) 个节点。逐点 Cauchy–Schwarz 后，对全部节点作平方和。每层各节点和各 \(W\) 类的频率系数支撑互不相交。由于所有 \(a/\ell\) 都是约分后的非零分数，圆周间距至少为 \(P_{\max}^{-2}\)，故每层用一次大筛，系数平方和
\[
\sum_\ell 2K/\ell^2\ll K/P_{\min}
\]
只支付一次。再求和于 \(O(\log X)\) 层即得 (1)。这里保留了 \(\sqrt J\) 的范数成本。 [Montgomery–Vaughan 的大筛不等式](https://doi.org/10.1112/S0025579300004708)

在给定地址上，其余七条真读各只有 \(O(1)\) 枚可选大素因子。所有真实伴侣的倒数和可用 \(O(\log X)\) 支付，原 Vaughan 权、读符号和位移权均保留在估计中。对 \(k\) 求和，再对原 \(Z\) 窗使用 (1)，低频块的绝对贡献至多
\[
VH\,\mathcal B(\log X)^{O(1)}
\left[J K\left(1+\frac{P_{\max}^2}{V}\right)
          \frac1{P_{\min}}\right]^{1/2}.
\tag{2}
\]
所以显式条件是括号内具有固定幂节省。在 \(J\ll X^{.040}\)、\(P_{\min}\ge X^{.4278}\)、\(P_{\max}\le X^{.4282}\)、\(V\gg X^{.5256}\) 的盒内，\(K=\lfloor X^{.050}\rfloor\) 给出括号指数
\[
.040+.050+2(.4282)-.5256-.4278=-.0070.
\]
开平方并吸收对数即得 \(X^{-.003}\)。同样的证明允许任意固定 \(K\le X^\beta\)、\(\beta<.057\)。该界不需要假设六条读门独立。 [#945 的原指数盒](https://github.com/Samsen879/a303656/pull/945/files)

### 内联复验

两个既有的真八读地址分别具有负、正签名。以下代码独立检查真实目标和伴侣门，并对左侧第二条旁读比较逐素数判定、硬区间编译和二进块重建。第一组有 3233 枚通过区间及单位门的候选素数，第二组有 948 枚。再施加原低模类后，各留下一个经实际整除验证的读素数。这个有限测试核查整数端点和门的编译。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=100000n;
const es=[82231n,102427n,122623n,142819n], vp=[82231n,7879n,2609n,569n];
const data=[
 [204742197,204816885,
  [[109589,172517],[118369,141829],[133633,165553],[143509,179833]],
  [[117329,179897],[152729,189389],[147229,161461],[143291,195047]]],
 [264232420,264251476,
  [[151603,157411],[126107,127343],[155861,163469],[145543,159979]],
  [[119489,143177],[111317,159233],[153059,189851],[157637,170441]]]
];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
const gcd=(a,b)=>b?gcd(b,a%b):a, ceil=(a,b)=>(a+b-1n)/b;
const chi=p=>p%4n===1n?1n:-1n;
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(y=>(n-y)%16n===4n&&gcd(n-y,35n)===1n);
const fs=es.map(e=>{const a=D*e+w,b=C*e,h=gcd(a,b);return[a/h,b/h]});
const F=(i,z)=>fs[i][0]+fs[i][1]*z;
function cut(intervals,a,b){
  if(a>b)return intervals;
  return intervals.flatMap(([l,r])=>[[l,min(r,a-1n)],[max(l,b+1n),r]]
    .filter(([u,v])=>u<=v));
}
function dyad(l,r,n,out){
  function go(a,b){
    if(r<a||b<l)return;
    if(l<=a&&b<=r){out.push([a,b]);return}
    const m=(a+b)>>1;go(a,m);go(m+1,b);
  }
  go(0,n-1);
}
ck(gcd(D,w)===1n&&D===(20n**2n+43n**2n)*1399n);
for(const [zz,yy,left,right] of data){
  const Z=BigInt(zz),Y=BigInt(yy),k=Y-Z,L=Z-1000n,R=Y+1000n;
  const rows=[left,right].map(row=>row.map(x=>x.map(BigInt)));
  const i=1,p0=rows[0][i][0],r=rows[0][i][1],q=rows[1][i][0];
  const pA=rows[0][0][0],qA=rows[1][0][0];
  ck(0n<k&&k<H&&R-L<pA&&H<qA);
  const g=gcd(F(0,Z),k),m=F(0,Z)/(g*pA),n=F(0,Y)/(g*qA);
  const fixed=rows.flatMap((row,j)=>row.flatMap((pair,h)=>
    j===0&&h===i?[pair[1]]:pair));
  for(const [j,row] of rows.entries()){
    const cof=[];
    for(const [h,[p,r]] of row.entries()){
      const e=es[h], f=F(h,j?Y:Z);
      ck(prime(p)&&prime(r)&&prime(vp[h])&&e%vp[h]===0n&&vp[h]**80n>X);
      ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n);
      ck(gate(4n*D*e+t)&&gate(4n*c*p*r+s)&&(D*e+w)%(11n*c)===0n);
      ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
      ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
      if(h)ck(gcd(p,m*n)===1n);
      cof.push(f/p);
    }
    ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  }
  ck(new Set(rows.flat(2)).size===16);
  ck(rows[0].every(([p],h)=>abs(p-rows[1][h][0])>200n));
  ck(rows.every(row=>row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L))));

  // At X=10^12 the integer cutoffs for a, b and T are all 1.
  const f=F(i,Z),us=rows[0].flatMap(([p],j)=>j===i?[]:[F(j,Z)/p]);
  const opp=rows[0].slice(2).map(a=>a[0]), low=64n*R,high=128n*L;
  const pLo=104001n,pHi=171500n;
  let lo=max(pLo,max(es[i]+1n,max((X-s)/(4n*c*r)+1n,(2n*X-s)/(8n*c*r)+1n)));
  let hi=min(pHi,min(r-1n,(2n*X-s)/(4n*c*r)));
  for(const b of opp){lo=max(lo,ceil(low,b));hi=min(hi,(high-1n)/b)}
  let intervals=lo<=hi?[[lo,hi]]:[];
  intervals=cut(intervals,q-200n,q+200n);
  for(const u of us)intervals=cut(intervals,ceil(f,u+1n),f/(u-1n));
  for(const a of fixed)intervals=cut(intervals,a,a);

  const phase=p=>(D*es[i]+w)/c%W===p*r%W;
  const universe=[],direct=[],compiled=[];
  let bare=0;
  for(let p=pLo;p<=pHi;p++){
    if(!prime(p)||gcd(p,c*w*C*g*m*n)!==1n)continue;
    const a=intervals.some(([l,r])=>l<=p&&p<=r);
    const b=es[i]<p&&p<r&&X<4n*c*p*r+s&&4n*c*p*r+s<=2n*X&&
      8n*c*p*r>2n*X-s&&abs(p-q)>200n&&!fixed.includes(p)&&
      opp.every(v=>low<=p*v&&p*v<high)&&us.every(u=>abs(f-u*p)>p);
    ck(a===b);
    if(b)bare++;
    if(phase(p)){
      universe.push(p);
      if(b){ck(gate(4n*c*p*r+s));direct.push(p)}
    }
  }
  let padded=1;
  while(padded<universe.length)padded*=2;
  const blocks=[];
  for(const [l,r] of intervals){
    const a=universe.findIndex(p=>p>=l),b=universe.findLastIndex(p=>p<=r);
    if(a>=0&&a<=b)dyad(a,b,padded,blocks);
  }
  for(const [a,b] of blocks)compiled.push(...universe.slice(a,b+1));
  ck(direct.join()===compiled.join());
  const actual=direct.filter(p=>f%p===0n);
  ck(actual.join()===p0.toString());
  const sign=rows.flat().reduce((a,[p])=>a*chi(p),1n);
  console.log([zz,bare,direct.join(","),actual.join(","),sign].join(" "));
}
```

实测输出

```text
204742197 3233 118369 118369 -1
264232420 948 126107 126107 1
```