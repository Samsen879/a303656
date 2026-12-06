const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,M=1000003n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ok(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,p)=>(a%p+p)%p,chi=p=>p%4n===1n?1n:-1n;
function inv(x,p){
  let b=p,a=mod(x,p),u=1n,v=0n;
  while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
  ok(a===1n);
  return mod(u,p);
}
function prime(p){
  if(p<2n)return false;
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return true;
}
const good=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(y=>(n-y)%16n===4n&&gcd(n-y,35n)===1n);
const F=(i,z)=>{
  const a=D*E[i]+w,b=C*E[i];
  return (a+b*z)/gcd(a,b);
};
const lo=64n*R,hi=128n*L;
ok(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ok(R-L<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
ok(new Set([A,B].flat(2)).size===16&&2n**50n>X&&2n**40n>X);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);

for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ok(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ok(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ok((D*e+w)%(11n*c)===0n&&good(4n*D*e+t)&&good(4n*c*p*r+s));
    ok((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ok((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ok(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ok(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>lo<=p*q&&p*q<hi)));
}

const P=104001n,Q=171500n,Rmax=(2n*X-s)/(4n*c*P);
const bad=[A[0],A[2],A[3],...B].flat(),i=1,e=E[i],f=F(i,Z);
const a=(D*e+w)/c%W;
const cof=[0,2,3].map(j=>F(j,Z)/A[j][0]);
const opp=A.slice(2).map(x=>x[0]);
const sieve=new Uint8Array(Number(Rmax)+1).fill(1);
sieve[0]=sieve[1]=0;
for(let p=2;p*p<sieve.length;p++)if(sieve[p])
  for(let q=p*p;q<sieve.length;q+=p)sieve[q]=0;
const isPrime=p=>p>=2n&&p<=Rmax&&!!sieve[Number(p)];
ok(prime(M)&&M>Rmax&&a%4n===1n);
const pbase=p=>isPrime(p)&&e<p&&gcd(p,c*w*C*m*n)===1n&&!bad.includes(p)&&
  abs(p-B[i][0])>200n&&opp.every(q=>lo<=p*q&&p*q<hi)&&
  cof.every(u=>abs(f-u*p)>p);
const rbase=r=>isPrime(r)&&gcd(r,W*c*w)===1n&&!bad.includes(r);
const viable=(p,r)=>p<r&&good(4n*c*p*r+s)&&8n*c*p*r>2n*X-s&&p*r%W===a;

const byP=[],byR=[];
for(let p=P;p<=Q;p++)if(pbase(p)){
  const l=p+1n,rr=mod(a*inv(p,W),W);
  for(let r=l+mod(rr-l,W);r<=Rmax;r+=W)
    if(rbase(r)&&viable(p,r))byP.push([p,r]);
}
for(let r=P+1n;r<=Rmax;r++)if(rbase(r)){
  const pp=mod(a*inv(r,W),W);
  for(let p=P+mod(pp-P,W);p<=Q&&p<r;p+=W)
    if(pbase(p)&&viable(p,r))byR.push([p,r]);
}
const key=rows=>rows.map(a=>a.join(",")).sort().join(";");
ok(key(byP)===key(byR));
function tally(rows){
  let plus=0,minus=0,total=0n;
  for(const [p,r] of rows){
    ok(chi(p)===chi(r));
    if(chi(p)===1n)plus++;else minus++;
    total=mod(total+chi(p)*inv(p*r,M),M);
  }
  return [plus,minus,total];
}
const fixed=byP.filter(([,r])=>r===A[i][1]);
const hit=byP.filter(([p])=>f%p===0n);
ok(fixed.length===1&&fixed[0][0]===A[i][0]);
ok(hit.some(([p,r])=>p===A[i][0]&&r===A[i][1]));
for(const rows of [byP,fixed,hit])console.log(tally(rows).join(" "));
