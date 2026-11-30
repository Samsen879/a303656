**大约分尺度近频可以精确改写成素数倒数和，其真实导子通常含有第二个、随原生仿射式而来的因子。** 原盒内，素数导子退化的部分可再扣除 \(O_\varepsilon(VH\mathcal B X^{-.0974+\varepsilon})\)。对非退化部分，若逐行列式、逐首素数取绝对值，所需的内层节省比复合导子的平方根预算强约 \(X^{.3035}\)。这定位了必须保留跨行列式或跨素数对相消的地方。远频未进入本次估计。

### 按实际行列式改写

固定原外层 \(D,e_i\)、真实地址 \(z,y=z+k\)、其余六条真读，以及原伴侣和硬门。所选两槽读取本原式 \(F_i(z)=A_i+B_i z\)、\(F_j(y)=A_j+B_j y\)。设两枚读素数为 \(p,q\)，根为 \(r_p\bmod p,r_q\bmod q\)。在原近窗 \(0<|d|\le pq/V\) 内，令 \(d=aq-bp\)。原盒有 \(pq/V<\min(p,q)/2\)，所以每个 \(d\) 对应唯一居中的 \((a,b)\)。

可以先把纯高频、大约分比例的筛选从这个近窗中临时移开，最后扣回。若一个分子不超过 \(X^{.090}\)，另一个至多为 \(X^{.090}P_{\max}/P_{\min}+1\)。这些项连同已扣的小约分尺度项，都落在约分尺度 \(X^{.091}\) 以下。上一轮整数计数对这次恢复给出 \(O(VH\mathcal B X^{-.006})\) 的误差。这个步骤使 \(d\) 的余下硬界只有 \(0<|d|\le pq/V\)，不会把高频或约分筛选藏进倒数相位。 [#945 的指数盒](https://github.com/Samsen879/a303656/pull/945/files)

令 \(U\) 是 \(r_p\bmod p,\ r_q-k\bmod q\) 的 CRT 合并。原相位满足
\[
e\!\left(\frac{a(z-r_p)}p-\frac{b(y-r_q)}q\right)
=e\!\left(\frac{d(z-U)}{pq}\right).
\]
再置 \(T_p=B_j(r_p+k)+A_j\)。由于
\[
q\mid B_j(U+k)+A_j,\qquad
\frac{B_j(U+k)+A_j}{q}\equiv T_p\bar q\pmod{pB_j},
\]
得到精确的倒数形式
\[
\boxed{\displaystyle
e\!\left(\frac{d(z-U)}{pq}\right)
=e\!\left(\frac{d(y+A_j/B_j)}{pq}\right)
 e_{pB_j}\!\left(-dT_p\bar q\right).
}
\tag{1}
\]
第二个同余来自 \(U\equiv r_p\bmod p\)，且两边乘回 \(q\) 后的差是 \(pB_j\) 的倍数。原读签名 \(\chi_4(pq)\)、原伴侣倒数、Vaughan 权和同址硬门都留在 (1) 外。跨端时实际位移同时出现在 \(T_p\) 和第一相位。 [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files)

### 可扣除的退化及余下预算

在原单位线路，\(p,q\) 都与 \(B_j\) 互素，且 \((A_j,B_j)=1\)。因为 \(0<|d|<p\)，只有 \(p\mid T_p\) 才会消掉 \(p\) 导子。用未约化的原生仿射式计算，这一条件等价于
\[
p\mid Ce_i e_j k+w(e_i-e_j).
\tag{2}
\]
同端不同指数时右端非零。跨端可取上一轮的正肩部分支 \(Ce_i e_j>|w(e_i-e_j)|\)，使所有非零整数位移的右端也非零。

固定 \(k\) 后，(2) 只留下 \(O_\epsilon(1)\) 枚原尺度素因子。对每枚这样的 \(p\) 和每个 \(q\)，近窗内的非零 \(d\) 至多 \(2pq/V\) 个。乘回 \(1/(pq)\)，再求和于 \(q\)，每个实际地址的成本为 \(O(P_{\max}/V)\)，另有原伴侣等对数因子。因此退化项具有上述 \(X^{-.0974+\varepsilon}\) 节省。这个估计也覆盖所选两槽尚未真命中的频率项。若 (2) 的整数右端为零，本界不覆盖该位移。

非退化相位的有效模数为
\[
pB_j/(d,B_j),
\]
因为 \(T_p\equiv A_j\bmod B_j\)。以 \(p,q\asymp X^{.428}\)、\(B_j\asymp X^{.375}\)、\(|d|\asymp X^{.330}\)、\((d,B_j)=1\) 为例，逐 \(p,d\) 取绝对值的做法需要内层未归一化 \(q\) 和小于 \(Q/X^{.330}\asymp X^{.098}\)，才有主预算节省。即使赋予该和理想的复合模平方根界，尺度也为 \(X^{.4015}\)。固定辅助类 \(q\bmod B_j\) 再做素数模完备化同样不够，进程长度只有 \(X^{.053}\)，远短于 \(p^{1/2}\asymp X^{.214}\)。这些是**具体求和顺序的预算缺口**。尚未取得对原素数权的联合估计，不能据此判断实际总和的大小。

### 内联复验

同一真八读地址检验三项：同端 \(d=1\) 的大约分比例、同端 \(d=7486\) 的辅助导子降阶、跨端 \(d=1\) 的位移相位。全部检查用整数模运算。

```javascript
const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,K=12n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(x,m)=>(x%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function inv(x,m){
  let a=mod(x,m),b=m,u=1n,v=0n;
  while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
  ck(a===1n);
  return mod(u,m);
}
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const good=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);
  return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Z<Y&&Y-Z<100000n&&100000n<B[0][0]&&R-L<A[0][0]);
ck(new Set([A,B].flat(2)).size===16);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ck((D*e+w)%(11n*c)===0n&&good(4n*D*e+t)&&good(4n*c*p*r+s));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
    ck(abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
}
ck([A,B].flat().reduce((a,[p])=>a*chi(p),1n)===-1n);

const p=A[1][0],[A2,B2]=forms[2];
for(const [q,y,d] of [[A[2][0],Z,1n],[A[2][0],Z,7486n],[B[2][0],Y,1n]]){
  const k=y-Z,rp=Z%p,rq=y%q;
  let a=mod(d*inv(q,p),p);
  if(2n*a>p)a-=p;
  const b=(a*q-d)/p;
  ck(a*q-b*p===d&&abs(a)>K&&abs(b)>K&&2n*abs(a)<p&&2n*abs(b)<q);
  ck((R-L)*d<=p*q&&gcd(p*q,B2)===1n);
  const U=rp+p*mod((rq-k-rp)*inv(p,q),q),T=B2*(rp+k)+A2;
  const h=mod(T*inv(q,p*B2),p*B2);
  ck((B2*(U+k)+A2)%q===0n&&U===Z);
  ck(mod((B2*(U+k)+A2)/q,p*B2)===h);
  const raw=a*q*B2*(Z-rp)-b*p*B2*(y-rq);
  const switched=d*(B2*y+A2)-d*q*h;
  ck(mod(raw-switched,p*q*B2)===0n);
  const delta=C*E[1]*E[2]*k+w*(E[1]-E[2]);
  ck((delta%p===0n)===(T%p===0n)&&T%p!==0n&&gcd(T,B2)===1n);
  console.log([q,k,d,a,b,T%p,B2/gcd(B2,d),chi(p*q)].join(" "));
}
```

各列为 \(q,k,d,a,b,T_p\bmod p\)、有效辅助导子、两槽签名。

```text
133633 0 1 4459 5034 23388 1854059760 1
133633 0 7486 16 18 23388 927029880 1
147229 74688 1 18994 23625 46708 1854059760 1
```