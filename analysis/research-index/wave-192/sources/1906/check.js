const ps=[7n,11n,19n,31n], ms=[3n,5n,9n,15n], vs=[1n,2n,1n,1n];
const prod=a=>a.reduce((z,p)=>z*p,1n);
const mod=(a,m)=>(a%m+m)%m;
function pow(a,k,m) {
  let z=1n;
  for (;k;k>>=1n,a=a*a%m) if (k&1n) z=z*a%m;
  return z;
}
const gcd=(a,b)=>b?gcd(b,a%b):a;
function eg(a,b) {
  if (!b) return [a,1n,0n];
  const [g,x,y]=eg(b,a%b);
  return [g,y,x-a/b*y];
}
function inv(a,m) {
  const [g,x]=eg(mod(a,m),m);
  if(g!==1n) throw Error("inverse");
  return mod(x,m);
}
function isqrt(a) {
  let r=1n<<BigInt(Math.ceil(a.toString(2).length/2));
  for (;;) {
    const b=(r+a/r)/2n;
    if (b>=r) return r;
    r=b;
  }
}

const c=21000n,d0=4328n,d1=8288n, X=5n**57000n, s=3n**c+5n**d0;
const x=3n*X/5n+5n,Y=X/100n+19n,P0=prod(ps),baseQ=P0*P0,i0=c/8n%45n;
if (c%8n || d0%216n!==8n || d1%216n!==80n) throw Error("native phase");

for (let i=0;i<ps.length;i++) {
  const p=ps[i],m=ms[i],v=vs[i],g=pow(3n,8n,p);
  let a=g,ord=1n;
  while(a!==1n) { a=a*g%p; ++ord; }
  if(ord!==m || pow(3n,8n*m,p**v)!==1n ||
     pow(3n,8n*m,p**(v+1n))===1n) throw Error("order");
}

for (const ks of [[1n,1n,1n,1n],[2n,1n,1n,1n]]) {
  const U=prod(ps.map((p,i)=>p**ks[i])),W=U*U,Q=W*baseQ,S=s%Q;
  for (const d of [d0,d1]) for(let i=0;i<ps.length;i++) {
    const p=ps[i],m=ms[i],v=vs[i];
    let j=mod(i0,m),order=m;
    if(mod(pow(3n,8n*j,p**v)+pow(5n,d,p**v)-S,p**v))
      throw Error("base");
    for(let k=v+1n;k<=2n*ks[i]+2n;k++) {
      const R=p**k, sol=[];
      for(let z=0n;z<p;z++)
        if(!mod(pow(3n,8n*(j+z*order),R)+pow(5n,d,R)-S,R))
          sol.push(j+z*order);
      if(sol.length!==1) throw Error("lift");
      j=sol[0]; order*=p;
    }
  }
  for(const [r,y] of [[71n,54n],[179n,0n]]) {
    const t=inv(U,216n), a0=t+216n*mod((1n-t)*inv(216n,baseQ),baseQ);
    let a=isqrt((x-s)/W)+1n;
    a+=mod(a0-a,216n*baseQ);
    const b=y?baseQ*y*inv(U*baseQ,4n):216n*baseQ;
    const even=s+W*(a*a+b*b),odd=even+10n*W*216n*inv(216n,baseQ);
    if(gcd(a,b)!==1n || !(x<even&&even<odd&&odd<=x+Y) ||
       even%216n!==r || odd%216n!==r ||
       mod(even-S,Q)!==W || mod(odd-S,Q)!==11n*W)
      throw Error("target");
  }
  console.log(String(W),String(S));
}
