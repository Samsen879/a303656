**左读伴侣的置换不能消掉 \(M_y\) 的读签名。** 对保留原同号门的任意重新分配，固定四枚素数的总乘积就固定了符号。在上一轮的真实右地址切片上，我进一步枚举了指定读素数范围内的**全部**左读与伴侣。两个次根各留下六个左项，全部同号。即使两份左伴侣独立求和，这个有限切片仍有严格非零的带符号质量。

### 交换所必须保留的门

设两条释放的左读为 \(p,q\)，伴侣为 \(r,u\)，原乘积同余为
\[
pr\equiv a_0\pmod W,\qquad qu\equiv a_3\pmod W.
\]
固定读素数时，交换伴侣保持这两个同余，当且仅当 \(r\equiv u\bmod W\)。两个交换后的乘积 \(pu,qr\) 仍须各自通过 \(X<4c(\cdot)+s\le2X\)、大乘积门及读素数小于伴侣的门。这些门都在原硬窗上检验。 [原生提升和外层目标窗](https://github.com/Samsen879/a303656/pull/948/files)

更一般地，令 \(N=prqu\)。原同号门给出 \(\chi_4(p)=\chi_4(r)\)、\(\chi_4(q)=\chi_4(u)\)，因此
\[
\chi_4(pq)=(-1)^{\Omega_3(N)/2},
\]
其中 \(\Omega_3\) 按重数统计 \(3\bmod4\) 的素因子。这个等式允许同时改变角色和实际左根，只要总乘积及同号门保持。于是 \(M_y\) 的左读伴侣部分可以精确重排成
\[
\sum_N(-1)^{\Omega_3(N)/2}\,
       \frac1N\sum_{\text{该 }N\text{ 的原合格分配}}pq\,w_{\rm rest},
\]
其中共同右核与固定符号已提到外面，\(w_{\rm rest}\ge0\) 保留其余真实权。每个 \(N\) 内没有读签名消减。原生余项需要跨不同总乘积的消减，或利用外层核符号。

### 完整有限切片

固定上一轮的右地址 \(y=204816885\)、两组次根及右侧全部真实元组，取 \(V=400000,\ H=30000,\ g=1\)，左读素数范围为 \([104001,171500]\)。该范围内每枚左读素数在 \(k\) 窗内至多给出一个地址。下方复验先找出这些地址，再穷举原低模类与真实高度允许的伴侣，最后检查双锚单点、原整除、乘积硬窗及其余硬门。

| 左地址 \(z\) | 左读 \(p,q\) | 第一伴侣 \(r\) | 第二伴侣 \(u\) |
|---|---|---:|---|
| 204805393 | \(150827,144779\) | 181499 | 154823、169943、185063、200183 |
| 204788211 | \(157189,160877\) | 184837 | 165041、180161 |

两份次根读各自得到同一张完整表。把每行的伴侣倒数和记作 \(A_z=\sum_u1/(ru)\)。两份左伴侣独立选择后，提取固定因子所得的完整质量为
\[
-\left(A_{204805393}^{\,2}+A_{204788211}^{\,2}\right)<0.
\]
负号来自固定四读签名。两个实际地址上的原 Dirichlet 核也都严格为正，故完整未近似的有限切片同样严格为负。任何仍留在原式中的非负地址权可逐项保留。

交换反控发生在第一行。取 \(u=154823\) 时，交换后的两个目标仍在真实高度窗内，但乘积类从 \((8233,6397)\) 变为 \((9421,14281)\)。取同一原生行的 \(u=200183\) 时，交换还会把第一个目标推到 \(2053124091220>2X\)。这两项都来自完整枚举。结论限定于该有限切片和上述置换不变量，未给出跨右地址的渐近节省。

### 内联复验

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
const roots=[-402438180n,-951309714n];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mod=(a,m)=>(a%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function inv(a,m){
  let x=1n,y=0n,b=m;a=mod(a,m);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);return mod(x,m);
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;
const P=104001n,Q=171500n,q0=B[0][0],Rmax=(2n*X-s)/(4n*c*P);
const sieve=new Uint8Array(Number(Rmax)+1).fill(1);
sieve[0]=sieve[1]=0;
for(let p=2;p*p<sieve.length;p++)if(sieve[p])
  for(let j=p*p;j<sieve.length;j+=p)sieve[j]=0;
const prime=p=>p>=2n&&p<=Rmax&&!!sieve[Number(p)];
const cls=i=>(D*E[i]+w)/c%W;
const slot=(i,p,r)=>prime(p)&&prime(r)&&E[i]<p&&p<r&&gcd(p*r,c*w)===1n&&
  p*r%W===cls(i)&&gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s;

ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(2n**50n>X&&2n**40n>X&&2n**80n>X&&L<Y&&Y<=R&&H<P);
for(const [i,e] of E.entries()){
  ck(prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
  ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
  ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n&&cls(i)%4n===1n);
}
ck(B.every(([p],i)=>F(i,Y)%p===0n));

function legal(row,z,mn){
  for(const [i,[p,r]] of row.entries()){
    if(!slot(i,p,r)||(i>0&&gcd(p,mn)!==1n))return false;
    for(let j=0;j<i;j++){
      const q=row[j][0];
      if(gcd(F(i,z),F(j,z))!==1n||abs(F(i,z)*q-F(j,z)*p)<=p*q)
        return false;
    }
  }
  return row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L));
}

