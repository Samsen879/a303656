const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,V=84808n,L=Z-1000n,R=L+V;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mod=(a,m)=>(a%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function center(a,m){const x=mod(a,m);return 2n*x>m?x-m:x}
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
const g0=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g0*A[0][0]),n=F(0,Y)/(g0*B[0][0]);

function support(i,p,r){
  const e=E[i];
  return prime(p)&&prime(r)&&e<p&&p<r&&gcd(p*r,c*w)===1n&&
    (D*e+w)/c%W===p*r%W&&gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s;
}
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Y<=R&&0n<Y-Z&&Y-Z<100000n&&2n**50n>X&&2n**40n>X);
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
  const h=center(Z-U,M);
  ck(600000000n<h&&h<1200000000n&&4n*h<M);
  ck(F(1,Z-h)%p===0n&&F(2,Z-h)%q===0n);
  return [h,chi(p*q)];
}
function actual(rows){
  const out=[];
  for(let z=L+1n;z<=R;z++)
    if(rows.every(([i,p])=>F(i,z)%p===0n))out.push(z);
  return out;
}
const left=actual([[0,A[0][0]],[3,A[3][0]]]);
const right=actual(B.map(([p],i)=>[i,p]));
ck(left.length===1&&left[0]===Z&&right.length===1&&right[0]===Y);
ck(V%4n===0n&&mod(2n*(V/4n),V)===V/2n);
console.log([Z,Y,V,2n*(Z-L)].join(" "));

const P=104399n,Q=127921n,[h,sign]=item(P,Q,176699n,164209n);
for(const [p,q,r,u] of [
  [104009n,129841n,172589n,148609n],
  [104009n,128939n,172589n,211811n]
]){
  const [hp,sig]=item(p,q,r,u);
  ck(hp-h>V&&new Set([P,Q,p,q]).size===4);
  const x=Z-h,xp=Z-hp;
  const a=F(1,x),b=F(2,x),ap=F(1,xp),bp=F(2,xp);
  const g1=gcd(a,ap),g2=gcd(b,bp),ell=g1*g2/gcd(g1,g2);
  ck(ell===1n&&gcd(a,bp)===1n&&gcd(b,ap)===1n);
  const den=abs(ap)/(g1*p)*(abs(b)/(g2*Q));
  const det=abs(a)/(g1*P)*(abs(bp)/(g2*q))-den;
  ck(abs(det)**100n>X**55n);
  const ratio=P*(den+det)*1000000n/(Q*den);
  ck(800000n<=ratio&&ratio<810000n);
  const arg=mod(2n*L-x-xp+2n*(Z-L),V);
  ck(x<L&&xp<L&&arg===mod(h+hp,V)&&6n*abs(center(arg,V))<V);
  console.log([hp,ell,det,ratio,arg,sign*sig].join(" "));
}
