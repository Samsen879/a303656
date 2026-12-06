**小 \(g\) 单点和中，六个旁读素数与任一锚余商不互素的项，可以统一扣除。** 在原正肩部分支，这部分原权绝对总量为 \(O(VH\mathcal W^2X^{-.4278})\)。扣除后，六条真读门可以合并成一个单位类 CRT 条件。剩下的估计仍需要对真实逆地址作带符号平均，尚无对 #367 的改进。

### 六读非单位项的统一节省

固定四个原生指数 \(e_0,\ldots,e_3\)、外层真实 \(D\) 与低模相位。内层地址为 \(D'(z)=\rho+Cz\)，原目标仍用 \(4De_i+t\) 检验。把各原生式除以固定内容，记为 \(F_i(z)=A_i+B_i z\)，并写 \(F_0(z)=A+Bz\)。在两端 \(Z,Y=Z+k\) 都取第零轴为锚，沿用准确切换
\[
F_0(Z)=gmp,\qquad F_0(Y)=gnq,\qquad k=gj,\qquad nq-mp=Bj.
\]
只计 \(g\le G\)、八素数互异、双锚硬窗只有一个点的原项。设 \(H<P_{\min}\)，读素数均至少为 \(P_{\min}\ge X^\epsilon\)，大于所有四个 \(e_i\)，且与 \(Cw\) 互素。假设窗内仿射值非零，所有输入及仿射值为 \(X^{O(1)}\)。令 \(\mathcal W^2\) 上界固定读素数组的原伴侣和 Vaughan 权绝对总重。 [原生提升地址和实际目标窗](https://github.com/Samsen879/a303656/pull/948/files)

若第 \(i>0\) 轴的旁读素数 \(\ell\) 在 \(Z+\tau k\) 真命中，\(\tau\in\{0,1\}\)，它不能同时整除同端 \(F_0\)。两条未约化式消去 \(D'\) 会给出 \(\ell\mid w(e_i-e_0)\)，与素数范围冲突。若 \(\ell\mid mn\)，它因此必整除**对侧** \(F_0\)。再消去两端的 \(D'\)，得到
\[
\ell\mid (2\tau-1)Ce_0e_i k+w(e_0-e_i).
\tag{1}
\]

对固定 \(i,\tau,k\)，若右端非零，它只有 \(O_\epsilon(1)\) 枚合格大素因子。每枚 \(\ell\) 把 \(Z\) 锁进一个模 \(\ell\) 的类，在原交窗内至多有 \(V/\ell+1\) 个点。固定点后，其余七枚读素数各从一个字面上的非零仿射值取大素因子，补全数有界。六条旁读合计给出
\[
O_\epsilon\!\left(\mathcal W^2[H(V/P_{\min}+1)+V]\right).
\]
最后的 \(V\) 支付各线性式至多一个的零值位移。若
\[
Ce_0e_i>|w(e_0-e_i)|\qquad(1\le i\le3),
\]
所有正位移的零值同时排除。在 \(P_{\min}\ge X^{.4278}\)、\(V\gg X^{.5256}\) 时，即得开头的幂节省。整个估计保留真窗口和全部原门。这些被扣除的项允许 \(\ell\) 整除一个**未被指定为读素数**的锚余商，因此八枚指定读素数互异本身排除不了它们。

### 剩余六门的精确条件

令 \(x=mp\)，对每个旁读 \((\ell,i,\tau)\) 定义
\[
\xi_\ell=
\bar g(A-B\bar B_i A_i)-\tau Bj\pmod\ell .
\]
由 \(Z=(gx-A)/B\) 直接代入，真读门恰为 \(x\equiv\xi_\ell\bmod\ell\)。扣除 (1) 的例外后，两端 \(\xi_\ell,\xi_\ell+Bj\) 都是单位。令 \(S\) 为六枚旁读素数之积，\(\xi\) 为六个类的 CRT 合并，则
\[
x\equiv\xi\pmod S,\qquad
p\equiv\bar m\,\xi\pmod S,\qquad
q\equiv\bar n(\xi+Bj)\pmod S,\qquad (S,Bmn)=1.
\tag{2}
\]
式 (2) 同时保留六门，右端分别读取真实左、右地址。它可以与原锚逆元 \(p\equiv-Bj\bar m\bmod n\) 一起使用，且旁读模数与 \(n\) 已严格分离。

在 \(4\mid B\) 分支，锚符号仍为 \(\chi_4(mn)\)。所缺的是在 \(m,n\) 同时移动时，对真实硬窗恢复出的 \(p,q,Z,k\)，联合控制 **模 \(n\) 的逆元地址、模 \(S\) 的类 (2) 和原签名权**。在完整局部单位模型里，给定 \(\ell\) 后只剩 \(\ell-2\) 个可能的 \(x\)，其中恰有一个符合旁读类。但短窗、素性、伴侣和 Vaughan 权下的实际地址没有得到这种均匀性。下面两个完整真八读对照分别给出负号和正号，均在扣除后的单位支持内。

### 内联复验

同一外层 \(D\) 和同一组 \(e_i\) 下，两个对照各使用其字面硬窗。代码检验双锚单点、八素数互异、八条真读、原目标门、两侧伴侣、六条单位类和完整签名。

```javascript
const X=10n**12n,s=3n**3n+5n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,d=1399n,H=100000n;
const es=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const cases=[
 [204742197,204816885,
  [[109589,172517],[118369,141829],[133633,165553],[143509,179833]],
  [[117329,179897],[152729,189389],[147229,161461],[143291,195047]],-1],
 [264232420,264251476,
  [[151603,157411],[126107,127343],[155861,163469],[145543,159979]],
  [[119489,143177],[111317,159233],[153059,189851],[157637,170441]],1]
];
function ck(x){if(!x)throw Error("check")}
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
const abs=a=>a<0n?-a:a,prod=a=>a.reduce((b,c)=>b*c,1n);
function inv(a,m){
  let b=m,x=1n,y=0n;a=mod(a,m);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);
  return mod(x,m);
}
function prime(n){
  if(n<2n)return false;
  for(let j=2n;j*j<=n;j++)if(n%j===0n)return false;
  return true;
}
const chi=n=>n%4n===1n?1:-1;
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const fs=es.map(e=>{
  const a=D*e+w,b=C*e,h=gcd(a,b);return [a/h,b/h];
});
const [A,B]=fs[0],F=(i,z)=>fs[i][0]+fs[i][1]*z;
const root=p=>mod(-A*inv(B,p),p);
ck(D===(20n**2n+43n**2n)*d&&gcd(D,w)===1n&&B%4n===0n);

for(const [z0,y0,left,right,sign] of cases){
  const Z=BigInt(z0),Y=BigInt(y0),k=Y-Z,L=Z-1000n,R=Y+1000n;
  const rows=[left,right].map(row=>row.map(pair=>pair.map(BigInt)));
  const p=rows[0][0][0],q=rows[1][0][0];
  ck(new Set(rows.flat(2)).size===16&&R-L<p&&0n<k&&k<H&&H<q);
  ck(L+1n+mod(root(p)-L-1n,p)===Z&&mod(root(q)-Z,q)===k);
  const g=gcd(F(0,Z),k),j=k/g,m=F(0,Z)/(g*p),n=F(0,Y)/(g*q),x=m*p;
  ck(gcd(m*p,n*q)===1n&&n*q-x===B*j&&chi(p*q)===chi(m*n));
  let u=0n,S=1n;
  for(const [tau,row] of rows.entries()){
    const z=tau?Y:Z,cof=[];
    for(const [i,[ell,r]] of row.entries()){
      const e=es[i],ff=F(i,z);
      ck(prime(ell)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
      ck(e<ell&&ell<r&&gcd(ell*r,c*w)===1n&&gate(4n*D*e+t));
      ck((D*e+w)%(11n*c)===0n&&(D*e+w)/c%W===ell*r%W);
      ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n&&8n*c*ell*r>2n*X-s);
      ck(gate(4n*c*ell*r+s)&&chi(ell)===chi(r)&&ff%ell===0n);
      cof.push(ff/ell);
      if(i===0)continue;
      ck(C*es[0]*e>abs(w*(es[0]-e))&&gcd(ell,m*n*g*B*p*q)===1n);
      const [a,b]=fs[i];
      const h=mod((A-B*a*inv(b,ell))*inv(g,ell)-BigInt(tau)*B*j,ell);
      ck(h===mod(x,ell)&&mod(n*q-h-B*j,ell)===0n);
      ck(h!==0n&&mod(h+B*j,ell)!==0n);
      u+=S*mod((h-u)*inv(S,ell),ell);
      S*=ell;
    }
    ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>2n)));
    ck(row.slice(0,2).every(([a])=>row.slice(2).every(([b])=>
      64n*R<=a*b&&a*b<128n*L)));
  }
  ck(rows[0].every(([a],i)=>abs(a-rows[1][i][0])>200n));
  ck(chi(prod(rows.flat().map(([p])=>p)))===sign);
  ck(mod(x,S)===u&&gcd(S,m*n*B)===1n);
  console.log([Z,k,g,chi(p*q),sign,S,u].join(" "));
}
```

实测输出各列为 \(Z,k,g\)、锚签名、完整签名、\(S,\xi\)。

```text
204742197 74688 1 1 -1 7314162739464546409712026794883 254562674078358683
264232420 19056 1 -1 1 7683277188413725067424724065371 328528814854355243
```