// Since p>H, each p can contribute at most one physical left address.
const options=[0,3].map(i=>{
  const out=new Map(),[a,b]=forms[i],start=Y-H+1n;
  for(let p=P;p<=Q;p++){
    if(!prime(p)||E[i]>=p||gcd(p,c*w)!==1n||abs(p-B[i][0])<=200n)continue;
    const z=start+mod(-a*inv(b,p)-start,p);
    if(z<=L||z>=Y||z>R)continue;
    const r0=mod(cls(i)*inv(p,W),W);
    for(let r=p+1n+mod(r0-p-1n,W);r<=Rmax;r+=W)if(slot(i,p,r)){
      if(!out.has(z))out.set(z,[]);
      out.get(z).push([p,r]);
    }
  }
  return out;
});

const [p1,q1]=parts[0].map(([p])=>p),[p2,q2]=parts[1].map(([p])=>p);
ck(new Set([p1,q1,p2,q2]).size===4&&abs(roots[0]-roots[1])>V);
const [x,xp]=roots,a=F(1,x),b=F(2,x),ap=F(1,xp),bp=F(2,xp);
ck(a%p1===0n&&b%q1===0n&&ap%p2===0n&&bp%q2===0n);
ck([gcd(a,ap),gcd(b,bp),gcd(a,bp),gcd(b,ap)].every(g=>g===1n));
const U=abs(a)/p1*(abs(bp)/q2),U1=abs(ap)/p2*(abs(b)/q1);
ck(abs(U-U1)**100n>X**55n&&p1*U*1000000n/(q1*U1)===801048n);
ck(chi(p1*q1*p2*q2)===-1n);

const sets=[new Map(),new Map()];
for(const [z,list] of options[0]){
  if(!options[1].has(z)||gcd(F(0,z),Y-z)!==1n)continue;
  for(const [p,r] of list){
    let hits=0;
    for(let zz=L+1n+mod(z-L-1n,p);zz<=R;zz+=p){
      const k=mod(Y-zz,q0);
      if(0n<k&&k<H&&zz+k<=R)hits++;
    }
    if(hits!==1)continue;
    const mn=(F(0,z)/p)*(F(0,Y)/q0);
    if(!legal(B,Y,mn))continue;
    for(const [q,u] of options[1].get(z)){
      for(const [j,part] of parts.entries()){
        const row=[[p,r],...part,[q,u]];
        if(new Set([row,B].flat(2)).size!==16||
           row.some(([l],i)=>abs(l-B[i][0])<=200n)||!legal(row,z,mn))continue;
        ck(F(0,z)%p===0n&&F(3,z)%q===0n);
        const M=part[0][0]*part[1][0],h=z-roots[j];
        ck(T<h&&h<2n*T&&4n*h<M);
        const ph=mod((2n*(M/V)+1n)*h,2n*M);
        ck(h<ph&&ph<M-h); // The exact Dirichlet kernel is positive.
        if(!sets[j].has(z))sets[j].set(z,[]);
        sets[j].get(z).push([p,r,q,u,chi(p*q)]);
      }
    }
  }
}

const frac=(a,b)=>{const g=gcd(a,b);return [a/g,b/g]};
const add=(a,b)=>frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>frac(a[0]*b[0],a[1]*b[1]);
const block=xs=>xs.reduce((a,[p,r,q,u,sg])=>add(a,[sg,r*u]),[0n,1n]);
let mass=[0n,1n];
ck(sets[0].size===2&&sets[1].size===2);
for(const [z,want] of [[204805393n,4],[204788211n,2]]){
  const a=sets[0].get(z),b=sets[1].get(z);
  ck(a.length===want&&a.map(x=>x.join()).join(";")===b.map(x=>x.join()).join(";"));
  ck(a.every(([p,r,q,u,sg])=>sg===1n&&r%W!==u%W));
  mass=add(mass,mul(block(a),block(b)));
  const [p,r,q]=a[0];
  console.log([z,p,q,r,a.map(x=>x[3]).join(",")].join(" "));
}
ck(mass[0]>0n);
console.log([-mass[0],mass[1]].join("/"));

for(const u of [154823n,200183n]){
  const [p,r,q]=sets[0].get(204805393n).find(a=>a[3]===u);
  const t1=4n*c*p*u+s,t2=4n*c*q*r+s;
  ck(p<u&&q<r&&p*u%W!==cls(0)&&q*r%W!==cls(3));
  ck(X<t2&&t2<=2n*X&&((X<t1&&t1<=2n*X)===(u===154823n)));
  console.log([u,p*u%W,q*r%W,t1,t2].join(" "));
}
```

```text
204805393 150827 144779 181499 154823,169943,185063,200183
204788211 157189 160877 184837 165041,180161
-18572688706543762825949891489282165424088010115608973142655099060/945371829392683586311734616082352405987493380910793096421818406695941077290922109009
154823 9421 14281 1587901226260 1786852573060
200183 9421 14281 2053124091220 1786852573060
```