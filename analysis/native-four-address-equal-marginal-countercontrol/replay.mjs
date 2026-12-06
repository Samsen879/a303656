const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const D=1076819n,C=15120n,c=13n,m=1013n,e=24739n,f=40183n;
const P=[[48533n,57349n],[45131n,69067n]];
const Q=[[48857n,55837n],[49201n,50789n]];
const starts=[5146264n,7533797n],L=97300n;
const mod=(a,b)=>(a%b+b)%b,gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
const prime=n=>{
  for(let d=2n;d*d<=n;d++)if(n%d===0n)return false;
  return n>1n;
};
function inv(a,n){
  a=mod(a,n);
  let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n);return mod(x,n);
}
const floor=(a,b)=>a/b-(a%b<0n?1n:0n);
const cnt=(a,z,n)=>floor(a+L-z,n)-floor(a-z,n);
const chi=p=>p%4n===1n?1n:-1n;
const root=(v,l)=>mod(-inv(C,l)*(D+w*inv(v,l)),l);
const axes=[...P.map(a=>[e,...a]),...Q.map(a=>[f,...a])];

ck(new Set(axes.flatMap(([,l,r])=>[l,r])).size===8);
ck(e===143n*173n&&f===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X);
for(const [v,l,r] of axes)for(const z of [-1n,0n,1n]){
  const d=D+C*z,A=d*v+w;
  ck([l,r].every(prime)&&v<l&&l<r&&gcd(c*w,l*r)===1n);
  ck(gcd(d,c*w)===1n&&A%(11n*c)===0n&&A/c%C===l*r%C);
  ck((d*v)**3n>X**2n*m**3n&&(d*v)**10n<=X**7n*m**10n);
  for(const n of [4n*d*v+t,4n*c*l*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(x=>(n-x)%16n===4n&&gcd(n-x,35n)===1n));
}
const pairs=P.flatMap(([p,r])=>Q.map(([q,u])=>{
  const a=root(e,p),b=root(f,q),M=p*q;
  const z=a+p*mod((b-a)*inv(p,q),q);
  ck(512n*starts[0]>M&&256n*(starts[1]+L)<=M);
  ck(((D+C*z)*e+w)%p===0n&&((D+C*z)*f+w)%q===0n);
  return [p,q,r,u,z,M];
}));
const add=([a,b],[x,y])=>{
  const u=a*y+b*x,v=b*y,g=gcd(u<0n?-u:u,v);
  return [u/g,v/g];
};
for(const [i,a] of starts.entries()){
  const marg=axes.map(([v,l])=>cnt(a,root(v,l),l));
  const hits=pairs.map(([, , , ,z,M])=>cnt(a,z,M));
  ck(marg.every(x=>x===2n));
  ck(hits.join("")===(i===0?"1000":"0001"));
  const disc=pairs.map(([p,q,r,u],j)=>
    [chi(p)*chi(q)*(q*hits[j]-2n),q*r*u]).reduce(add,[0n,1n]);
  ck(i===0?disc[0]>0n:disc[0]<0n);
  console.log(marg.join(""),hits.join(""),disc.join("/"));
}
