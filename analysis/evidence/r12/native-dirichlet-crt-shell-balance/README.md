**先对行列式 \(d\) 求和后，可以严格支付远根壳层中靠近 Dirichlet 核零点的一部分。** 其余中间壳层可化成原签名根质量的半周期差，替换误差具有幂节省。这个差仍需联合估计。此次结论作用于已选的近频带，未覆盖其频率补集，也未改变 #367 的全局界。

### 从复合模相位回到实际 CRT 根

固定原外层 \(D,e_i\)、实际地址 \(z,y=z+k\) 及其余六条真读。设两枚变量读素数为 \(p,q\)，\(m=pq\)，\(U\) 是 \(r_p\bmod p\) 与 \(r_q-k\bmod q\) 的 CRT 合并。令 \(h\) 为 \(z-U\bmod m\) 的居中整数代表。上一轮复合模倒数式等于 \(e(dh/m)\)。恢复近频带内的小约分尺度和低分子，仍由上一轮的绝对界支付。于是可以在精确硬截止 \(N_m=\lfloor m/V\rfloor\) 下先求完 \(d\)：
\[
K_m(h)=\frac1m\sum_{0<|d|\le N_m}e(dh/m)
=\frac1m\left[
\frac{\sin((2N_m+1)\pi h/m)}{\sin(\pi h/m)}-1
\right].
\tag{1}
\]
在 \(h=0\) 时，\(K_m(0)=2N_m/m\)，且这一条件恰好是两槽在原地址同时真读。单独看模 \(p\)、模 \(q\) 或倒数式的辅助导子，会失去完整 \(h\) 的位置。 [#948 的实际 CRT 提升](https://github.com/Samsen879/a303656/pull/948/files)

对固定 \(z,k,h\)，实际候选必须满足
\[
p\mid F_i(z-h),\qquad q\mid F_j(y-h).
\]
在原正肩部，两个本原斜率均大于 \(1\)，所以本原仿射式没有整数零点。对 \(|h|\le P_{\max}^2\)，两值仍为 \(X^{O(1)}\)，各只有 \(O_\epsilon(1)\) 个原尺度素因子。记 \(A_{z,k}(h)\) 为这些候选的**原带符号权和**，其中包含 \(\chi_4(pq)\)、真实伴侣、Vaughan 权及全部硬门，\(1/m\) 已计入核 (1)。于是每个 \(h\) 的绝对权预算为 \(O_\epsilon(\mathcal B(\log X)^C)\)。原硬门在 \(z,y\) 处检验，平移只用于恢复候选根。

### 可支付壳层与剩余半周期差

由 \(|2N_m+1-2m/V|\le1\)，在 \(0<|h|\le m/4\) 一致有
\[
K_m(h)=\frac{\sin(2\pi h/V)}{\pi h}+O(1/m).
\tag{2}
\]
误差来自分子的相位变化、分母的正弦展开及 (1) 中明确保留的 \(-1/m\)。

设 \(M_-\) 是该盒的最小素数乘积，取壳层 \(R<|h|\le2R\)，其中 \(R\ge V\)、\(2R\le M_-/4\)。若再要求
\[
\operatorname{dist}(2h,V\mathbb Z)\le\eta V,
\]
则每个完整周期内只有 \(O(\eta V+1)\) 个整数，整个壳层至多 \(O(R(\eta+V^{-1}))\) 个。由 (2) 和逐根权界，这部分在每个实际地址的归一化预算为
\[
O\!\left((\log X)^C
       (\eta+V^{-1})(\eta+R/M_-)\right).
\]
例如取 \(\eta=X^{-.020}\)、\(VX^{.040}\le R\le M_-X^{-.040}/8\)，该区域给出 \(X^{-.040}\) 乘对数因子的节省。壳层范围在原指数盒内非空。 [#945 的原指数盒](https://github.com/Samsen879/a303656/pull/945/files)

整个中间壳层还有一个可直接使用的带符号转移。先取偶数 \(V\)，分正负壳层处理。将每个完整长度 \(V\) 的块前一半 \(h\) 与 \(h+V/2\) 配对，保留同一个 \(z,k\)。由 (2)，正壳层的原和等于
\[
\sum_{h\ {\rm 在各块前半}}
 \frac{\sin(2\pi h/V)}{\pi h}\,
 \bigl(A_{z,k}(h)-A_{z,k}(h+V/2)\bigr)
+O\!\left(\mathcal B(\log X)^C
       \left[\frac VR+\frac R{M_-}\right]\right).
\tag{3}
\]
两端未配对的短块与分母变化都由 \(V/R\) 支付。奇数 \(V\) 可用 \(\lfloor V/2\rfloor\)，另加 \(O(\mathcal B(\log X)^C/V)\)。这条转移同时保留两枚读素数和原签名。余下需要估计的是 (3) 中的加权半周期差，逐根计数无法给出该差的节省。

### 内联复验

同一真实地址和其余六条真读下，原伴侣给出 \(h=0\) 的真共址。另一对实际伴侣留下五组通过硬门的候选，其中一组的两个单模投影都小于窗宽，完整 CRT 位移却为 \(673015388\)。它落在核零点附近，并且在这组真实伴侣支持内没有半周期对应项。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n,V=R-L;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ok(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(x,m)=>(x%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function inv(x,m){
  let a=mod(x,m),b=m,u=1n,v=0n;
  while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
  ok(a===1n);
  return mod(u,m);
}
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
const root=(i,p)=>mod(-(D*E[i]+w)*inv(C*E[i],p),p);
const lo=64n*R,hi=128n*L;
ok(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ok(V<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
ok(new Set([A,B].flat(2)).size===16&&2n**50n>X&&2n**40n>X);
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
  const fixed=A[i===1?3:0][0],out=[];
  for(let p=104001n;p<=171500n;p++){
    if(p>=r||p<=E[i]||gcd(p,m*n*C*c*w)!==1n||frozen.includes(p))continue;
    if(!support(i,p,r)||abs(p-B[i][0])<=200n||p*fixed<lo||p*fixed>=hi)continue;
    if([0,3].some(j=>abs(F(i,Z)-p*(F(j,Z)/A[j][0]))<=p))continue;
    out.push(p);
  }
  return out;
}
function center(a,m){
  const x=mod(a,m);
  return 2n*x>m?x-m:x;
}
function kernel(p,q){
  const m=p*q,a=root(1,p),b=root(2,q);
  const U=a+p*mod((b-a)*inv(p,q),q);
  const h=center(Z-U,m),d=m/V;
  ok(d*V<=m&&(d+1n)*V>m);
  ok(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  ok((h===0n)===(F(1,Z)%p===0n&&F(2,Z)%q===0n));
  return [m,h,d];
}
const p0=A[1][0],q0=A[2][0],[m0,h0,d0]=kernel(p0,q0);
ok(h0===0n);
console.log([p0,q0,h0,2n*d0,m0].join(" "));

const r=138647n,u=138637n;
ok(r!==u&&!frozen.includes(r)&&!frozen.includes(u));
const P=options(1,r).filter(p=>p!==u),Q=options(2,u).filter(q=>q!==r);
const mass=new Map();
for(const p of P)for(const q of Q){
  if(p===q||p*q<lo||p*q>=hi||abs(F(1,Z)*q-F(2,Z)*p)<=p*q)continue;
  const [,h,d]=kernel(p,q);
  ok(h!==0n&&d>0n);
  mass.set(h,(mass.get(h)||0n)+chi(p*q));
}
ok(mass.size===5);
const p=136403n,q=138517n,[M,h,d]=kernel(p,q);
ok(P.includes(p)&&Q.includes(q)&&600000000n<h&&h<=1200000000n&&4n*h<M);
const pp=center(h,p),qq=center(h,q),notch=abs(center(2n*h,V));
ok(abs(pp)<V&&abs(qq)<V&&h>V&&25n*notch<V);
ok(mass.get(h)===-1n&&!mass.has(h+V/2n)&&!mass.has(h-V/2n));
console.log([p,q,h,d,pp,qq,notch,mass.get(h),mass.get(h+V/2n)||0n].join(" "));
```

首行是 \(p,q,h\) 及真共址核值的分子、分母。次行是 \(p,q,h,N_m\)、两个居中投影、核零点距离、该根的读签名及其半周期对应签名。该行的伴侣倒数是共同常数。

```text
118369 133633 0 412528 15818004577
136403 138517 673015388 246376 2986 -38715 3000 -1 0
```