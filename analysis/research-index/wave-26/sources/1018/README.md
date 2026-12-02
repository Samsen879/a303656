**固定同一个原生指数作双锚后，单点和可以精确切换到两个互素余商。** 在下面指定的 #945 正肩部分支中，固定两个余商和约化位移后，候选地址的步长至少是硬窗宽度的 \(X^{.3388}\) 倍。锚素数的 \(\chi_4\) 签名也固定在该进程上。因此，固定余商后再对两枚素数作内层平均，这条路线既缺少地址长度，也缺少锚签名变化。仍需跨余商的带符号逆地址估计。

### 余商切换与可支付部分

固定外层真实 \(D\)、同一组四个实际 \(e_i\)，并在两地址都以 \(e=e_1\) 为锚。把 \(e(\rho+CZ)+w\) 除以固定内容，写成正的本原式
\[
F(Z)=A+BZ,\qquad (A,B)=1.
\]
原目标门仍读取 \(4De_i+t\)。设两个锚素数 \(p,q\) 互异，\(p,q>H\)，且实际硬窗内只有一个双锚候选 \((Z,k)\)。其余六个读命中和原权在这个点逐项检验。 [#945 的指数盒](https://github.com/Samsen879/a303656/pull/945/files) [#948 的内外层地址](https://github.com/Samsen879/a303656/pull/948/files)

有精确恒等式
\[
g=(F(Z),F(Z+k))=(F(Z),k).
\]
因为 \(g\le k<H\)，可唯一写成
\[
F(Z)=gmp,\qquad F(Z+k)=gnq,\qquad k=gj,\qquad
nq-mp=Bj,\qquad (mp,nq)=1.
\tag{1}
\]
这个 \(g\) 由原地址决定，与锚素因子的选择无关。对 \(1\le G<H\)，所有 \(g>G\) 的单点项可绝对支付。对每个整数 \(g>G\)，至多有 \(H/g\) 个可用位移，每个位移的 \(Z\) 落在一个模 \(g\) 的类。于是原权总量至多
\[
O\!\left(\mathcal W^2\left[\frac{VH}{G}+H\log(2H/G)\right]\right).
\tag{2}
\]
这里使用固定指数下每个非零原仿射值的大素因子数有界，\(\mathcal W^2\) 是每个读素数组的原权绝对总重上界。原单点、八素数互异、全远及其余硬门均可保留。取 \(G=X^\eta\)、\(0<\eta<.080\)，便给出这一跨地址大公因子部分的幂节省。

### 小公因子为什么需要跨余商平均

固定 \(g,j,m,n\)。由 (1) 得到两个同余
\[
p\equiv -Bj\,\overline m\pmod n,\qquad
p\equiv A\,\overline{gm}\pmod B.
\tag{3}
\]
两模互素，因为 \((F(Z),B)=(F(Z+k),B)=1\)。因此 \(p\) 位于一个模 \(Bn\) 的类，所恢复的整数
\[
Z=(gmp-A)/B,\qquad q=(mp+Bj)/n
\]
沿步长 \(gmn\) 移动。原两端硬窗截下的 \(p\) 区间长度至多 \(BV/(gm)\)。由此得到准确的进程长度比 \(V/(gmn)\)。

取明确的正肩部分支
\[
\rho,w>0,\quad Z,Z+k\gg V,\quad (e,w)=1,\quad
e\gg X^{.3748},\quad V\gg X^{.5256},\quad
p,q\ll X^{.4282},\quad H\le X^{.080}.
\]
固定内容 \((\rho e+w,Ce)\le C\)，故 \(B\ge e\) 且 \(F(Z),F(Z+k)\gg eV\)。即使保留全部 \(g<H\)，也有
\[
\frac{gmn}{V}
=\frac{F(Z)F(Z+k)}{gpqV}
\gg X^{\,2(.3748)+.5256-2(.4282)-.080}
=X^{.3388}.
\]
这一参数分支中，每个固定 \((g,j,m,n)\) 的原窗至多容纳一个候选。若再取实际的 \(4\mid B\) 分支，则两端 \(F\) 同为奇数且模 \(4\) 相等，故
\[
\chi_4(pq)=\chi_4(mn).
\]
因此锚签名在固定余商下精确锁定。

对 \(g\le G\) 所缺的估计，现在可以具体写成
\[
\left|
\sum_{g\le G}\ \sum_{1\le j<H/g}\
\sum_{(m,n)=1}\chi_4(m)\chi_4(n)\,
\mathbf1_{\rm switch}\,\mathcal R_6(p,q,Z,gj)
\right|=o(VH\mathcal W^2).
\]
\(\mathbf1_{\rm switch}\) 按 (3) 恢复候选，验证 \(p,q\) 真素、\((mp,nq)=1\)、原两端窗口及双锚单点条件。\(\mathcal R_6\) 在恢复的同一个地址对上读取六条实际整除、六个读符号、原伴侣和 Vaughan 权，以及其余硬门。适用的分散工具必须让 \(m,n\) 同时移动，并控制逆元 \(-Bj\bar m\bmod n\) 与这些六读门的相关。固定余商的内层估计无法提供这一步。当前证明了 (2) 和上述进程长度障碍，小公因子签名项仍未估出。

### 内联复验

以下两组使用同一个外层目标、同一硬窗、同一左锚。两组的双锚都是真命中且各有唯一地址。更换右锚后，新的实际位移为 \(74765\)，其余六读只过三条，原乘积归零。

```javascript
const X=10n**12n,s=3n**3n+5n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,d=1399n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
const L=204741197n,R=204817885n,H=75000n,V=R-L;
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
const prod=x=>x.reduce((a,b)=>a*b,1n),abs=x=>x<0n?-x:x;
function ck(x){if(!x)throw Error("check")}
function inv(a,m){
  let b=m,x=1n,y=0n;a=mod(a,m);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);return mod(x,m);
}
function prime(n){
  if(n<2n)return false;
  for(let j=2n;j*j<=n;j++)if(n%j===0n)return false;
  return true;
}
const chi=n=>n%4n===1n?1n:-1n;
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(l=>(n-l)%16n===4n&&gcd(n-l,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;
function support(row){
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
  for(const [i,[p,r]] of row.entries()){
    const e=E[i];
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
    ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
    ck(mod((D*e+w)/c-p*r,W)===0n&&p%4n===r%4n);
    ck(gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s);
  }
}
ck(D===(20n**2n+43n**2n)*d&&gcd(D,w)===1n&&gcd(E[0],w)===1n);
support(A);
for(const [row,expected] of [[B,8],[[[114041n,148913n],...B.slice(1)],5]]){
  support(row);
  ck(new Set([A,row].flat(2)).size===16);
  ck(A.every(([p],i)=>abs(p-row[i][0])>200n));
  const p=A[0][0],q=row[0][0],[a,b]=forms[0];
  const rp=mod(-a*inv(b,p),p),rq=mod(-a*inv(b,q),q),pts=[];
  for(let Z=L+1n+mod(rp-L-1n,p);Z<=R;Z+=p){
    const k=mod(rq-Z,q);
    ck(H<p&&H<q);
    if(k>0n&&k<H&&Z+k<=R)pts.push([Z,k]);
  }
  ck(pts.length===1);
  const [[Z,k]]=pts,Y=Z+k;
  const g=gcd(F(0,Z),k),m=F(0,Z)/(g*p),n=F(0,Y)/(g*q),j=k/g;
  ck(gcd(F(0,Z),F(0,Y))===g&&gcd(m*p,n*q)===1n&&n*q-m*p===b*j);
  ck((g*m*p-a)/b===Z&&g*m*n>V&&gcd(g*m*n,b)===1n);
  ck(mod(p+b*j*inv(m,n),n)===0n&&mod(g*m*p-a,b)===0n);
  ck(b%4n===0n&&a%2n===1n&&chi(p*q)===chi(m*n));
  let hits=0;
  for(const [rs,z] of [[A,Z],[row,Y]]){
    const cof=rs.map(([p],i)=>{const f=F(i,z);hits+=Number(f%p===0n);return f/p});
    if(expected===8)for(let i=0;i<4;i++)for(let h=i+1;h<4;h++)
      ck(gcd(cof[i],cof[h])===1n&&abs(cof[i]-cof[h])>2n);
  }
  ck(hits===expected);
  const sign=hits===8?chi(prod([A,row].flat().map(([p])=>p))):0n;
  console.log([Z,k,hits,sign,g,m,n,g*m*n].join(" "));
}
```

实测各列为 \(Z,k\)、八槽命中数、真实带符号乘积、\(g,m,n,gmn\)。

```text
204742197 74688 8 -1 1 2322885272047 2170439841067 5041682740678565737754149
204742197 74765 5 0 1 2322885272047 2233018228963 5187045156270628389697261
```