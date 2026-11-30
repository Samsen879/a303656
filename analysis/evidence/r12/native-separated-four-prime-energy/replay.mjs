const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,V=84808n,R=L+V,step=V/2n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,b)=>(a%b+b)%b,chi=p=>p%4n===1n?1n:-1n;
function inv(a,b){
  const m=b;let x=1n,y=0n;
  a=mod(a,b);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);
  return mod(x,m);
}
function prime(p){
  if(p<2n)return false;
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const F=(i,z)=>{
  const a=D*E[i]+w,b=C*E[i];
  return (a+b*z)/gcd(a,b);
};
const root=(i,p)=>mod(-(D*E[i]+w)*inv(C*E[i],p),p);
const lo=64n*R,hi=128n*L;
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Y<=R&&Z<Y&&Y-Z<100000n&&V<A[0][0]&&100000n<B[0][0]);
ck(2n**50n>X&&2n**40n>X);

function support(i,p,r){
  const e=E[i];
  return prime(p)&&prime(r)&&e<p&&p<r&&gcd(p*r,c*w)===1n&&
    (D*e+w)/c%W===p*r%W&&gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s;
}
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ck(prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck(support(i,p,r)&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    cof.push(f/p);
  }
  ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ck(row.slice(0,2).every(([a])=>row.slice(2).every(([b])=>lo<=a*b&&a*b<hi)));
}
const frozen=[A[0],A[3],...B].flat();
function item(p,q,r,u){
  ck(new Set([...frozen,p,q,r,u]).size===16);
  ck(support(1,p,r)&&support(2,q,u)&&gcd(p*q,m*n)===1n);
  ck(abs(p-B[1][0])>200n&&abs(q-B[2][0])>200n);
  for(const [i,l] of [[1,p],[2,q]])
    for(const j of [0,3])
      ck(abs(F(i,Z)-l*(F(j,Z)/A[j][0]))>l);
  const M=p*q;
  ck([M,p*A[3][0],q*A[0][0]].every(x=>lo<=x&&x<hi));
  ck(abs(F(1,Z)*q-F(2,Z)*p)>M);
  const a=root(1,p),b=root(2,q),U=a+p*mod((b-a)*inv(p,q),q);
  let h=mod(Z-U,M);
  if(2n*h>M)h-=M;
  ck(600000000n<h&&h<1200000000n&&4n*h<M);
  ck(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  return [h,chi(p*q),r*u];
}

const a=item(104399n,127921n,176699n,164209n);
const b=item(104231n,126461n,164771n,162629n);
const u=item(136403n,138517n,138647n,138637n);
ck(b[0]-a[0]===step&&a[0]%V<step&&u[0]%V>=step);
ck(a[1]===-1n&&b[1]===-1n&&u[1]===-1n);
const primes=[];
for(let p=104001n;p<=171500n;p++)if(prime(p))primes.push(p);
for(const h of [u[0]-step,u[0]+step])
  for(const i of [1,2])ck(primes.every(p=>F(i,Z-h)%p!==0n));

for(const row of [a,b,u])console.log(row.join(" "));
console.log([V,step,a[2]-b[2],a[2]*b[2]].join(" "));
console.log([u[0]-step,u[0]+step,0,0].join(" "));
