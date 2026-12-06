**纯高频乘积中，约分后比例较小的近分式可以绝对扣除。** 取实际窗宽 \(V\) 的近频条件 \(\|a/p-b/q\|\le 1/V\)，并要求约分后的两个分子均不超过 \(X^{.090}\)。在原 #945 指数盒内，这一块的原权绝对总量为
\[
O\!\left(VH\mathcal B X^{-.007}\right),
\qquad \mathcal B=\prod_i B(e_i)^2.
\]
这个结果保留真实伴侣、原地址、硬门和签名。约分分子较大的近频仍然存在，下面给出一组真实共址、相位完全一致的对照。

### 近分式的整数计数

固定原外层 \(D,e_i\)、实际 \((Z,Z+k)\) 和其余六条真读。所选两槽的频率取居中代表元。若 \(\lambda P_{\max}<V\)，同号的两个非零频率既无法合到零附近，也无法绕到整数附近。因此近频可写为 \(a/p-b/q\) 及其共轭，其中 \(a,b>0\)，并满足
\[
\left|\frac ap-\frac bq\right|\le\frac{\lambda}{V},
\qquad a=hu,\quad b=hv,\quad (u,v)=1.
\]
这里 \(h\) 是频率分子的公因子。保留 \(a,b>\lfloor X^{.090}\rfloor\) 的纯高频条件。待扣除块再加上 \(\max(u,v)\le R_0\)。

在倍宽盒 \(p\asymp P,\ q\asymp Q\) 内，
\[
0<|uq-vp|\ll \frac{\lambda PQ}{Vh}.
\]
零值由 \(p,q\) 互异及 \(0<a<p/2,\ 0<b<q/2\) 排除。固定 \(u,v\) 和非零行列式 \(\delta=uq-vp\) 后，整数解沿 \((p,q)=(p_0,q_0)+j(u,v)\) 排列。盒内解数至多
\[
O\!\left(1+\frac{\max(P,Q)}{\max(u,v)}\right).
\]
在 \(\max(u,v)=r\) 上至多有 \(2r\) 对。对非零行列式、\(h\) 和 \(r\le R_0\) 求和，再乘原 Fourier 系数绝对值 \(1/(pq)\)，得到
\[
\ll \frac{\lambda R_0\max(P,Q)}{V}\log X
\qquad (R_0\le P_{\max}).
\tag{1}
\]
这一步数的是实际素数对的整数上界，原相位与签名可原样保留在被估计的和里。每个地址上其余六条真读的候选大素因子数有界，真实伴侣倒数和及倍宽盒数只增加对数因子。因此整个块的归一化成本为
\[
(\log X)^{O(1)}\frac{\lambda R_0P_{\max}}V.
\]
对 \(\lambda=1,\ R_0=X^{.090}\)，指数为 \(.090+.4282-.5256=-.0074\)，吸收对数即得所报节省。同法适用于 \(\lambda R_0\le X^{.0974-\eta}\) 的任意固定 \(\eta>0\)。两槽读取同一地址或分别读取 \(Z,Z+k\) 都可以，跨地址位移相位始终保留。 [#945 的原指数盒](https://github.com/Samsen879/a303656/pull/945/files) [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files)

### 余下的近频与同号审计

真实同端读素数 \(p=118369,\ q=133633\) 有
\[
4459q-5034p=1.
\]
因此原硬窗内存在两个分子都远超截断、约分比例也远超 \(R_0\) 的近频。还可系统构造这类频率。对 \(0<d<\min(p,q)/2\)，取居中的 \(a\equiv4459d\bmod p\)，再令 \(b=(aq-d)/p\)。这给出唯一居中的频率对且 \(aq-bp=d\)。若 \(d\in[D_0/2,D_0]\) 是素数，\((a,b)\) 的公因子只能为 \(1\) 或 \(d\)。后一种情形要求存在分子均至多 \(\max(p,q)/D_0\) 的 Bezout 解。若这个小解不存在，区间内的每枚行列式素数都给出互素分子。两个分子各自随 \(d\) 单射，所以低频截断至多排除 \(O(K)\) 个。

在下方真八读地址上，取 \(D_0=50000\)，得到 **2371 个互素的纯高频对**，最小约分尺度为 \(42\)，均超过有限截断 \(R_0=12\)。两槽在这个字面地址上都真命中，故这些频率的相位因子全为 \(1\)，原签名相同。这是逐地址相消的反控。跨地址和素数对的总签名仍未估计。

上一轮零频的同号条件也成立。若 \(4\mid W\)、\(pr\equiv a_0\bmod W\) 且两素数均为单位，则
\[
\chi_4(p)\chi_4(r)=\chi_4(a_0).
\]
原线路若明确要求 \(p,r\) 同号，非空类必须满足 \(a_0\equiv1\bmod4\)。下面的八个实际乘积类全部满足这一要求。该检查不涉及 #367 的全局估计。

### 内联复验

代码核对原目标、伴侣和八条真读，随后测试同端与跨端的近频、窗宽边界以及大约分比例反控。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,K=12n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n,V=R-L;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(x,m)=>(x%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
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
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(K**100n<=X**9n&&X**9n<(K+1n)**100n&&2n**50n>X&&2n**40n>X);
ck(V<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
ck(new Set([A,B].flat(2)).size===16);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z),cls=(D*e+w)/c%W;
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ck((D*e+w)%(11n*c)===0n&&good(4n*D*e+t)&&good(4n*c*p*r+s));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck(p*r%W===cls&&cls%4n===1n&&chi(p)===chi(r));
    ck(8n*c*p*r>2n*X-s&&abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
}

const p0=A[1][0],q0=A[2][0];
for(const [p,q,z,y,u,v,h,hit] of [
  [p0,q0,Z,Z,1n,1n,13n,true],
  [p0,q0,Z,Z,1n,1n,14n,false],
  [p0,q0,Z,Z,8n,9n,2n,true],
  [p0,B[2][0],Z,Y,4n,5n,4n,true]
]){
  const a=h*u,b=h*v,d=a*q-b*p,r=z%p,t=y%q;
  ck(gcd(u,v)===1n&&u<=K&&v<=K&&a>K&&b>K&&2n*a<p&&2n*b<q);
  ck((V*abs(d)<=p*q)===hit);
  const phase=a*q*(z-r)-b*p*(y-t);
  ck(phase===d*z-b*p*(y-z)-a*q*r+b*p*t&&mod(phase,p*q)===0n);
  console.log([a,b,d,Number(hit)].join(" "));
}

ck(4459n*q0-5034n*p0===1n&&50000n*V<p0*q0&&100000n<p0);
let count=0,high=0,best=p0;
for(let d=25000n;d<=50000n;d++)if(prime(d)){
  count++;
  let a=mod(4459n*d,p0);
  if(2n*a>p0)a-=p0;
  const b=(a*q0-d)/p0;
  ck(a*q0-b*p0===d&&2n*abs(a)<p0&&2n*abs(b)<q0);
  if(abs(a)<=K||abs(b)<=K)continue;
  ck(gcd(abs(a),abs(b))===1n);
  const r=abs(a)>abs(b)?abs(a):abs(b);
  if(r<best)best=r;
  high++;
}
const sig=[A,B].flat().reduce((a,[p])=>a*chi(p),1n);
console.log([V,sig,count,high,best].join(" "));
```

前四行是 \(a,b,aq-bp\) 和近频门。末行是窗宽、原签名、素数行列式数、互素纯高频数及最小约分尺度。

```text
13 13 198432 1
14 14 213696 0
16 18 7486 1
16 20 -11716 1
76688 -1 2371 2371 42
```