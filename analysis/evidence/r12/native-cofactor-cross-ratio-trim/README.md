**大余商行列式余项中，可以扣除一族事先指定的比值窄窗。** 原盒内，若每个首根至多指定 \(X^{.100}\) 个比值区间、总长度至多 \(X^{-.320}\)，这一族的原二阶权绝对总量为
\[
O_\varepsilon\!\left(VH\mathcal B^2 X^{-.0292+\varepsilon}\right).
\]
区间可以随真实 \(z,k\)、首根及首对读素数移动。证明同时使用四条原生仿射式，且适用于余商交比远离 \(1\) 的大行列式区。

### 四条原生式给出的交比

沿用小 \(\ell\)、四读素数互异、\(|h'-h|>V\) 的支撑。令
\[
L_i(h)=B_i(c_i-h),\qquad c_i=z+\epsilon_i k+A_i/B_i.
\]
取原中间壳层 \(T<|h|,|h'|\le2T\)、\(4T<P_{\min}^2\)，并保留上一轮的尺度条件 \(|L_i(h)|,|L_i(h')|\asymp B_iT\)。设 \(A_* \ge |c_1-c_2|\)。原生系数满足
\[
A_i/B_i=(\rho+w/e_i)/C.
\]
因此在原正肩部分支，同端可取 \(A_*=1\)，跨端可取 \(A_*=H+1\)。两者均为 \(o(T)\)，所以每个根上的两条仿射值同号。 [原生提升和真实窗口](https://github.com/Samsen879/a303656/pull/948/files)

设首、次读素数对为 \((p,q),(p',q')\)，四个约化余商仍为 \(\alpha,\beta,\alpha',\beta'\)。定义
\[
\mathfrak r=\frac p q\,\frac{\alpha\beta'}{\beta\alpha'}.
\]
两个动态公因子在交比中精确消掉，给出
\[
\boxed{\displaystyle
\mathfrak r
=\frac{p'}{q'}
\left(1+\frac{(c_1-c_2)(h-h')}
              {(c_2-h)(c_1-h')}\right).
}
\tag{1}
\]
从而
\[
\left|\mathfrak r-\frac{p'}{q'}\right|
 \ll \Gamma\,\frac{A_*}{T},
\qquad \Gamma=P_{\max}/P_{\min}.
\tag{2}
\]
这里保留了实际的 \(h,h'\) 和 \(k\)。公式既没有冻结次根，也没有把两槽分别平均。

### 可扣除的比值窗

在读取次根及其次读素数前，允许为每个真实首地址和首读选择至多 \(J\) 个 \(\mathfrak r\) 区间，总长度为 \(L_0\)。由 (2)，次素数比 \(p'/q'\) 只能落入扩张后的区间，总长度
\[
O\!\left(L_0+J\Gamma A_*/T\right).
\]
不同的约分素数比相隔至少 \(P_{\max}^{-2}\)。每个比值唯一确定有序素数对，其两个真读同余又使 \(h'\) 位于一个模 \(p'q'\) 的类。由于整个壳层直径至多 \(4T<p'q'\)，每个素数对最多给出一个 \(h'\)。因此每个首根的次根候选数至多
\[
O\!\left(J+P_{\max}^2(L_0+J\Gamma A_*/T)\right).
\]
首根有 \(O(T)\) 个，每根的实际读素因子选择有界，伴侣倒数和只增加对数因子。乘两份原核的 \(O(T^{-1})\) 界后，原二阶和的归一化代价为
\[
(\log X)^{O(1)}
\left[\frac JT+\frac{P_{\max}^2 L_0}{T}
                 +\frac{P_{\max}^2J\Gamma A_*}{T^2}\right].
\tag{3}
\]
整个计数覆盖带原签名和原核的项，真实目标、伴侣、Vaughan 权及其余硬门仍照原式检验。

在 \(T\gg X^{.5656}\)、\(P_{\max}\le X^{.4282}\)、\(\Gamma\le X^{.0004}\)、\(H\le X^{.080}\) 时，取 \(J\le X^{.100}\)、\(L_0\le X^{-.320}\)，(3) 的三个指数分别为 \(-.4656,-.0292,-.0944\)。同端的第三项还可用 \(A_*=1\)。例如，区间可围绕 \((p/q)\cdot4/5\) 放置，所涉及的余商交比远离 \(1\)，直接处在大行列式余项中。宽比值余区仍需带符号分散估计，#367 的全局界未改变。 [#945 的原指数盒](https://github.com/Samsen879/a303656/pull/945/files)

### 内联复验

两个原生项使用同一首根、同一实际 \(z,k\)、同一硬窗及 \((g_1,g_2,\ell)=(17,1,17)\)。它们都在已付小行列式范围之外。代码用整数验证 (1)，并核对两个宽 \(10^{-6}\) 的比值窗。两项均在半周期前半段，原读签名分别为负、正。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,V=84808n,L=Z-1000n,R=L+V,T=600000000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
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
  ck(T<h&&h<2n*T&&4n*h<M);
  ck(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  return [h,chi(p*q)];
}

const P=104399n,Q=127921n,[h,sign]=item(P,Q,176699n,164209n);
const [[A1,B1],[A2,B2]]=forms.slice(1,3),theta=A1*B2-A2*B1;
const bins=[822831n,817824n],scale=1000000n;
ck(4n*T<104001n**2n&&abs(theta)<B1*B2);
ck(2n**25n*X**8n<scale**25n);

for(const [j,[p,q,r,u]] of [
  [104033n,126433n,145637n,133873n],
  [104033n,127207n,145637n,204487n]
].entries()){
  const [hp,sig]=item(p,q,r,u),delta=hp-h;
  ck(delta>V&&delta<T&&new Set([P,Q,p,q]).size===4);
  ck([h,hp].every(x=>0n<x%V&&x%V<V/2n));
  const a=F(1,Z-h),b=F(2,Z-h),ap=F(1,Z-hp),bp=F(2,Z-hp);
  ck([a,ap].every(x=>x<0n&&2n*abs(x)>B1*T));
  ck([b,bp].every(x=>x<0n&&2n*abs(x)>B2*T));
  const g1=gcd(a,ap),g2=gcd(b,bp);
  ck(g1===17n&&g2===1n&&delta%17n===0n);
  const U=abs(a)/(g1*P)*(abs(bp)/(g2*q));
  const U1=abs(ap)/(g1*p)*(abs(b)/(g2*Q));
  const num=P*U,den=Q*U1;
  ck(abs(U-U1)**100n>X**55n);
  ck((num*q-den*p)*b*ap===den*p*theta*(h-hp));
  ck(T*abs(num*q-den*p)<4n*den*q);
  const bin=bins.findIndex(k=>k*den<=scale*num&&scale*num<(k+1n)*den);
  ck(bin===j&&p*scale/q===bins[j]);
  console.log([hp,g1,g2,U-U1,num*scale/den,p*scale/q,bin,sign*sig].join(" "));
}
```

各列为次根、两个 \(g_i\)、余商行列式、\(\lfloor10^6\mathfrak r\rfloor\)、\(\lfloor10^6p'/q'\rfloor\)、比值窗编号及原四读签名。

```text
801034046 17 1 25041806147742622790022 822831 822831 0 -1
884156413 17 1 7243958663542949149800 817824 817824 1 1
```