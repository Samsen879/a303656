const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const c=17n,W=15120n,L=11n*W,C=c*L,D=3146351n,d=1399n,K=64n;
const es=[82231n,102427n,122623n,142819n],hs=[82231n,7879n,2609n,569n];
const data=[
 [204742197n,[109589n,118369n,133633n,143509n],
             [172517n,141829n,165553n,179833n]],
 [204816885n,[117329n,152729n,147229n,143291n],
             [179897n,189389n,161461n,195047n]]
];
const gcd=(a,b)=>b?gcd(b,a%b):a,mod=(a,b)=>(a%b+b)%b;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let j=2n;j*j<=n;j++)if(n%j===0n)return false;
  return n>1n;
};
function inv(a,n){
  a=mod(a,n);let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n);return mod(x,n);
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const lo=data[0][0]-1000n,hi=data[1][0]+1000n;
const h=data[1][0]-data[0][0];
ck(D===(20n**2n+43n**2n)*d&&prime(d)&&gcd(D,c*w)===1n);
for(const [Z,ps,rs] of data){
  ck(new Set([...ps,...rs]).size===8);
  const F=es.map((e,i)=>{
    const p=ps[i],r=rs[i],A=(D*e+w)/c,B=L*e,v=(A+B*Z)/gcd(A,B);
    ck(prime(hs[i])&&e%hs[i]===0n&&hs[i]**80n>X);
    ck(prime(p)&&prime(r)&&e<p&&p<r&&gcd(c*w,p*r)===1n);
    ck((D*e+w)%(11n*c)===0n&&A%W===p*r%W&&v%p===0n);
    ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
    ck(gate(4n*D*e+t)&&gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s);
    return v;
  });
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)ck(gcd(F[i],F[j])===1n);
  for(const p of ps.slice(0,2))for(const q of ps.slice(2))
    ck(2n*K*lo>p*q&&K*hi<=p*q);
  console.log([Z,ps.reduce((u,p)=>u*p,1n)%4n].join(" "));
}
for(const i of [0,3]){
  const p=data[0][1][i],q=data[1][1][i],e=es[i];
  const root=p=>mod(-inv(C,p)*(D+w*inv(e,p)),p);
  const a=root(p),b=mod(root(q)-h,q);
  const Z=a+p*mod((b-a)*inv(p,q),q);
  ck(h<80000n&&h<p&&h<q&&Z===data[0][0]&&p*q>hi-lo);
  console.log([h,q-p,mod(q-p,4n),Z].join(" "));
}
