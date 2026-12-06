const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,K=12n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n,V=R-L;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(x,m)=>(x%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const good=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const F=(i,z)=>{
  const a=D*E[i]+w,b=C*E[i];
  return (a+b*z)/gcd(a,b);
};
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(K**100n<=X**9n&&X**9n<(K+1n)**100n&&2n**50n>X&&2n**40n>X);
ck(V<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
ck(new Set([A,B].flat(2)).size===16);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z),cls=(D*e+w)/c%W;
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ck((D*e+w)%(11n*c)===0n&&good(4n*D*e+t)&&good(4n*c*p*r+s));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck(p*r%W===cls&&cls%4n===1n&&chi(p)===chi(r));
    ck(8n*c*p*r>2n*X-s&&abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
}

const p0=A[1][0],q0=A[2][0];
for(const [p,q,z,y,u,v,h,hit] of [
  [p0,q0,Z,Z,1n,1n,13n,true],
  [p0,q0,Z,Z,1n,1n,14n,false],
  [p0,q0,Z,Z,8n,9n,2n,true],
  [p0,B[2][0],Z,Y,4n,5n,4n,true]
]){
  const a=h*u,b=h*v,d=a*q-b*p,r=z%p,t=y%q;
  ck(gcd(u,v)===1n&&u<=K&&v<=K&&a>K&&b>K&&2n*a<p&&2n*b<q);
  ck((V*abs(d)<=p*q)===hit);
  const phase=a*q*(z-r)-b*p*(y-t);
  ck(phase===d*z-b*p*(y-z)-a*q*r+b*p*t&&mod(phase,p*q)===0n);
  console.log([a,b,d,Number(hit)].join(" "));
}

ck(4459n*q0-5034n*p0===1n&&50000n*V<p0*q0&&100000n<p0);
let count=0,high=0,best=p0;
for(let d=25000n;d<=50000n;d++)if(prime(d)){
  count++;
  let a=mod(4459n*d,p0);
  if(2n*a>p0)a-=p0;
  const b=(a*q0-d)/p0;
  ck(a*q0-b*p0===d&&2n*abs(a)<p0&&2n*abs(b)<q0);
  if(abs(a)<=K||abs(b)<=K)continue;
  ck(gcd(abs(a),abs(b))===1n);
  const r=abs(a)>abs(b)?abs(a):abs(b);
  if(r<best)best=r;
  high++;
}
const sig=[A,B].flat().reduce((a,[p])=>a*chi(p),1n);
console.log([V,sig,count,high,best].join(" "));
