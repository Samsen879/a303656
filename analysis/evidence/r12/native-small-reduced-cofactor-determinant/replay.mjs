const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,V=84808n,R=L+V;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=a=>a<0n?-a:a,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mod=(a,m)=>(a%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function inv(a,m){
  let x=1n,y=0n,b=m;a=mod(a,m);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);
  return mod(x,m);
}
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;
const root=(i,p)=>mod(-forms[i][0]*inv(forms[i][1],p),p);
const lo=64n*R,hi=128n*L;
const g0=gcd(F(0,Z),Y-Z);
const m=F(0,Z)/(g0*A[0][0]),n=F(0,Y)/(g0*B[0][0]);
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Y<=R&&V<A[0][0]&&0n<Y-Z&&Y-Z<100000n&&100000n<B[0][0]);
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
    for(const j of [0,3])ck(abs(F(i,Z)-l*(F(j,Z)/A[j][0]))>l);
  const M=p*q;
  ck([M,p*A[3][0],q*A[0][0]].every(x=>lo<=x&&x<hi));
  ck(abs(F(1,Z)*q-F(2,Z)*p)>M);
  const a=root(1,p),b=root(2,q),U=a+p*mod((b-a)*inv(p,q),q);
  let h=mod(Z-U,M);
  if(2n*h>M)h-=M;
  ck(600000000n<h&&h<1200000000n&&4n*h<M);
  ck(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  return [h,chi(p*q)];
}

const P=104399n,Q=127921n,[h,sign]=item(P,Q,176699n,164209n);
for(const [p,q,r,u] of [
  [104033n,126433n,145637n,133873n],
  [104033n,127207n,145637n,204487n]
]){
  const [hp,sig]=item(p,q,r,u),delta=hp-h;
  ck(delta>V&&new Set([P,Q,p,q]).size===4);
  ck([h,hp].every(x=>0n<x%V&&x%V<V/2n));
  const a=F(1,Z-h),b=F(2,Z-h),ap=F(1,Z-hp),bp=F(2,Z-hp);
  const g1=gcd(a,ap),g2=gcd(b,bp);
  ck(g1===17n&&g2===1n&&delta%17n===0n);
  const a0=abs(a)/(g1*P),b0=abs(b)/(g2*Q);
  const a1=abs(ap)/(g1*p),b1=abs(bp)/(g2*q);
  ck(gcd(a0,a1)===1n&&gcd(b0,b1)===1n);
  const det=a0*b1-b0*a1,d=gcd(a0,b0);
  ck(det%d===0n&&a0*(b1+b0/d)-b0*(a1+a0/d)===det);
  const common=gcd(g1*a1,g2*b1),period=g1*g2*a1*b1/common;
  ck(period>1200000000n&&abs(det)>100000000n);
  console.log([h,hp,g1,g2,det,common,sign*sig].join(" "));
}
