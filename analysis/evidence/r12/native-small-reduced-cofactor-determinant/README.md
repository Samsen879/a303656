**小 \(\ell\)、四素数互异的分离二阶项中，可以扣除约化余商行列式 \(|D_c|\le X^{.550}\) 的部分。** 在下述正肩部子域，代价为 \(O_\varepsilon(VH\mathcal B^2X^{-.0152+\varepsilon})\)。关键计数是整数直线上的约数配平：同根两个余商的公因子越大，每条直线上的候选越多，但可取的非零行列式值按同一因子减少。

### 约化余商的直线计数

固定原外层 \(D,e_i\) 和真实地址 \((z,z+k)\)。记两槽在位移 \(h\) 上的原生本原式为
\[
L_i(h)=A_i+B_i(z+\epsilon_i k-h),\qquad i=1,2.
\]
只考虑已保留的 \(\ell\) 小、四素数互异、\(|h'-h|>V\) 的项。取 \(T<|h|,|h'|\le 2T\)，并限制到
\[
|L_i(h)|,\ |L_i(h')|\asymp B_iT,\qquad
\Theta(k)=B_1A_2-B_2A_1+(\epsilon_2-\epsilon_1)B_1B_2k\ne0.
\tag{1}
\]
估计保留原硬窗、原伴侣、Vaughan 权和核符号。平移只用于读取候选根，外层目标继续用原 \(D\) 检验。 [原生提升与真实窗](https://github.com/Samsen879/a303656/pull/948/files)

设四枚实际读素数依次为 \(p,q,p',q'\)，并用真正的 \(g_i=(L_i(h),L_i(h'))\) 定义
\[
\alpha=\frac{|L_1(h)|}{g_1p},\quad
\beta=\frac{|L_2(h)|}{g_2q},\quad
\alpha'=\frac{|L_1(h')|}{g_1p'},\quad
\beta'=\frac{|L_2(h')|}{g_2q'},\qquad
D_c=\alpha\beta'-\beta\alpha'.
\]
固定 \(h,p,q\) 后，\(g_1,g_2\) 分别是两个字面整数的因子，总选法为 \(X^{o(1)}\)。固定这一组后，令 \(d=(\alpha,\beta)\)、\(\Gamma=P_{\max}/P_{\min}\)。条件 (1) 给出 \(\alpha'\ll\Gamma\alpha,\ \beta'\ll\Gamma\beta\)。

对每个非零 \(D_c\)，整数解沿步长 \((\alpha/d,\beta/d)\) 排列，因此每条直线最多有 \(O(\Gamma d)\) 对候选。另一方面，\(d\mid D_c\)，所以 \(0<|D_c|\le D_0\) 内只有 \(O(D_0/d)\) 条可用直线。**合计只有 \(O(\Gamma D_0)\) 对候选余商，不损失 \(d\)。**

零行列式也可支付。因为 \((\alpha,\alpha')=(\beta,\beta')=1\)，\(D_c=0\) 强制 \(\alpha=\beta,\ \alpha'=\beta'\)。于是 \(\alpha'\) 整除同根两个原生值，从而整除非零的 \(\Theta(k)\)。这只给出 \(X^{o(1)}\) 种可能。

### 从候选余商恢复真实根

给定 \(\alpha',\beta'\) 后，必须同时满足
\[
g_1\alpha'\mid L_1(h'),\qquad g_2\beta'\mid L_2(h').
\tag{2}
\]
每个模数均与相应本原斜率互素。仅用较大斜率的一条式，(2) 就把 \(h'\) 限制到一个类，壳层内至多有 \(O(1+P_{\max}/\max(B_1,B_2))\) 个候选。每个候选再恢复 \(p',q'\) 并检验真素性和原门。因此，**不作任何额外公因子剥离**时，原二阶和在 \(|D_c|\le D_0\) 上的绝对值至多为
\[
O_\varepsilon\!\left(
 VH\mathcal B^2 X^\varepsilon
 \frac{\Gamma(D_0+1)}T
 \left(1+\frac{P_{\max}}{\max(B_1,B_2)}\right)\right).
\tag{3}
\]
这里每个地址有 \(O(T)\) 种首根，首根上的实际大素因子数有界，两个核权各为 \(O(T^{-1})\)。固定对数因子已并入 \(X^\varepsilon\)。

进一步，若同一根 \(h'\) 的两个原生值公因子超过 \(X^{.440}\)，该公因子必须整除固定的 \(\Theta(k)\)。逐因子计数即以归一化成本 \(O_\varepsilon(X^\varepsilon(X^{-.440}+T^{-1}))\) 扣除这些根。在余下支撑，(2) 的合并模数至少为
\[
\frac{B_1B_2T^2}{O(P_{\max}^2 X^{.440})}.
\]
在原盒 \(B_i\ge e_i\gg X^{.3748}\)、\(P_{\max}\le X^{.4282}\)、\(T\gg X^{.5656}\) 下，它比 \(T\) 大至少 \(X^{.0188}\) 倍。每对候选余商因此至多恢复一个 \(h'\)。用 \(1\) 替代 (3) 中最后的括号，取 \(\Gamma\le X^{.0004}\)、\(D_0=X^{.550}\)，得到 \(.550+.0004-.5656=-.0152\)。 [#945 的原指数盒](https://github.com/Samsen879/a303656/pull/945/files)

这支付了一个新的行列式子域。大行列式区及 (1) 之外的根仍待估计，#367 的全局结论没有变化。

### 内联复验

同一真实窗内，两组四读都满足 \((g_1,g_2,\ell)=(17,1,17)\)，四枚读素数互异，且同根 CRT 模数都超过壳层宽度。两组都在小行列式截断之外。其根均位于各自周期的前半，核的正弦权为正，故末列也给出带半周期核的二阶项符号。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,V=84808n,R=L+V;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=a=>a<0n?-a:a,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mod=(a,m)=>(a%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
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
const g0=gcd(F(0,Z),Y-Z);
const m=F(0,Z)/(g0*A[0][0]),n=F(0,Y)/(g0*B[0][0]);
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Y<=R&&V<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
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
    for(const j of [0,3])ck(abs(F(i,Z)-l*(F(j,Z)/A[j][0]))>l);
  const M=p*q;
  ck([M,p*A[3][0],q*A[0][0]].every(x=>lo<=x&&x<hi));
  ck(abs(F(1,Z)*q-F(2,Z)*p)>M);
  const a=root(1,p),b=root(2,q),U=a+p*mod((b-a)*inv(p,q),q);
  let h=mod(Z-U,M);
  if(2n*h>M)h-=M;
  ck(600000000n<h&&h<1200000000n&&4n*h<M);
  ck(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  return [h,chi(p*q)];
}

const P=104399n,Q=127921n,[h,sign]=item(P,Q,176699n,164209n);
for(const [p,q,r,u] of [
  [104033n,126433n,145637n,133873n],
  [104033n,127207n,145637n,204487n]
]){
  const [hp,sig]=item(p,q,r,u),delta=hp-h;
  ck(delta>V&&new Set([P,Q,p,q]).size===4);
  ck([h,hp].every(x=>0n<x%V&&x%V<V/2n));
  const a=F(1,Z-h),b=F(2,Z-h),ap=F(1,Z-hp),bp=F(2,Z-hp);
  const g1=gcd(a,ap),g2=gcd(b,bp);
  ck(g1===17n&&g2===1n&&delta%17n===0n);
  const a0=abs(a)/(g1*P),b0=abs(b)/(g2*Q);
  const a1=abs(ap)/(g1*p),b1=abs(bp)/(g2*q);
  ck(gcd(a0,a1)===1n&&gcd(b0,b1)===1n);
  const det=a0*b1-b0*a1,d=gcd(a0,b0);
  ck(det%d===0n&&a0*(b1+b0/d)-b0*(a1+a0/d)===det);
  const common=gcd(g1*a1,g2*b1),period=g1*g2*a1*b1/common;
  ck(period>1200000000n&&abs(det)>100000000n);
  console.log([h,hp,g1,g2,det,common,sign*sig].join(" "));
}
```

各列为 \(h,h',g_1,g_2,D_c\)、第二根的两个余商模数公因子及四读签名。

```text
607180377 801034046 17 1 25041806147742622790022 1 -1
607180377 884156413 17 1 7243958663542949149800 1 1
```