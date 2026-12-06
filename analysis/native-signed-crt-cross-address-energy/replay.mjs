const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const D=1076819n,C=15120n,c=13n,e=24739n,f=40183n;
const P=[[e,45179n,70843n],[e,47497n,57041n]];
const Q=[[f,48857n,55837n],[f,49201n,50789n]];
const A=6717085n,B=A+97300n;
const mod=(x,p)=>(x%p+p)%p,fl=(x,d)=>x/d-(x%d<0n?1n:0n);
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
function inv(a,n){
  a=mod(a,n);let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n);return mod(x,n);
}
const prime=n=>{
  for(let p=2n;p*p<=n;p++)if(n%p===0n)return false;
  return n>1n;
};
ck(e===143n*173n&&f===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X);
ck(new Set([...P,...Q].flatMap(([,p,r])=>[p,r])).size===8);
for(const [u,p,r] of [...P,...Q]){
  const a=D*u+w;
  ck([p,r].every(prime)&&u<p&&p<r&&gcd(c*w,p*r)===1n);
  ck(a%(11n*c)===0n&&a/c%C===p*r%C);
  ck((1063n*u)**3n>X**2n&&(1063n*u)**10n<=X**7n);
  for(const n of [4n*D*u+t,4n*c*p*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(z=>(n-z)%16n===4n&&gcd(n-z,35n)===1n));
}
const root=([e,p])=>[p,mod(-inv(C,p)*(D+w*inv(e,p)),p)];
function N(rows){
  let z=0n,m=1n;
  const seen=new Map();
  for(const [p,r] of rows){
    if(seen.has(p)){if(seen.get(p)!==r)return 0n;continue;}
    seen.set(p,r);
    z+=m*mod((r-z)*inv(m,p),p);m*=p;
  }
  return fl(B-z,m)-fl(A-z,m);
}
const D0=P[0][2]*P[1][2]*Q[0][2]*Q[1][2]*Q[0][1]*Q[1][1];
const chi=p=>p%4n===1n?1n:-1n;
const edges=P.flatMap(a=>Q.map(b=>{
  ck(512n*A>a[1]*b[1]&&256n*B<=a[1]*b[1]);
  return [root(a),root(b),D0*chi(a[1])*chi(b[1])/(a[2]*b[2]*b[1])];
}));
let repeat=0n,distinct=0n;
for(const [a,b,u] of edges)for(const [c,d,v] of edges){
  const q=b[0],r=d[0];
  const n=u*v*(q*r*N([a,b,c,d])-q*N([a,b,c])-r*N([a,c,d])+N([a,c]));
  if(a[0]===c[0]||q===r)repeat+=n;
  else distinct+=n;
}
let direct=0n;
for(let z=A+1n;z<=B;z++){
  const f=edges.reduce((u,[a,b,v])=>u+(mod(z,a[0])===a[1]
    ?v*((mod(z,b[0])===b[1]?b[0]:0n)-1n):0n),0n);
  direct+=f*f;
}
ck(repeat+distinct===direct&&distinct===-4n*D0);
console.log(N(P.map(root)).toString(),edges.map(([a,b])=>N([a,b])).join(""));
console.log([repeat,distinct,direct,D0].join(" "));
