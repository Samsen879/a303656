const X=10n**12n,s=3n**3n+5n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,d=1399n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const A=[[141131n,163403n],[133013n,162017n],[133033n,162553n],[143053n,153649n]];
const B=[[132313n,135841n],[135007n,174763n],[135017n,152777n],[144451n,168127n]];
const L=249000000n,R=257000000n,V=R-L,H=500n;
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
const abs=x=>x<0n?-x:x;
function ck(x){if(!x)throw Error("check")}
function inv(a,m){
  let b=m,x=1n,y=0n;
  a=mod(a,m);
  while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);
  return mod(x,m);
}
function prime(n){
  if(n<2n)return false;
  for(let j=2n;j*j<=n;j++)if(n%j===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(l=>(n-l)%16n===4n&&gcd(n-l,35n)===1n);
const root=(i,p)=>mod(-(D*E[i]+w)*inv(C*E[i],p),p);
function crt(row){
  let u=0n,m=1n;
  for(const [i,[p]] of row.entries()){
    u+=m*mod((root(i,p)-u)*inv(m,p),p);m*=p;
  }
  return [u,m];
}
ck(D===(20n**2n+43n**2n)*d&&gcd(D,w)===1n);
ck(new Set([A,B].flat(2)).size===16);
for(const row of [A,B]){
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
  for(const [i,[p,r]] of row.entries()){
    const e=E[i];
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&abs(A[i][0]-B[i][0])>600n);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
    ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
    ck(mod((D*e+w)/c-p*r,W)===0n&&p%4n===r%4n);
    ck(gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s);
  }
}
const p=A[0][0],q=B[0][0],[U,M]=crt(A),[T,N]=crt(B);
ck(H<p&&H<q&&2n*(V-1n)*(H-2n)<p*q);
const pts=[];
for(let z=L+1n+mod(root(0,p)-L-1n,p);z<=R;z+=p){
  const k=mod(root(0,q)-z,q);
  if(k>0n&&k<H&&z+k<=R)pts.push([z,k]);
}
ck(pts.length===4&&pts.every(([z,k],i)=>
  z===250647624n+BigInt(i)*15n*p&&k===40n+43n*BigInt(i)));

const dd=-16n*(M/p),ff=15n*(N/q);
let f=-(ff/2n);
while(gcd(abs(f),N)!==1n||gcd(abs(f+ff),N)!==1n)f++;
let a=-f*M/N;
while(gcd(abs(a),M)!==1n||gcd(abs(a+dd),M)!==1n)a++;
for(const [i,j] of [[a,f],[a+dd,f+ff]]){
  ck(32n*H*abs(j)<=N&&32n*V*abs(i*N+j*M)<=M*N);
}
for(const [z,k] of pts){
  ck(mod(dd*(z-U),M)===0n&&mod(ff*(z+k-T),N)===0n);
}
const hits=pts.map(([z,k])=>[A,B].flatMap((row,j)=>
  row.map(([p],i)=>Number((z+BigInt(j)*k-root(i,p))%p===0n)))
  .reduce((a,b)=>a+b));
ck(hits.every(n=>n===2));
console.log(pts.map(x=>x.join(",")).join(" "));
console.log(M*N%4n===1n?1:-1,hits.join(","));
console.log([a,f,a+dd,f+ff].join(" "));
