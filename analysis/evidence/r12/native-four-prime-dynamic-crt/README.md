**分离四素数二阶项可以扣除两条平行公因子最小公倍数过大的部分。** 跨地址时，平均原 \(k\) 后，阈值 \(G\) 的归一化成本为
\[
(\log X)^C\left(\frac{\log(2G)}G+
                  \frac{\log^2(2G)}{HG}\right).
\]
这个估计直接作用于上一轮剩下的 \(|h-h'|>V\)、四枚读素数互异的项。它保留原签名。小公因子区仍有真实正、负项，下面给出同窗对照。

### 四条仿射式的动态 CRT

固定原外层 \(D,e_i\) 和真实地址 \((z,z+k)\)。在两条选定槽上写
\[
L_i(h)=A_i+B_i(z+\epsilon_i k-h),\qquad \epsilon_i\in\{0,1\},
\]
其中 \((A_i,B_i)=1\)。对两根 \(h,h'\)，令 \(\Delta=h'-h\)，并定义
\[
g_i=(L_i(h),L_i(h'))=(L_i(h),\Delta),\qquad
g=(g_1,g_2),\qquad \ell=[g_1,g_2].
\]
这里直接使用原生仿射值的公因子，允许它们含有未指定为读素数的大素因子。两个 \(g_i\) 都整除 \(\Delta\)，且与各自斜率互素。给定 \(g_1,g_2\) 后，\(h\) 的两个类兼容，当且仅当
\[
g\mid\Theta(k),\qquad
\Theta(k)=B_1A_2-B_2A_1+(\epsilon_2-\epsilon_1)B_1B_2k.
\tag{1}
\]
兼容时，\(h\) 落在唯一的模 \(\ell\) 类，\(\Delta\equiv0\bmod\ell\)。原硬门仍在实际 \(z,z+k\) 上读，CRT 只约束根位移。 [#948 的实际提升地址与外层窗](https://github.com/Samsen879/a303656/pull/948/files)

在 \(T<|h|,|h'|\le2T\) 的壳层中，\(\ell\le4T\)，因为 \(\Delta\ne0\)。上述两个同余使每组 \(g_1,g_2\) 至多贡献 \(O(T^2/\ell^2)\) 对位移。每对位移的四个读槽都从字面上的非零原生仿射值取大素因子，补全数有界。原伴侣倒数和只增加对数因子。乘上两个 \(O(1/T)\) 的核权后，每组的归一化成本为 \(O((\log X)^C/\ell^2)\)。

**跨地址。** 若 \(\epsilon_1\ne\epsilon_2\)，则 \(B_1B_2\) 在模 \(g\) 下为单位，(1) 把实际 \(k\) 限制在一个类。写 \(g_1=ga,g_2=gb\)，其中 \((a,b)=1\)、\(\ell=gab\)。平均原 \(k\) 后，\(\ell>G\) 的预算由
\[
\sum_{\substack{g,a,b\ge1\\(a,b)=1,\ gab>G}}
 \frac{g^{-1}+H^{-1}}{g^2a^2b^2}
\]
控制。对 \(ab=n\) 至多有 \(2^{\omega(n)}\) 对，用
\[
\sum_{n>U}2^{\omega(n)}n^{-2}\ll\frac{\log(2U)}U
\qquad(U\ge1)
\]
并在 \(g=G\) 处分段，即得开头的界。这里的归一化分母为 \(VH\mathcal B^2\)，\(\mathcal B=\prod_i B(e_i)^2\) 是原 Vaughan 权积。

**同地址。** 对不同指数，\(\Theta=B_1A_2-B_2A_1\ne0\)。改用 \(g\mid\Theta\)，同一计算给出
\[
O\!\left((\log X)^C\,\sigma_{-1}(|\Theta|)
                     \frac{\log(2G)}G\right).
\]
如果只需两种线路都适用的粗界，固定 \(\ell\) 的 \((g_1,g_2)\) 数至多为 \(\tau(\ell^2)\le d_3(\ell)\)，因此统一有 \(O((\log X)^C\log^2(2G)/G)\)。

两条交叉公因子也可扣除。固定 \(k,\Delta\) 后，
\[
d=(L_1(h),L_2(h'))\mid \Theta(k)-B_1B_2\Delta.
\]
在原正肩部分支，\(|A_2/B_2-A_1/B_1|<1\)，而 \(|\Delta|>V>H+1\)，故右端非零。其因子数为 \(O_\epsilon(X^\epsilon)\)，每个 \(d>G\) 又把 \(h\) 固定到一条模 \(d\) 进程。求和于 \(\Delta\) 后，归一化成本为 \(O_\epsilon(X^\epsilon(1/G+1/T))\)，另一交叉边同理。取 \(G=X^{.030}\) 即得到原壳层内的幂节省。

余项可以精确按 \(h=h_0+\ell u,\ \Delta=\ell j\) 排列。除去实际 \(g_i\) 后，第 \(i\) 轴的两条形式为
\[
C_i-B_i(\ell/g_i)u,\qquad C_i-B_i(\ell/g_i)(u+j),
\]
且两值互素。需要的新估计是在这个**小 \(\ell\)、大间距**支撑上，对四条形式的实际尺度素因子、原伴侣、两份核权与 \(\chi_4(pqp'q')\) 联合求和，得到 \(o(VH\mathcal B^2)\) 的有符号上界。下方对照显示，即便固定 \((g_1,g_2,\ell)=(17,1,17)\) 和 \(h\bmod17\)，两种能量项符号仍都出现。本次只缩小了二阶余项，#367 的全局界仍未改变。

### 内联复验

三个右根都与同一个左根相隔超过 \(V=84808\)，各组四枚读素数互异。最后两组的四个根均处于各自周期的前半块，所以半周期正弦权为正，最后一列的正负也是对应半周期二阶项的符号。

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
  const a=D*e+w,b=C*e,d=gcd(a,b);return[a/d,b/d];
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
  return [h,chi(p*q)];
}

const p=104399n,q=127921n,[h,sign]=item(p,q,176699n,164209n);
const a=F(1,Z-h),b=F(2,Z-h),[[A1,B1],[A2,B2]]=forms.slice(1,3);
const theta=B1*A2-B2*A1;
for(const [pp,qq,r,u] of [
  [136403n,138517n,138647n,138637n],
  [104033n,126433n,145637n,133873n],
  [104033n,127207n,145637n,204487n]
]){
  ck(new Set([p,q,pp,qq]).size===4);
  const [hh,sg]=item(pp,qq,r,u),delta=hh-h;
  ck(delta>V);
  const aa=F(1,Z-hh),bb=F(2,Z-hh);
  const g1=gcd(a,aa),g2=gcd(b,bb),g=gcd(g1,g2),ell=g1*g2/g;
  ck(g1===gcd(a,delta)&&g2===gcd(b,delta)&&theta%g===0n&&delta%ell===0n);
  ck(gcd(a,bb)===1n&&gcd(b,aa)===1n);
  if(ell>1n){
    ck(ell===17n&&g1===17n&&g2===1n);
    ck(mod(h,ell)===mod(Z+A1*inv(B1,ell),ell));
    ck([h,hh].every(x=>0n<x%V&&x%V<V/2n));
  }
  console.log([h,hh,delta,g1,g2,ell,mod(h,ell),sign*sg].join(" "));
}
```

各列为 \(h,h',\Delta,g_1,g_2,\ell,h\bmod\ell\) 和四读签名。

```text
607180377 673015388 65835011 1 1 1 0 1
607180377 801034046 193853669 17 1 17 13 -1
607180377 884156413 276976036 17 1 17 13 1
```