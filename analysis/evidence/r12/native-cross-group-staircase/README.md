**跨乘积组的两条旁读也能同时删去 \(0<|a|\le X^{.090}\) 的频率。** 在上一轮的正肩部分支中，原乘积硬窗只增加对数成本。每个固定原生外层单元的改变量仍为 \(O(VH\mathcal B X^{-.003})\)，其中 \(\mathcal B=\prod_i B(e_i)^2\) 是原 Vaughan 权乘积。两条读门的零频均保留。结论覆盖下述跨组硬窗，高频余项及 #367 全局界仍待估计。

### 单调阶梯界

固定原地址 \((Z,Z+k)\)、其余六个真读及全部实际伴侣。选跨组变量素数 \(p,q\)。单位门、各自的伴侣及目标硬界和与固定素数的乘积界，分别限制 \(p,q\) 到有界个区间和固定低模类。两个变量直接相乘的硬界保留为
\[
A(Z,k)\le pq<B(Z,k).
\]
其中 \(A,B\) 可以随真实地址和已冻结的读槽改变。对整数端点，这一门精确等于 \(\mathbf1_{pq\le B-1}-\mathbf1_{pq\le A-1}\)。

令 \(\mathsf S_u(z)^2\) 为 \(p\) 序列所有二进树节点的带符号和之平方总和，\(\mathsf S_v(y)\) 对 \(q\) 同定义。则对任何阈值 \(T\)，逐点有
\[
\left|\sum_{pq\le T}u_p(z)v_q(y)\right|
 \ll (\log X)^2\,\mathsf S_u(z)\mathsf S_v(y),
\tag{1}
\]
其中各轴自己的区间及低模类门可以保留。

证明如下。按素数大小排列两轴。对给定 \(p\)，可用 \(q\) 是长度 \(t(p)\) 的前缀，且 \(t(p)\) 单调。将前缀拆为极大二进节点，每层至多一个。一个节点出现所需的端点 \(t\) 属于一个整数区间，因此该节点对应的 \(p\) 也是一个区间。同一 \(q\) 层的这些 \(p\) 区间两两不交，\(q\) 节点也两两不交。交上各轴自己的有界个区间后，再用二进节点编译。每层做一次 Cauchy–Schwarz，同轴节点在该层的平方预算只支付一次。最后求和于 \(O(\log X)\) 层，得 (1)。低模类可以分别建树，再把平方预算相加。该逐点界也容许对 \(pq\) 加一个有界变差权，使用分部求和乘上其端点值与总变差即可。

### 代回真实低频和

