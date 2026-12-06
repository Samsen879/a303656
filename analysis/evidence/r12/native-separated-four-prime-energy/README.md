**半周期差可以归约到一个四枚读素数互异、两根相隔超过 \(V\) 的真实有符号二阶和。** 在中间壳层 \(T<|h|\le2T\) 上，所有近间距项和所有复用读素数的项，对二阶预算的合计误差为
\[
O_\epsilon\!\left(VH\mathcal B^2(\log X)^C
     \left[\frac{V+1}{T}+\frac1{P_{\min}}\right]\right).
\]
下面还给出同一原生硬窗内的两种对照。一对真实候选根恰隔半周期，但原伴侣权不同。另一个候选根的两个半周期邻点均没有原尺度读素因子。

### 实际壳层的二阶归约

固定原外层 \(D,e_i\)，在实际地址 \((z,y=z+k)\) 上保留其余六条真读、原伴侣、Vaughan 权和硬门。对每个居中根位移 \(h\)，候选两槽同时满足
\[
p\mid F_i(z-h),\qquad q\mid F_j(y-h).
\]
这里平移仅用于找到根。原目标和权仍在 \(z,y\) 处计算。两条本原仿射式的斜率大于 \(1\)，所以在整数上没有零点，在所用位移范围内大小为 \(X^{O(1)}\)。因此每个固定 \(z,k,h\) 只有 \(O_\epsilon(1)\) 个读素数对，伴侣绝对倒数和只增加对数因子。 [#948 的实际 CRT 提升与外层窗](https://github.com/Samsen879/a303656/pull/948/files)

令 \(S_{z,k}\) 为该壳层的带权和。它可以使用精确的非零行列式核 \(K_{pq}(h)\)，也可以使用上一轮半周期差展开后在两个半块上分别赋予的正弦权。这两种情况下，壳层内每项的核权均为 \(O(1/T)\)。展开 \(|S_{z,k}|^2\)，保留两份原签名与各自实际伴侣。

- **根间距 \(|h-h'|\le V\)。** 每个 \(h\) 至多对应 \(2V+1\) 个 \(h'\)。每点的读素数对数有界，两个核权各为 \(O(1/T)\)。所以逐地址的归一化预算为 \(O((V+1)/T)\)。
- **两项复用任一读素数。** 固定 \(h\) 和第一项的 \(p,q\)。若第二项复用 \(p\)，它在第二项任一槽的整除条件都把 \(h'\) 固定到一个模 \(p\) 的类。壳层内至多有 \(O(T/p+1)\) 个这样的 \(h'\)，另一枚读素数在每个 \(h'\) 上只有有界种选择。对 \(h\) 求和，再乘两个核权，成本为 \(O(P_{\min}^{-1}+T^{-1})\)。同样处理复用 \(q\)。这个计数同时覆盖同槽和跨槽复用。

从而
\[
\sum_{z,k}|S_{z,k}|^2
=\mathcal E_{\mathrm{sep}}
+O_\epsilon\!\left(VH\mathcal B^2(\log X)^C
            \left[\frac{V+1}{T}+\frac1{P_{\min}}\right]\right),
\]
其中 \(\mathcal E_{\mathrm{sep}}\) 是保留**四枚读素数互异、\(|h-h'|>V\)** 的原带符号二阶和。它仍使用同一个 \((z,k)\)，并带两组真实的读素数、伴侣和核相位。

在 \(T\ge VX^{.040}\) 的壳层，已扣部分有幂节省。一个足够的下一步是证明 \(\mathcal E_{\mathrm{sep}}=o(VH\mathcal B^2)\) 的上界，再对实际地址用 Cauchy–Schwarz。这说明只估计相差 \(V/2\) 的根配对不足以关闭这一二阶路线，那些配对已经落在可支付的近间距项内。本次归约仍发生在**近频带求和后的 \(h\) 空间**。近频补集及 #367 的全局界均未处理。

### 同窗原生对照

取 \(V=84808\)，半周期 \(s=42404\)。三个候选根都保留同一实际地址和同一组其余六条真读，均通过原跨组乘积窗。前两个根恰隔 \(s\)，两槽签名均为 \(-1\)。它们的真实伴侣倒数不同，故半周期差为
\[
-\frac1{29015566091}+\frac1{26796542959}
=\frac{2219023132}{777516863237185203269}.
\]
第三个根 \(673015388\) 的两个半周期邻点，在两条原生式上均没有 \([104001,171500]\) 内的素因子。因此，缺失配对在整个指定读素数范围成立，与如何选择伴侣无关。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,V=84808n,R=L+V,step=V/2n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,b)=>(a%b+b)%b,chi=p=>p%4n===1n?1n:-1n;
function inv(a,b){
  const m=b;let x=1n,y=0n;
  a=mod(a,b);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);
  return mod(x,m);
}
function prime(p){
  if(p<2n)return false;
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const F=(i,z)=>{
  const a=D*E[i]+w,b=C*E[i];
  return (a+b*z)/gcd(a,b);
};
const root=(i,p)=>mod(-(D*E[i]+w)*inv(C*E[i],p),p);
const lo=64n*R,hi=128n*L;
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Y<=R&&Z<Y&&Y-Z<100000n&&V<A[0][0]&&100000n<B[0][0]);
ck(2n**50n>X&&2n**40n>X);

function support(i,p,r){
  const e=E[i];
  return prime(p)&&prime(r)&&e<p&&p<r&&gcd(p*r,c*w)===1n&&
    (D*e+w)/c%W===p*r%W&&gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s;
}
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ck(prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck(support(i,p,r)&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    cof.push(f/p);
  }
  ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ck(row.slice(0,2).every(([a])=>row.slice(2).every(([b])=>lo<=a*b&&a*b<hi)));
}
const frozen=[A[0],A[3],...B].flat();
function item(p,q,r,u){
  ck(new Set([...frozen,p,q,r,u]).size===16);
  ck(support(1,p,r)&&support(2,q,u)&&gcd(p*q,m*n)===1n);
  ck(abs(p-B[1][0])>200n&&abs(q-B[2][0])>200n);
  for(const [i,l] of [[1,p],[2,q]])
    for(const j of [0,3])
      ck(abs(F(i,Z)-l*(F(j,Z)/A[j][0]))>l);
  const M=p*q;
  ck([M,p*A[3][0],q*A[0][0]].every(x=>lo<=x&&x<hi));
  ck(abs(F(1,Z)*q-F(2,Z)*p)>M);
  const a=root(1,p),b=root(2,q),U=a+p*mod((b-a)*inv(p,q),q);
  let h=mod(Z-U,M);
  if(2n*h>M)h-=M;
  ck(600000000n<h&&h<1200000000n&&4n*h<M);
  ck(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  return [h,chi(p*q),r*u];
}

const a=item(104399n,127921n,176699n,164209n);
const b=item(104231n,126461n,164771n,162629n);
const u=item(136403n,138517n,138647n,138637n);
ck(b[0]-a[0]===step&&a[0]%V<step&&u[0]%V>=step);
ck(a[1]===-1n&&b[1]===-1n&&u[1]===-1n);
const primes=[];
for(let p=104001n;p<=171500n;p++)if(prime(p))primes.push(p);
for(const h of [u[0]-step,u[0]+step])
  for(const i of [1,2])ck(primes.every(p=>F(i,Z-h)%p!==0n));

for(const row of [a,b,u])console.log(row.join(" "));
console.log([V,step,a[2]-b[2],a[2]*b[2]].join(" "));
console.log([u[0]-step,u[0]+step,0,0].join(" "));
```

前三行是根位移、两槽读签名及伴侣权分母。第四行是窗宽、半周期和配对权差的分子、分母。末行是未配对根的两个邻点及其候选数。

```text
607180377 -1 29015566091
607222781 -1 26796542959
673015388 -1 19221604139
84808 42404 2219023132 777516863237185203269
672972984 673057792 0 0
```