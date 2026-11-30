const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n,V=R-L;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ok(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(x,m)=>(x%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function inv(x,m){
  let a=mod(x,m),b=m,u=1n,v=0n;
  while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
  ok(a===1n);
  return mod(u,m);
}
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
const root=(i,p)=>mod(-(D*E[i]+w)*inv(C*E[i],p),p);
const lo=64n*R,hi=128n*L;
ok(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ok(V<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
ok(new Set([A,B].flat(2)).size===16&&2n**50n>X&&2n**40n>X);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);

function support(i,p,r){
  const e=E[i];
  return prime(p)&&prime(r)&&e<p&&p<r&&gcd(p*r,c*w)===1n&&
    (D*e+w)/c%W===p*r%W&&good(4n*c*p*r+s)&&8n*c*p*r>2n*X-s;
}
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ok(prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ok((D*e+w)%(11n*c)===0n&&good(4n*D*e+t));
    ok((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ok(support(i,p,r)&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ok(abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ok(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ok(row.slice(0,2).every(([a])=>row.slice(2).every(([b])=>lo<=a*b&&a*b<hi)));
}
const frozen=[A[0],A[3],...B].flat();
function options(i,r){
  const fixed=A[i===1?3:0][0],out=[];
  for(let p=104001n;p<=171500n;p++){
    if(p>=r||p<=E[i]||gcd(p,m*n*C*c*w)!==1n||frozen.includes(p))continue;
    if(!support(i,p,r)||abs(p-B[i][0])<=200n||p*fixed<lo||p*fixed>=hi)continue;
    if([0,3].some(j=>abs(F(i,Z)-p*(F(j,Z)/A[j][0]))<=p))continue;
    out.push(p);
  }
  return out;
}
function center(a,m){
  const x=mod(a,m);
  return 2n*x>m?x-m:x;
}
function kernel(p,q){
  const m=p*q,a=root(1,p),b=root(2,q);
  const U=a+p*mod((b-a)*inv(p,q),q);
  const h=center(Z-U,m),d=m/V;
  ok(d*V<=m&&(d+1n)*V>m);
  ok(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  ok((h===0n)===(F(1,Z)%p===0n&&F(2,Z)%q===0n));
  return [m,h,d];
}
const p0=A[1][0],q0=A[2][0],[m0,h0,d0]=kernel(p0,q0);
ok(h0===0n);
console.log([p0,q0,h0,2n*d0,m0].join(" "));

const r=138647n,u=138637n;
ok(r!==u&&!frozen.includes(r)&&!frozen.includes(u));
const P=options(1,r).filter(p=>p!==u),Q=options(2,u).filter(q=>q!==r);
const mass=new Map();
for(const p of P)for(const q of Q){
  if(p===q||p*q<lo||p*q>=hi||abs(F(1,Z)*q-F(2,Z)*p)<=p*q)continue;
  const [,h,d]=kernel(p,q);
  ok(h!==0n&&d>0n);
  mass.set(h,(mass.get(h)||0n)+chi(p*q));
}
ok(mass.size===5);
const p=136403n,q=138517n,[M,h,d]=kernel(p,q);
ok(P.includes(p)&&Q.includes(q)&&600000000n<h&&h<=1200000000n&&4n*h<M);
const pp=center(h,p),qq=center(h,q),notch=abs(center(2n*h,V));
ok(abs(pp)<V&&abs(qq)<V&&h>V&&25n*notch<V);
ok(mass.get(h)===-1n&&!mass.has(h+V/2n)&&!mass.has(h-V/2n));
console.log([p,q,h,d,pp,qq,notch,mass.get(h),mass.get(h+V/2n)||0n].join(" "));