在上一轮正肩部，余商 \(\gg X^{.4722}\)。固定一枚变量素数后，每条长关系禁区在另一轴的宽度至多
\[
2TP_{\max}/(bu-T)\ll X^{-.019}
\]
，其中此式的 \(T\) 是长关系容差，\(u\) 是固定后的正余商，可以是有理数。因此，双低频项中的互异对角与长关系可作为 \(O(X^{.04})\) 个逐轴删点支付。按上一轮的点值界，这部分归一化成本为
\[
O\!\left(X^{.04}K_1K_2P_{\min}^{-1}\log X\right).
\]
删点以外才用 (1)。同端 primitive 门仍由实际仿射值计算，在真读上保持与原余商门的一致性。 [原生提升地址与硬窗](https://github.com/Samsen879/a303656/pull/948/files)

对两轴取原读符号后的低频和，系数平方和分别为 \(O(K_i/P_{\min})\)。每层大筛平方预算为 \(O((V+P_{\max}^2)K_i/P_{\min})\)。固定 \(k\) 后，两个实际读坐标各为 \(Z\) 或 \(Z+k\)，都位于原 \(V\)-窗。对 (1) 在真实交窗中作 Cauchy–Schwarz，再求和于 \(k\)，双低频项的归一化预算为
\[
(\log X)^{O(1)}\frac{\sqrt{K_1K_2}}{P_{\min}}
             \left(1+\frac{P_{\max}^2}{V}\right)
\]
，加上上述删点成本。此处没有分别估计两轴的占用比例。 [Montgomery–Vaughan 大筛](https://doi.org/10.1112/S0025579300004708)

取 \(K_i=\lfloor X^{.090}\rfloor\)，原盒下双低频主预算指数仍是
\[
.090+2(.4282)-.5256-.4278=-.007.
\]
单低频项冻结另一条真读后，乘积门直接成为一个素数区间，仍有开平方后的 \(X^{-.0035}\) 预算。故
\[
D_1D_2-(D_1-L_1)(D_2-L_2)=L_1D_2+D_1L_2-L_1L_2
\]
在原权下给出所报 \(X^{-.003}\) 改变量。这里 \(L_i\) 仅含非零低频，\(D_i-L_i\) 仍含零频 \(1/\ell_i\)。 [#945 的原指数盒](https://github.com/Samsen879/a303656/pull/945/files)

### 内联复验

同一原生地址和硬窗下，原伴侣给出一个真跨组双读，完整八读符号为负。更换为两个仍过各自原门的实际伴侣后，跨组矩形有六对候选，原乘积窗恰删一对，五对存活候选均需再读实际整除，结果真双读为零。代码还对每个真实候选乘积分别检验等号前后两个阶梯端点。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=100000n,K=12n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
const abs=a=>a<0n?-a:a,gcd=(a,b)=>b?gcd(b,a%b):a;
const chi=p=>p%4n===1n?1n:-1n;
function ok(a){if(!a)throw Error("check")}
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const good=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const F=(i,z)=>{
  const a=D*E[i]+w,b=C*E[i];
  return (a+b*z)/gcd(a,b);
};
const lo=64n*R,hi=128n*L;
ok(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n&&E.every(e=>gcd(e,w)===1n));
ok(2n**50n>X&&2n**40n>X&&K**100n<=X**9n&&X**9n<(K+1n)**100n);
ok(Z<Y&&Y-Z<H&&H<B[0][0]&&R-L<A[0][0]&&new Set([A,B].flat(2)).size===16);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);

function support(i,p,r){
  const e=E[i];
  return prime(p)&&prime(r)&&e<p&&p<r&&gcd(p*r,c*w)===1n&&
    (D*e+w)/c%W===p*r%W&&good(4n*c*p*r+s)&&8n*c*p*r>2n*X-s;
}
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ok(prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ok((D*e+w)%(11n*c)===0n&&good(4n*D*e+t));
    ok((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ok(support(i,p,r)&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ok(abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ok(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ok(row.slice(0,2).every(([a])=>row.slice(2).every(([b])=>lo<=a*b&&a*b<hi)));
}
const frozen=[A[0],A[3],...B].flat();
function options(i,r){
  const fixedPrime=A[i===1?3:0][0],out=[];
  for(let p=104001n;p<=171500n;p++){
    if(p>=r||p<=E[i]||gcd(p,m*n*C*c*w)!==1n||frozen.includes(p))continue;
    if(!support(i,p,r)||abs(p-B[i][0])<=200n||
       p*fixedPrime<lo||p*fixedPrime>=hi)continue;
    if([0,3].some(j=>abs(F(i,Z)-p*(F(j,Z)/A[j][0]))<=p))continue;
    out.push(p);
  }
  return out;
}
function pieces(t,n){
  const out=[];
  for(let l=0,size=n;size>0;size/=2)
    if(t>=size){out.push([l,l+size]);l+=size;t-=size}
  return out;
}
function staircase(P,Q,T){
  let cap=1;
  while(cap<Q.length)cap*=2;
  const blocks=new Map();
  for(const [i,p] of P.entries()){
    const n=Q.filter(q=>p*q<=T).length;
    for(const [l,r] of pieces(n,cap)){
      const id=l+','+r;
      if(!blocks.has(id))blocks.set(id,{l,r,rows:[]});
      blocks.get(id).rows.push(i);
    }
  }
  const used=new Set(),lev=new Set();
  let sum=0n;
  for(const {l,r,rows} of blocks.values()){
    ok(rows.every((i,j)=>j===0||i===rows[j-1]+1));
    for(const i of rows){
      const key=(r-l)+','+i;
      ok(!lev.has(key));lev.add(key);
      for(let j=l;j<r;j++){
        const key=i+','+j;
        ok(!used.has(key));used.add(key);
        sum+=chi(P[i])*chi(Q[j]);
      }
    }
  }
  ok(P.every((p,i)=>Q.every((q,j)=>used.has(i+','+j)===(p*q<=T))));
  return sum;
}
for(const [r,s] of [[A[1][1],A[2][1]],[138647n,138637n]]){
  ok(r!==s&&!frozen.includes(r)&&!frozen.includes(s));
  const P=options(1,r).filter(p=>p!==s),Q=options(2,s).filter(q=>q!==r);
  const all=P.flatMap(p=>Q.map(q=>[p,q]));
  for(const T of [lo-1n,hi-1n,...all.flatMap(([p,q])=>[p*q-1n,p*q])])
    staircase(P,Q,T);
  const win=all.filter(([p,q])=>lo<=p*q&&p*q<hi);
  const sum=staircase(P,Q,hi-1n)-staircase(P,Q,lo-1n);
  ok(sum===win.reduce((z,[p,q])=>z+chi(p)*chi(q),0n));
  const kept=win.filter(([p,q])=>p!==q&&abs(F(1,Z)*q-F(2,Z)*p)>p*q);
  const hits=kept.filter(([p,q])=>F(1,Z)%p===0n&&F(2,Z)%q===0n);
  if(r===A[1][1]){
    ok(hits.length===1&&hits[0][0]===A[1][0]&&hits[0][1]===A[2][0]);
  }else{
    ok(win.length>0&&win.length<all.length&&hits.length===0);
  }
  console.log([r,s,P.join(","),Q.join(","),all.length,win.length,sum,hits.length].join(" "));
}
ok([A,B].flat().reduce((a,[p])=>a*chi(p),1n)===-1n);
const [p,q]=[A[1][0],A[2][0]];
const delta=p*q-(p-2n*K)*(q-2n*K);
ok(delta===2n*K*(p+q)-4n*K*K);
console.log([lo,hi,-delta].join(" "));
```

输出前两行的最后四列为矩形候选数、乘积窗候选数、乘积窗读签名和、真双读数。末行为两个硬端点及原真命中低频删除差的带符号分子，分母为 \(pq\)。

```text
141829 165553 118369 133633 1 1 1 1
138647 138637 106163,121283,136403 123397,138517 6 5 -5 0
13108344640 26206873216 -6047472
```