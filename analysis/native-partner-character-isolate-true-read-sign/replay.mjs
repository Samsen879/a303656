const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const c=17n,W=15120n,L0=11n*W,D=3169363n,K=512n,d=1523n;
const m=1000003n,es=[88391n,108587n,128783n,148979n];
const hs=[157n,108587n,1447n,7841n];
const mod=(a,b)=>(a%b+b)%b,gcd=(a,b)=>b?gcd(b,a%b):a;
const chi=x=>x%4n===1n?1n:-1n;
const ck=x=>{if(!x)throw Error("check failed")};
function inv(a,n){
  a=mod(a,n);
  let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n);return mod(x,n);
}
const S=new Uint8Array(1000004).fill(1);
S[0]=S[1]=0;
for(let p=2;p*p<S.length;p++)if(S[p])
  for(let j=p*p;j<S.length;j+=p)S[j]=0;
const prime=x=>x>1n&&x<BigInt(S.length)&&S[Number(x)]===1;
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
let phi=0n;
for(let a=0n;a<W;a++)if(gcd(a,W)===1n)phi++;
ck(prime(m)&&D===(20n**2n+41n**2n)*d);

for(const [Z,ps,rs] of [
 [25569788n,[114089n,135623n,140557n,156521n],
             [143501n,154871n,151681n,183761n]],
 [27657322n,[126839n,131687n,138581n,152857n],
             [195731n,137639n,172217n,159073n]],
]){
  const fs=[],cols=[];
  for(let i=0;i<4;i++){
    const e=es[i],p=ps[i],A=(D*e+w)/c,B=L0*e,F=(A+B*Z)/gcd(A,B);
    ck(prime(hs[i])&&e%hs[i]===0n&&hs[i]**80n>X);
    ck(prime(p)&&p>e&&F%p===0n&&gcd(p,c*w)===1n);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
    ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
    let all=0n,raw=0n;
    const right=[];
    for(let r=p+1n;4n*c*p*r+s<=2n*X;r++){
      if(!prime(r)||gcd(r,c*w)!==1n||4n*c*p*r+s<=X)continue;
      if(8n*c*p*r<=2n*X-s)continue;
      const v=inv(r,m);
      all=mod(all+v,m);
      if(mod(p*r-A,W)===0n){
        ck(gate(4n*c*p*r+s)&&chi(r)===chi(p));
        raw=mod(raw+chi(r)*v,m);
        right.push(r);
      }
    }
    ck(right.includes(rs[i]));
    fs.push(F);
    cols.push([raw,mod(chi(p)*all*inv(phi,m),m),right,F/p]);
  }
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
    ck(gcd(fs[i],fs[j])===1n);
    ck((cols[i][3]-cols[j][3])**2n>=4n);
  }
  for(const p of ps.slice(0,2))for(const q of ps.slice(2))
    ck(2n*K*(Z-100n)>p*q&&K*(Z+100n)<=p*q);
  let actual=0n;
  for(const a of cols[0][2])for(const b of cols[1][2])
  for(const d of cols[2][2])for(const e of cols[3][2]){
    const r=[a,b,d,e];
    if(new Set([...ps,...r]).size!==8)continue;
    actual=mod(actual+r.reduce((x,y)=>mod(x*chi(y)*inv(y,m),m),1n),m);
  }
  const raw=cols.reduce((a,x)=>mod(a*x[0],m),1n);
  const proj=cols.reduce((a,x)=>mod(a*x[1],m),1n);
  ck(raw===actual);
  console.log([Z,cols.map(x=>x[2].length).join(","),raw,proj,
               mod(raw-proj,m)].join(" "));
}
