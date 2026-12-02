**宽比值余项可以重排成两个真实地址 Fourier 通道，且只留下频率 \(0\) 和 \(2/V\)。** 原硬窗、素性、签名、伴侣权与此前已支付的删项都能原样保留。这个重排也给出严格障碍：冻结真读素数后，实际地址往往已经是单点，\(2/V\) 通道与零频等模。逐元组做隔行差分无法给出节省。

### 同时按两个次根重排

令 \(I=(z_0,z_0+V]\)，实际地址是 \(z,z+k\)。在中间壳层
\[
T<|h|,|h'|\le 2T,\qquad T\ge2V,\qquad 2T\le M_-/4
\]
中，改用两个整数根坐标
\[
x=z-h,\qquad x'=z-h'.
\]
固定 \(k,x,x'\) 和完整素数、伴侣元组后，四条次根读门成为 \(F_i(x+\epsilon_i k)\) 与 \(F_i(x'+\epsilon_i k)\) 的实际整除条件。令 \(W(z)\) 为该元组在物理地址 \(z,z+k\) 上的原实权与硬门。**这里只对未支付余项置权**。八槽真素性、其余六条真读、四素数互异、小 \(\ell\)、大行列式及宽比值条件都保留。若某个已支付筛选依赖 \(z\)，也直接从 \(W(z)\) 中删去。元组的读签名记为 \(\sigma\)。 [实际提升和外层硬窗](https://github.com/Samsen879/a303656/pull/948/files)

定义真实窗 Fourier 和
\[
\widehat W(j)=\sum_{z\in I}W(z)e\!\left(j(z-z_0)/V\right).
\]
原非零行列式核为 \(K_m(h)\)，其中 \(m=pq\)。由上一轮的核近似，乘积 \(K_m(h)K_{m'}(h')\) 可替换为两条正弦除以 \(\pi^2(z_0-x)(z_0-x')\)。每项替换误差为 \(O((TM_-)^{-1}+V/T^3)\)。给定实际地址和根位移，每条原生式的大素因子数有界，故整个二阶和的误差为
\[
O_\epsilon\!\left(VH\mathcal B^2(\log X)^C
                \left[\frac{T}{M_-}+\frac VT\right]\right).
\]

替换后，在这个元组上先求真实 \(z\) 和，得到
\[
\frac{\sigma}{2\pi^2(z_0-x)(z_0-x')}
\Re\left[
e\!\left(\frac{x'-x}{V}\right)\widehat W(0)
-
e\!\left(\frac{2z_0-x-x'}V\right)\widehat W(2)
\right].
\tag{1}
\]
这是正弦乘积公式。第一项读取根差，第二项读取根和与真实物理地址的联合相位。这里的零频是**二阶乘积在物理地址轴上的零频**。此前删掉的单槽零频和 \(d=0\) 都没有加回来。

### 隔行差分的精确边界

若 \(4\mid V\)，在长度 \(V\) 的整数窗上循环平移 \(V/4\)，有精确恒等式
\[
\widehat W(2)=\frac12\sum_{z\in I}
 \bigl[W(z)-W(z+V/4)\bigr]e\!\left(2(z-z_0)/V\right).
\tag{2}
\]
这里 \(W\) 是原硬门下的值，循环平移只用于成立恒等式。

冻结原六条真读后，每个物理端至少留下两枚互异读素数。两枚素数的乘积超过 \(V\)，故其整除条件在物理窗内至多容许一个地址。两端都冻结时，\((z,z+k)\) 至多有一对。于是每个非空的固定元组都满足
\[
|\widehat W(2)|=|\widehat W(0)|,\qquad
\sum_{z\in I}|W(z)-W(z+V/4)|=2\sum_{z\in I}|W(z)|.
\]
所以逐元组对 (2) 取绝对值，无法从物理窗的宽度得到节省。直接交换物理 \(z\) 与次根 \(x'\) 也不保持原支持，因为 \(|z-x'|>T>V\)。

式 (1) 给出所缺的联合估计：**先保留每个真元组的两个通道及其相对负号，再跨元组、根对和实际 \(k\) 求和。** 逐元组丢弃第二通道没有依据。下面的两个宽比值原生项中，第二通道的实余弦因子均至少为 \(1/2\)，原签名一正一负。本次重排没有证明跨元组相消，也没有改变 #367 的全局界。

### 内联复验

代码重播一个真实物理窗，逐点枚举冻结六读的物理支持。两个次根均在大行列式区、旧比值窄窗之外，四素数互异且 \(\ell=1\)。最后用整数弧长检验第二通道的余弦下界。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,V=84808n,L=Z-1000n,R=L+V;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mod=(a,m)=>(a%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function center(a,m){const x=mod(a,m);return 2n*x>m?x-m:x}
function inv(a,m){
  let x=1n,y=0n,b=m;a=mod(a,m);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);
  return mod(x,m);
}
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;
const root=(i,p)=>mod(-forms[i][0]*inv(forms[i][1],p),p);
const lo=64n*R,hi=128n*L;
const g0=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g0*A[0][0]),n=F(0,Y)/(g0*B[0][0]);

function support(i,p,r){
  const e=E[i];
  return prime(p)&&prime(r)&&e<p&&p<r&&gcd(p*r,c*w)===1n&&
    (D*e+w)/c%W===p*r%W&&gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s;
}
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Y<=R&&0n<Y-Z&&Y-Z<100000n&&2n**50n>X&&2n**40n>X);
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
    for(const j of [0,3])ck(abs(F(i,Z)-l*(F(j,Z)/A[j][0]))>l);
  const M=p*q;
  ck([M,p*A[3][0],q*A[0][0]].every(x=>lo<=x&&x<hi));
  ck(abs(F(1,Z)*q-F(2,Z)*p)>M);
  const a=root(1,p),b=root(2,q),U=a+p*mod((b-a)*inv(p,q),q);
  const h=center(Z-U,M);
  ck(600000000n<h&&h<1200000000n&&4n*h<M);
  ck(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  return [h,chi(p*q)];
}
function actual(rows){
  const out=[];
  for(let z=L+1n;z<=R;z++)
    if(rows.every(([i,p])=>F(i,z)%p===0n))out.push(z);
  return out;
}
const left=actual([[0,A[0][0]],[3,A[3][0]]]);
const right=actual(B.map(([p],i)=>[i,p]));
ck(left.length===1&&left[0]===Z&&right.length===1&&right[0]===Y);
ck(V%4n===0n&&mod(2n*(V/4n),V)===V/2n);
console.log([Z,Y,V,2n*(Z-L)].join(" "));

const P=104399n,Q=127921n,[h,sign]=item(P,Q,176699n,164209n);
for(const [p,q,r,u] of [
  [104009n,129841n,172589n,148609n],
  [104009n,128939n,172589n,211811n]
]){
  const [hp,sig]=item(p,q,r,u);
  ck(hp-h>V&&new Set([P,Q,p,q]).size===4);
  const x=Z-h,xp=Z-hp;
  const a=F(1,x),b=F(2,x),ap=F(1,xp),bp=F(2,xp);
  const g1=gcd(a,ap),g2=gcd(b,bp),ell=g1*g2/gcd(g1,g2);
  ck(ell===1n&&gcd(a,bp)===1n&&gcd(b,ap)===1n);
  const den=abs(ap)/(g1*p)*(abs(b)/(g2*Q));
  const det=abs(a)/(g1*P)*(abs(bp)/(g2*q))-den;
  ck(abs(det)**100n>X**55n);
  const ratio=P*(den+det)*1000000n/(Q*den);
  ck(800000n<=ratio&&ratio<810000n);
  const arg=mod(2n*L-x-xp+2n*(Z-L),V);
  ck(x<L&&xp<L&&arg===mod(h+hp,V)&&6n*abs(center(arg,V))<V);
  console.log([hp,ell,det,ratio,arg,sign*sig].join(" "));
}
```

首行是唯一物理地址对、窗宽及物理 Fourier 指数。后两行是次根、\(\ell\)、余商行列式、比值乘 \(10^6\) 后取整、第二通道相位分子及原签名。

```text
204742197 204816885 84808 2000
1156051911 1 -1525851128622848453045730 801048 73968 -1
917663283 1 -718335790769449878718732 806652 80628 1
```