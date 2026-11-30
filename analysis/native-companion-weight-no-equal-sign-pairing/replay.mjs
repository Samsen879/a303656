const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3169363n,d=1523n,c=17n,W=15120n,L0=11n*W,Z=25569788n,K=512n;
const rows=[[88391n,157n],[108587n,108587n],[128783n,1447n],[148979n,7841n]];
const gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,b)=>(a%b+b)%b;
const abs=x=>x<0n?-x:x;
const ck=x=>{if(!x)throw Error("check failed")};
function inv(a,n){
  a=mod(a,n);
  let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n);return mod(x,n);
}
const S=new Uint8Array(330001).fill(1);
S[0]=S[1]=0;
for(let p=2;p*p<S.length;p++)if(S[p])
  for(let j=p*p;j<S.length;j+=p)S[j]=0;
const prime=p=>p>=2n&&p<BigInt(S.length)&&S[Number(p)]===1;
const chi=r=>r%4n===1n?1n:-1n;
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);

ck(D===(20n**2n+41n**2n)*d&&prime(d)&&prime(c)&&gcd(D,c*w)===1n);
ck(X<2n**40n);
const forms=[];
const options=rows.map(([e,h])=>{
  const A=(D*e+w)/c,B=L0*e,g=gcd(A,B),F=(A+B*Z)/g;
  ck((D*e+w)%(11n*c)===0n&&prime(h)&&e%h===0n&&h**80n>X);
  ck(gate(4n*D*e+t)&&(d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
  ck((A+B*Z)%4n===1n);
  forms.push(F);
  const list=[];
  for(let p=100001n;4n*c*p*p+s<=2n*X;p++){
    if(!prime(p)||p<=e||F%p!==0n||gcd(c*w,p)!==1n)continue;
    for(let r=mod(A*inv(p,W),W);4n*c*p*r+s<=2n*X;r+=W){
      if(r<=p||!prime(r)||gcd(c*w,r)!==1n)continue;
      if(!gate(4n*c*p*r+s)||8n*c*p*r<=2n*X-s)continue;
      ck(chi(p)===chi(r));
      list.push([p,r,F/p]);
    }
  }
  return list;
});
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)ck(gcd(forms[i],forms[j])===1n);

const denoms=[];
for(const a of options[0])for(const b of options[1])
for(const d of options[2])for(const e of options[3]){
  const x=[a,b,d,e];
  if(new Set(x.flatMap(([p,r])=>[p,r])).size!==8)continue;
  if(!x.slice(0,2).every(([p])=>x.slice(2).every(([q])=>
     2n*K*(Z-100n)>p*q&&K*(Z+100n)<=p*q)))continue;
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)
    ck(abs(x[i][2]-x[j][2])>=2n);
  const R=x.reduce((u,[,r])=>u*r,1n);
  const sign=x.reduce((u,[p])=>u*chi(p),1n);
  ck(sign===chi(R));
  denoms.push(R);
}
const pos=denoms.filter(r=>chi(r)===1n).length;
const L=denoms.reduce((a,b)=>a/gcd(a,b)*b,1n);
const H=denoms.reduce((a,r)=>a+chi(r)*(L/r),0n);
ck(denoms.length===40&&pos===20&&new Set(denoms).size===40);
ck(mod(H,4n)===0n&&mod(H,141121n)===105010n&&H>0n);
console.log(options.map(a=>a.length).join(","));
console.log(pos,denoms.length-pos,mod(H,4n).toString(),
            mod(H,141121n).toString(),H>0n);
