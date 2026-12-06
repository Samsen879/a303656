**正肩部的两条同侧、同乘积组旁读，可以同时删去 \(0<|a|\le X^{.090}\) 的频率。** 每个固定原生外层单元的改变量为
\[
O\!\left(VH\,\mathcal B\,X^{-.003}\right),
\qquad \mathcal B=\prod_{i=0}^{3}B(e_i)^2.
\]
两条读门的零频均保留。改进来自把每条长关系禁区按**至多一个整数删点**支付，因而无需承担上一轮的 \(J\asymp X^{.04}\) 极大区间成本。结论保留双锚单点、小 \(g\)、原伴侣、Vaughan 权及两个实际窗端点。高频余项和 #367 全局界仍待估计。

### 长关系门的整数宽度

固定四个实际 \(e_i\)、外层 \(D\) 和低模相位。用 \(F_i(z)=A_i+B_i z\) 表示提升地址上的本原仿射式，实际目标仍用 \(4De_i+t\) 检验。取正肩部分支 \(\rho,w>0\)、\(z\gg V\)、\((e_i,w)=1\)。固定内容至多为 \(C\)，故 \(B_i\ge e_i\)，且 \(F_i(z)\gg e_iV\)。在原盒
\[
e_i\gg X^{.3748},\quad V\gg X^{.5256},\quad
P_{\min}\ge X^{.4278},\quad P_{\max}\le X^{.4282}
\]
内，候选素数 \(\ell'\) 所对应的余商 \(u=F_j(z)/\ell'\gg X^{.4722}\)。此下界也适用于频率展开后出现的正有理余商。 [#945 的指数盒](https://github.com/Samsen879/a303656/pull/945/files) [#948 的内外层地址](https://github.com/Samsen879/a303656/pull/948/files)

对固定 \(a,b\le X^{.02}\)，原长关系禁区为
\[
|aF_i(z)-bu\ell|\le T\ell,\qquad T\le X^{.025}.
\]
它的闭区间端点为 \(aF_i/(bu+T)\) 和 \(aF_i/(bu-T)\)。若区间与原素数盒相交，则左端至多 \(P_{\max}\)，整个区间宽度至多
\[
\frac{2TP_{\max}}{bu-T}\ll X^{-.019}.
\]
因此对每个固定的其他读素数，全部长关系至多删去 \(O(X^{.04})\) 个整数。若两条旁读都已展开，固定其中一枚，另一枚仍满足同一宽度界。闭区间用 \(\lceil\cdot\rceil,\lfloor\cdot\rfloor\) 转成整数禁区，遇到空区间贡献为零。

### 两条旁读怎样同时截断

写
\[
D_\ell(z)=\mathbf1_{\ell\mid F_i(z)}
 =\frac1\ell+L_\ell(z)+H_\ell(z),\qquad
L_\ell(z)=\frac1\ell\sum_{0<|a|\le K}
 e\!\left(a(z-r_\ell)/\ell\right).
\]
读符号 \(\chi_4(\ell)\) 始终乘在整项外，零频实际带权为 \(\chi_4(\ell)/\ell\)。

**单低频项。** 其余七条仍要求真读。先固定实际伴侣。长关系删点的误差逐地址为 \(O(X^{.04}K/P_{\min})\)，因为每点的低频绝对值至多 \(2K/P_{\min}\)。其余门留下有界个素数区间及固定低模类。上一轮的区间极大大筛于是可用 \(J=O(1)\)。除去伴侣倒数和等对数因子，归一化预算为
\[
\left[\left(1+\frac{P_{\max}^2}{V}\right)
                  \frac K{P_{\min}}\right]^{1/2}.
\tag{1}
\]
这里在每个素数区间内先求带原读符号的频率和，再对实际地址取范数。 [Montgomery–Vaughan 大筛](https://doi.org/10.1112/S0025579300004708)

**双低频项。** 选同一地址、同一乘积组内的两个旁读槽，例如左地址的第 2、3 槽，从零编号。冻结两枚真实伴侣及另外六条真读后，每枚变量素数的肩部乘积约束只与另一组的固定素数相乘。目标端点、低模类、全远门和单位门也逐槽可读。同端 primitive gcd 门从原仿射值计算，在真读上与原余商门一致。

两个变量间剩下的互异对角和长关系可逐条扣除。对每枚固定素数，另一轴至多删除 \(O(X^{.04})\) 点。用一轴的 \(2K_1/P_{\min}\) 点值界和另一轴的 \(\sum_\ell 2K_2/\ell\ll K_2\log X\)，删项成本为
\[
O\!\left(X^{.04}K_1K_2P_{\min}^{-1}\log X\right)
\]
乘上真实地址及权重预算。剩下的两轴在**同一个** \(z\) 上使用各自的区间极大函数，按 Cauchy–Schwarz 乘两条 (1)。这一步允许两轴在实际地址上完全相关。

对所选两槽，精确差式为
\[
D_1D_2-(D_1-L_1)(D_2-L_2)
=L_1D_2+D_1L_2-L_1L_2.
\]
前两项用单低频界，后一项用双低频界。取 \(K_1=K_2=\lfloor X^{.090}\rfloor\) 时，(1) 括号的指数为
\[
.090+2(.4282)-.5256-.4278=-.007.
\]
单低频开平方后可吸收固定对数损失，得到所报 \(X^{-.003}\)。同法允许任意固定频率指数 \(\beta<.097\)，节省量随 \(.097-\beta\) 缩小。原零频没有在分割中消失。另一乘积组内也同时选变量时，会出现两个变量直接相乘的硬界，本结论的矩形步骤仅用于上述同组选择。

### 内联整数复验

两组真八读对照使用相同外层 \(D\) 和 \(e_i\)，各用其原肩部硬窗。代码冻结两个真伴侣，枚举每轴候选，核对有理余商的联合长关系端点，再读两个实际整除。最后一列是**单个真命中项**的低频删除差乘 \(pq\)，含原八读签名。这是整数恒等式的复验。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=100000n,K=12n;
const es=[82231n,102427n,122623n,142819n],vp=[82231n,7879n,2609n,569n];
const data=[
 [204742197,204816885,
  [[109589,172517],[118369,141829],[133633,165553],[143509,179833]],
  [[117329,179897],[152729,189389],[147229,161461],[143291,195047]]],
 [264232420,264251476,
  [[151603,157411],[126107,127343],[155861,163469],[145543,159979]],
  [[119489,143177],[111317,159233],[153059,189851],[157637,170441]]]
];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const chi=p=>p%4n===1n?1n:-1n,ceil=(a,b)=>(a+b-1n)/b;
function prime(p){
  if(p<2n)return false;
  for(let a=2n;a*a<=p;a++)if(p%a===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const fs=es.map(e=>{const a=D*e+w,b=C*e,h=gcd(a,b);return[a/h,b/h]});
const F=(i,z)=>fs[i][0]+fs[i][1]*z;
const Pmin=104001n,Pmax=171500n;
ck(K**100n<=X**9n&&X**9n<(K+1n)**100n&&2n**50n>X&&2n**40n>X);
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n&&es.every(e=>gcd(e,w)===1n));

for(const [z0,y0,A,B] of data){
  const Z=BigInt(z0),Y=BigInt(y0),L=Z-1000n,R=Y+1000n,k=Y-Z;
  const rows=[A,B].map(a=>a.map(b=>b.map(BigInt)));
  const anchors=rows.map(a=>a[0][0]);
  ck(0n<k&&k<H&&H<anchors[1]&&R-L<anchors[0]);
  ck(new Set(rows.flat(2)).size===16);
  ck(rows[0].every(([p],i)=>abs(p-rows[1][i][0])>200n));
  const g=gcd(F(0,Z),k),m=F(0,Z)/(g*anchors[0]),n=F(0,Y)/(g*anchors[1]);
  ck(gcd(m*anchors[0],n*anchors[1])===1n);

  for(const [j,row] of rows.entries()){
    const cof=[];
    for(const [i,[p,r]] of row.entries()){
      const e=es[i],f=F(i,j?Y:Z);
      ck(prime(p)&&prime(r)&&prime(vp[i])&&e%vp[i]===0n&&vp[i]**80n>X);
      ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
      ck(gate(4n*D*e+t)&&gate(4n*c*p*r+s)&&(D*e+w)%(11n*c)===0n);
      ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
      ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
      cof.push(f/p);
    }
    ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
    ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
      64n*R<=p*q&&p*q<128n*L)));
  }

  const fixed=rows[0].slice(0,2).concat(rows[1]).flat()
    .concat(rows[0].slice(2).map(x=>x[1]));
  const bases=[];
  for(const i of [2,3]){
    const r=rows[0][i][1],pOther=rows[1][i][0],out=[];
    for(let p=Pmin;p<=Pmax;p++){
      if(es[i]>=p||p>=r||fixed.includes(p)||abs(p-pOther)<=200n)continue;
      if(gcd(p,c*w*C*m*n)!==1n||!prime(p))continue;
      if(!gate(4n*c*p*r+s)||8n*c*p*r<=2n*X-s||(D*es[i]+w)/c%W!==p*r%W)continue;
      if(rows[0].slice(0,2).some(([q])=>p*q<64n*R||128n*L<=p*q))continue;
      out.push(p);
    }
    bases.push(out);
  }
  function erase(i,u,p){
    const f=F(i,Z);
    ck(u-1n>2n*Pmax);
    const lo=ceil(f,u+1n),hi=f/(u-1n);
    ck(lo>hi||hi-lo<1n||hi<Pmin||lo>Pmax);
    const short=abs(f-u*p)<=p;
    ck(short===(lo<=p&&p<=hi));
    return short;
  }

  let kept=0,hit=0;
  for(const p of bases[0])for(const q of bases[1]){
    const other=rows[0].slice(0,2).map(([l],i)=>F(i,Z)/l);
    const cross=abs(F(2,Z)*q-F(3,Z)*p)<=p*q;
    const lo=ceil(F(2,Z)*q,F(3,Z)+q),hi=F(2,Z)*q/(F(3,Z)-q);
    ck(F(3,Z)-q>2n*Pmax*q);
    ck(lo>hi||hi-lo<1n||hi<Pmin||lo>Pmax);
    ck(cross===(lo<=p&&p<=hi));
    if(p===q||cross||other.some(u=>erase(2,u,p)||erase(3,u,q)))continue;
    kept++;
    if(F(2,Z)%p===0n&&F(3,Z)%q===0n)hit++;
  }
  ck(hit===1);
  const [p,q]=rows[0].slice(2).map(x=>x[0]);
  const sign=rows.flat().reduce((a,[l])=>a*chi(l),1n);
  const difference=sign*(p*q-(p-2n*K)*(q-2n*K));
  ck(difference===sign*(2n*K*(p+q)-4n*K*K));
  console.log([z0,...bases.map(x=>x.length),kept,hit,sign,difference].join(" "));
}
```

输出依次为左地址、两轴候选数、联合门后候选数、真双读数、完整签名、带符号差的分子。

```text
204742197 1 1 1 1 -1 -6650832
264232420 2 1 2 1 1 7233120
```