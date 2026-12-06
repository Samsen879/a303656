const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,K=12n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(x,m)=>(x%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function inv(x,m){
  let a=mod(x,m),b=m,u=1n,v=0n;
  while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
  ck(a===1n);
  return mod(u,m);
}
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const good=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);
  return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(Z<Y&&Y-Z<100000n&&100000n<B[0][0]&&R-L<A[0][0]);
ck(new Set([A,B].flat(2)).size===16);
const g=gcd(F(0,Z),Y-Z),m=F(0,Z)/(g*A[0][0]),n=F(0,Y)/(g*B[0][0]);
for(const [j,row] of [A,B].entries()){
  const cof=[];
  for(const [i,[p,r]] of row.entries()){
    const e=E[i],f=F(i,j?Y:Z);
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
    ck((D*e+w)%(11n*c)===0n&&good(4n*D*e+t)&&good(4n*c*p*r+s));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
    ck(abs(A[i][0]-B[i][0])>200n);
    cof.push(f/p);
  }
  ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
}
ck([A,B].flat().reduce((a,[p])=>a*chi(p),1n)===-1n);

const p=A[1][0],[A2,B2]=forms[2];
for(const [q,y,d] of [[A[2][0],Z,1n],[A[2][0],Z,7486n],[B[2][0],Y,1n]]){
  const k=y-Z,rp=Z%p,rq=y%q;
  let a=mod(d*inv(q,p),p);
  if(2n*a>p)a-=p;
  const b=(a*q-d)/p;
  ck(a*q-b*p===d&&abs(a)>K&&abs(b)>K&&2n*abs(a)<p&&2n*abs(b)<q);
  ck((R-L)*d<=p*q&&gcd(p*q,B2)===1n);
  const U=rp+p*mod((rq-k-rp)*inv(p,q),q),T=B2*(rp+k)+A2;
  const h=mod(T*inv(q,p*B2),p*B2);
  ck((B2*(U+k)+A2)%q===0n&&U===Z);
  ck(mod((B2*(U+k)+A2)/q,p*B2)===h);
  const raw=a*q*B2*(Z-rp)-b*p*B2*(y-rq);
  const switched=d*(B2*y+A2)-d*q*h;
  ck(mod(raw-switched,p*q*B2)===0n);
  const delta=C*E[1]*E[2]*k+w*(E[1]-E[2]);
  ck((delta%p===0n)===(T%p===0n)&&T%p!==0n&&gcd(T,B2)===1n);
  console.log([q,k,d,a,b,T%p,B2/gcd(B2,d),chi(p*q)].join(" "));
}
