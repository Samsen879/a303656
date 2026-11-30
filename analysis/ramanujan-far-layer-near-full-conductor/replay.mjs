const X=10n**11n,s=32n,t0=3n**15n+5n**9n,w=(t0-s)/4n;
const rho=1076819n,C=15120n,c=13n,Z=5241564n,D=rho+C*Z;
const e=24739n,f=40183n,p=48533n,q=48857n,M=p*q;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let d=2n;d*d<=n;d++)if(n%d===0n)return false;
  return n>1n;
};
ck(e===143n*173n&&f===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X);
const rows=[[e,p,57349n],[f,q,55837n]];
ck(new Set(rows.flatMap(([,l,r])=>[l,r])).size===4);
for(const [u,l,r] of rows){
  const A=rho*u+w;
  ck([l,r].every(prime)&&u<l&&l<r&&gcd(c*w,l*r)===1n);
  ck(A%(11n*c)===0n&&A/c%C===l*r%C&&(D*u+w)%(c*l)===0n);
  ck((1063n*u)**3n>X**2n&&(1063n*u)**10n<=X**7n);
  for(const n of [4n*rho*u+t0,4n*c*l*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t0].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
}
const mu=(rho*e+w)/c,m1=C*e/c,g=gcd(mu,m1),m=m1/g;
const k=(D*e+w)/(c*p*g),a=mu/g;
ck(p*k-a===m*Z && 512n*Z>M && 256n*Z<=M);
const lo=(512n*a+m*M)/(512n*p), hi=(256n*a+m*M)/(256n*p);
const floor=(x,y)=>x/y-(x%y<0n?1n:0n);
const N=h=>floor(hi-k,h)-floor(lo-k,h);
function mob(n){
  let sign=1n;
  for(let p=2n;p*p<=n;p++)if(n%p===0n){
    n/=p;
    if(n%p===0n)return 0n;
    sign=-sign;
  }
  return n===1n?sign:-sign;
}
const fake=k+q*(m/3633n);
ck(m%3633n===0n&&fake>lo&&fake<=hi);
ck((fake-k)%q===0n&&(fake-k)%m!==0n);
let num=0n, phi=0n, cf=0n;
for(let t=1n;t<=m;t++)if(m%t===0n){
  const h=m/t, a=mob(t)*h;
  num+=a*(q*N(h*q)-N(h));
  phi+=a;
  if((fake-k)%h===0n)cf+=a;
}
ck(N(m*q)===1n && num===28965738096n && cf===-288n);
console.log([num,m*q,phi,fake,cf].join(" "));
