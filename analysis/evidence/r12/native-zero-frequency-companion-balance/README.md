**单槽零频在真实读素数和伴侣一起求和后，可以取得任意对数幂节省。** 条件是原乘积同余给出 \(pr\equiv a\bmod W\)，其中 \(4\mid W\) 且 \((a,W)=1\)，伴侣的允许余类具有零 \(\chi_4\) 总和。在所选原单位线路中，若另有原读与伴侣同 mod 4 号的门，非空分支必有 \(a\equiv1\pmod4\)；此时该门自动满足，全部约化伴侣类满足平衡条件。若冻结单个伴侣，读素数符号反而被同余锁定，确实会留下带符号主项。

这一结论与已证的双低频截断合用，可以在同一选定两槽中同时扣除**零频和 \(0<|h|\le X^{.090}\)**。比较后留下两条高频的乘积，#367 的全局界仍未改变。

### 真零频的两次素数进程平均

固定原生外层 \(D,e_i\)、真实地址 \((Z,Z+k)\)、其余读槽及其实际伴侣。写 \(p\) 为所选旁读素数，\(r\) 为它的实际伴侣。去掉与这两枚素数冲突的有限点和长关系删点后，原零频核心为
\[
\mathcal Z_{\mathcal C}=
\sum_{\substack{p,r\ {\rm prime}\\(p,r)\in\mathcal R\\
                  pr\equiv a\bmod W\\ r\bmod W\in\mathcal C}}
 \frac{\chi_4(p)}{pr}.
\]
这里 \(p,r\in[X^\epsilon,X^{O(1)}]\)，\(W\) 固定，\(\mathcal R\) 保留两条素数轴的区间、\(p<r\)、原目标硬端点以及 \(pr\) 的上下界。固定任一变量后，另一轴的实截面是有界个区间。端点可以依赖实际地址和其他读槽。原目标 \(4cpr+s\) 的低模门由 \(pr\bmod W\) 保留，外层目标 \(4De_i+t\) 独立保留。 [原生内外地址和硬窗](https://github.com/Samsen879/a303656/pull/948/files)

对任意 \(A>0\)，一致地有
\[
\boxed{\displaystyle
\mathcal Z_{\mathcal C}=
\frac{\chi_4(a)}{\varphi(W)^2}
\left(\sum_{\gamma\in\mathcal C}\chi_4(\gamma)\right)
\iint_{\mathcal R}\frac{du\,dv}{uv\log u\log v}
+O_A((\log X)^{-A}).}
\tag{1}
\]
固定 \(r\equiv\gamma\)，则 \(p\equiv a\bar\gamma\bmod W\)，读符号恒为 \(\chi_4(a)\chi_4(\gamma)\)。对 \(p\) 的真实区间作固定模素数定理和分部求和，把 \(1/p\) 加权计数替换成相应积分除以 \(\varphi(W)\)。误差是对数负幂的**绝对误差**，对短区间、空区间和移动端点一致。先把误差指数提高以支付 \(\sum_r1/r\ll\log X\)，再交换主项积分与 \(r\) 和。对每个积分变量，\(r\) 仍在原截面中，第二次使用固定模素数定理即得 (1)。没有使用短区间相对误差或增长模数结论。 [Walfisz 的素数进程估计](https://doi.org/10.1007/BF01218882)

全体约化类的 \(\chi_4\) 和为零。若只保留 \(r\equiv1\bmod4\)，(1) 的系数变成 \(\chi_4(a)/(2\varphi(W))\)，立刻显出固定伴侣类的偏差。对任意依赖地址的伴侣筛选，所需的附加条件是：在积分交换后得到的每个真实截面上，带 \(1/r\) 的伴侣 \(\chi_4\) 和有一致节省。仅知道读素数在各约化类中分布均匀无法处理这种筛选。

原正肩部的长关系仍可逐点支付。固定 \(r\) 及其余槽后，每个长关系禁区至多含一个整数，总共 \(O(X^{.04})\) 个。零频读因子大小为 \(1/p\)，删点误差至多
\[
O\!\left(X^{.04}P_{\min}^{-1}\log X\right).
\]
互异与单位门另外只删有界个大素因子或冻结素数。原 Vaughan 因子与所选 \(p,r\) 无关，原伴侣权 \(1/r\) 已包含在 (1) 中。

### 两个选定槽的比较

写 \(D_i=Z_i+L_i+H_i\)，其中 \(Z_i=1/\ell_i\)，\(L_i\) 为已付的非零低频。读符号始终乘在各槽外面。

- \(Z_1D_2,D_1Z_2,Z_1Z_2\) 可冻结另一槽后用 (1)。另一槽为真读时，候选素因子数有界。另一槽为零频时，用其倒数和支付。
- \(Z_1L_2,L_1Z_2\) 可先冻结零频槽，沿另一轴使用已有的带符号区间大筛。冻结素数后，原跨组乘积门成为单轴区间。零频轴的绝对倒数和只增加对数成本。这个步骤避免用素数定理的对数误差去乘低频块的 \(X^{.090}\) 点值预算。
- 其余含低频的项用已证的单、双低频界。

因此，在同一个原生正肩部、同一硬窗和已核验的低模门下，
\[
\sum \text{原权}\,(D_1D_2-H_1H_2)
 =O_A\!\left(VH\mathcal B(\log X)^{-A}\right)
\]
对每个固定 \(A>0\) 成立。其余六槽保持真读。这里扣除的是两个选定槽的低频及零频，留下的高频乘积仍需估计。

### 内联整数复验

复验冻结一个原生八读地址的其余七槽。代码从读素数和从伴侣各枚举一次，比较真实同余、硬端点及原长关系门留下的同一批素数对。零频精确有理和用素数 \(1000003\) 取模。固定原伴侣 \(141829\) 后，读素数只剩 \(118369\)，其零频严格为正。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,M=1000003n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ok(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,p)=>(a%p+p)%p,chi=p=>p%4n===1n?1n:-1n;
function inv(x,p){
  let b=p,a=mod(x,p),u=1n,v=0n;
  while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
  ok(a===1n);
  return mod(u,p);
}
function prime(p){
  if(p<2n)return false;
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return true;
}
const good=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(y=>(n-y)%16n===4n&&gcd(n-y,35n)===1n);
const F=(i,z)=>{
  const a=D*E[i]+w,b=C*E[i];
  return (a+b*z)/gcd(a,b);
};
const lo=64n*R,hi=128n*L;
ok(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ok(R-L<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
ok(new Set([A,B].flat(2)).size===16&&2n**50n>X&&2n**40n>X);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);

for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ok(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ok(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ok((D*e+w)%(11n*c)===0n&&good(4n*D*e+t)&&good(4n*c*p*r+s));
    ok((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ok((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ok(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ok(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>lo<=p*q&&p*q<hi)));
}

const P=104001n,Q=171500n,Rmax=(2n*X-s)/(4n*c*P);
const bad=[A[0],A[2],A[3],...B].flat(),i=1,e=E[i],f=F(i,Z);
const a=(D*e+w)/c%W;
const cof=[0,2,3].map(j=>F(j,Z)/A[j][0]);
const opp=A.slice(2).map(x=>x[0]);
const sieve=new Uint8Array(Number(Rmax)+1).fill(1);
sieve[0]=sieve[1]=0;
for(let p=2;p*p<sieve.length;p++)if(sieve[p])
  for(let q=p*p;q<sieve.length;q+=p)sieve[q]=0;
const isPrime=p=>p>=2n&&p<=Rmax&&!!sieve[Number(p)];
ok(prime(M)&&M>Rmax&&a%4n===1n);
const pbase=p=>isPrime(p)&&e<p&&gcd(p,c*w*C*m*n)===1n&&!bad.includes(p)&&
  abs(p-B[i][0])>200n&&opp.every(q=>lo<=p*q&&p*q<hi)&&
  cof.every(u=>abs(f-u*p)>p);
const rbase=r=>isPrime(r)&&gcd(r,W*c*w)===1n&&!bad.includes(r);
const viable=(p,r)=>p<r&&good(4n*c*p*r+s)&&8n*c*p*r>2n*X-s&&p*r%W===a;

const byP=[],byR=[];
for(let p=P;p<=Q;p++)if(pbase(p)){
  const l=p+1n,rr=mod(a*inv(p,W),W);
  for(let r=l+mod(rr-l,W);r<=Rmax;r+=W)
    if(rbase(r)&&viable(p,r))byP.push([p,r]);
}
for(let r=P+1n;r<=Rmax;r++)if(rbase(r)){
  const pp=mod(a*inv(r,W),W);
  for(let p=P+mod(pp-P,W);p<=Q&&p<r;p+=W)
    if(pbase(p)&&viable(p,r))byR.push([p,r]);
}
const key=rows=>rows.map(a=>a.join(",")).sort().join(";");
ok(key(byP)===key(byR));
function tally(rows){
  let plus=0,minus=0,total=0n;
  for(const [p,r] of rows){
    ok(chi(p)===chi(r));
    if(chi(p)===1n)plus++;else minus++;
    total=mod(total+chi(p)*inv(p*r,M),M);
  }
  return [plus,minus,total];
}
const fixed=byP.filter(([,r])=>r===A[i][1]);
const hit=byP.filter(([p])=>f%p===0n);
ok(fixed.length===1&&fixed[0][0]===A[i][0]);
ok(hit.some(([p,r])=>p===A[i][0]&&r===A[i][1]));
for(const rows of [byP,fixed,hit])console.log(tally(rows).join(" "));
```

三行依次为零频全部候选、固定原伴侣的零频候选、再施加实际读整除后的候选。各列是正号数、负号数、原有理权和模 \(1000003\)。第三行保留整除门，展示了零频平均为何不能直接推广到原读指示。

```text
5060 5137 581482
1 0 544160
6 0 446649
```