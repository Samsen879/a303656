**同时释放两条左读后，可以把两个 Fourier 通道合并为真实右地址上的一个系数。** 在固定右地址 \(y\) 的分支，整个 \(k\) 窗内的相位变化只产生 \(O(H/V)\) 的归一化误差。相对负号完整保留。这个归约也说明，若左读权在该段同号，单靠 \(k\) 的相位平均无法取得节省。下面有两个不同的真实左地址，原硬门和精确 Dirichlet 核均通过。

### 释放两条左读的联合归约

选上一轮两条次根读都在左侧的分支。固定右侧真读元组，因此实际右地址 \(y\) 固定。固定两组次根 \(x,x'\) 及其读素数和伴侣，再**同时释放**左侧剩下的两条真读及其伴侣。令 \(W_y(z)\) 为这两条左读在原地址 \(z=y-k\) 上的实际带符号权和。每项仍检查真素性、实际整除、窗端点、双锚单点、原伴侣及所有余项硬门。因为选择的次根读都在左侧，\(x,x'\) 的四条整除式在释放 \(k\) 时保持原样。 [实际提升与外层窗口](https://github.com/Samsen879/a303656/pull/948/files)

写
\[
M_y=\sum_zW_y(z),\qquad
\|W_y\|_1=\sum_z|W_y(z)|,\qquad
e(u)=e^{2\pi i u}.
\]
利用实际约束 \(0<k<H\)，有
\[
\widehat W_y(2)
=e\!\left(\frac{2(y-z_0)}V\right)
 \sum_{0<k<H}W_y(y-k)e(-2k/V)
=e\!\left(\frac{2(y-z_0)}V\right)M_y
 +O\!\left(\frac HV\|W_y\|_1\right).
\tag{1}
\]
这个误差允许 \(W_y\) 变号，也允许各项的原伴侣和硬门随 \(k\) 变化。代入上一轮的两个通道后，其共同分子变为
\[
\begin{aligned}
&\Re\!\left[
e\!\left(\frac{x'-x}V\right)M_y
-e\!\left(\frac{2z_0-x-x'}V\right)\widehat W_y(2)
\right]\\
&\quad=
2\sin\!\left(\frac{2\pi(y-x)}V\right)
 \sin\!\left(\frac{2\pi(y-x')}V\right)M_y
+O\!\left(\frac HV\|W_y\|_1\right).
\end{aligned}
\tag{2}
\]
因此可以把这一整个分支改写成对 \(y,x,x'\) 的真实有符号质量和。分母仍是上一轮的 \(2\pi^2(z_0-x)(z_0-x')\)。在壳层内它的绝对值 \(\asymp T^2\)，而使用原生仿射值的大素因子计数，全部 \(\ell^1\) 权预算为 \(O_\epsilon(VHT^2\mathcal B^2(\log X)^C)\)。故这次通道合并的总误差为
\[
O_\epsilon\!\left(VH\mathcal B^2(\log X)^C H/V\right).
\]
在原盒内，\(H/V\ll X^{-.4456}\)。这是新增的合并误差，上一轮核替换本身的误差另计。 [#945 的指数范围](https://github.com/Samsen879/a303656/pull/945/files)

### 相位平均的严格边界

若一段内的 \(W_y(z)\) 同号，将 \(k\) 相位转到弧的中点即可得到
\[
|\widehat W_y(2)|\ge \cos(2\pi H/V)\,\|W_y\|_1
\qquad (H<V/4).
\tag{3}
\]
这条下界允许多个实际左地址，且使用它们各自的原权。若权有正有负，(1) 说明 \(2/V\) 通道的节省主要取决于真实带签名质量 \(M_y\) 的节省。下一步所需的是跨释放后的左读和右侧元组的带符号估计。此次得到的是两通道合并和相位路线的边界，#367 的全局界未改变。

### 内联复验

固定同一个真实右地址与同两组次根，下面得到两个不同左地址。每个左地址都有自己的两条真左读和真实伴侣，其双锚硬窗各只有一个点。两项都在大行列式与宽比值支撑内。代码用整数相位验证两枚精确 Dirichlet 核均为正，故两项完整签名同为负。有限参数有 \(12H<V\)，所以这两个真项的 \(2/V\) 相位和至少保留 \(\sqrt3/2\) 的绝对权。这个下界对两项各自真实、不同的伴侣倒数权成立。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=30000n;
const Y=204816885n,R=Y+1000n,V=400000n,L=R-V,T=600000000n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
const parts=[
  [[104399n,176699n],[127921n,164209n]],
  [[104009n,172589n],[129841n,148609n]]
];
const x=204742197n-607180377n,xp=204742197n-1156051911n;
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mod=(a,m)=>(a%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function prime(p){
  if(p<2n)return false;
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;

function checkRow(row,z,anchorProduct){
  for(const [i,[p,r]] of row.entries()){
    const e=E[i];
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&F(i,z)!==0n);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t)&&gate(4n*c*p*r+s));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
    if(i>0)ck(gcd(p,anchorProduct)===1n);
    for(let j=0;j<i;j++){
      const q=row[j][0];
      ck(gcd(F(i,z),F(j,z))===1n&&abs(F(i,z)*q-F(j,z)*p)>p*q);
    }
  }
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
}
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(2n**50n>X&&2n**40n>X&&2n**80n>X&&12n*H<V&&L<Y&&Y<=R);
const ks=[];
for(const [z,p,r,q,u] of [
  [204805393n,150827n,181499n,144779n,154823n],
  [204788211n,157189n,184837n,160877n,165041n]
]){
  const k=Y-z,g=gcd(F(0,z),k),p0=B[0][0],m=F(0,z)/(g*p),n=F(0,Y)/(g*p0);
  ck(L<z&&z<Y&&0n<k&&k<H&&H<p0&&g===1n);
  ck(F(0,z)%p===0n&&F(3,z)%q===0n&&gcd(m*p,n*p0)===1n);
  ck(B.every(([l],i)=>F(i,Y)%l===0n));
  let count=0;
  for(let zz=L+1n+mod(z-L-1n,p);zz<=R;zz+=p){
    const j=mod(Y-zz,p0);
    if(0n<j&&j<H&&zz+j<=R)count++;
  }
  ck(count===1&&chi(p*q)===1n);
  for(const [j,part] of parts.entries()){
    const row=[[p,r],...part,[q,u]];
    ck(new Set([row,B].flat(2)).size===16);
    ck(row.every(([l],i)=>abs(l-B[i][0])>200n));
    checkRow(row,z,m*n);
    checkRow(B,Y,m*n);
    const a=j?xp:x,[l,b]=part.map(([p])=>p),h=z-a,M=l*b;
    ck(F(1,a)%l===0n&&F(2,a)%b===0n&&T<h&&h<2n*T&&4n*h<M);
    // This integer arc certifies sin((2 floor(M/V)+1) pi h/M) > sin(pi h/M).
    const ph=mod((2n*(M/V)+1n)*h,2n*M);
    ck(h<ph&&ph<M-h);
  }
  const [p1,q1]=parts[0].map(([l])=>l),[p2,q2]=parts[1].map(([l])=>l);
  ck(new Set([p1,q1,p2,q2]).size===4&&abs(x-xp)>V);
  const a=F(1,x),b=F(2,x),ap=F(1,xp),bp=F(2,xp);
  ck([gcd(a,ap),gcd(b,bp),gcd(a,bp),gcd(b,ap)].every(g=>g===1n));
  const U=abs(a)/p1*(abs(bp)/q2),U1=abs(ap)/p2*(abs(b)/q1);
  ck(abs(U-U1)**100n>X**55n);
  const ratio=p1*U*1000000n/(q1*U1);
  ck(800000n<=ratio&&ratio<810000n);
  const sig=chi(p1*q1*p2*q2);
  ck(sig===-1n&&mod(2n*(z-L),V)===mod(2n*(Y-L)-2n*k,V));
  console.log([z,k,count,p,q,ratio,mod(2n*(z-L),V),sig,r*u].join(" "));
  ks.push(k);
}
ck(12n*abs(ks[0]-ks[1])<V);
ck([x,xp].every(a=>0n<(Y-a)%V&&(Y-a)%V<V/2n));
console.log([V,H,mod(2n*(Y-L),V),2n*abs(ks[0]-ks[1])].join(" "));
```

前两行依次为左地址、实际 \(k\)、双锚候选数、两枚释放的左读素数、归一化比值乘 \(10^6\) 后取整、\(2/V\) 相位分子、原项签名及释放两槽的伴侣分母积。末行为 \(V,H\)、右地址相位分子和两个左相位的间距分子。

```text
204805393 11492 1 150827 144779 801048 375016 -1 28100219677
204788211 28674 1 157189 160877 801048 340652 -1 30505683317
400000 30000 398000 34364
```