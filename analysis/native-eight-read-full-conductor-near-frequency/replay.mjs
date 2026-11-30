const X=10n**12n, s=3n**3n+5n, t=3n**11n+5n**9n, w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,d=1399n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const a=204742197n,b=204816885n,k=b-a,L=a-1000n,R=b+1000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
const AA=[[121013n,141941n],...A.slice(1)], BB=[[114041n,148913n],...B.slice(1)];

function ck(b){if(!b)throw Error("check")}
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
const prod=x=>x.reduce((a,b)=>a*b,1n);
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
function crt(res){
  let u=0n,m=1n;
  for(const [r,p] of res){u+=m*mod((r-u)*inv(m,p),p);m*=p}
  return [u,m];
}
function frame(left,right,expected){
  const rows=[left,right], Y=[a,b], ps=rows.flat().map(([p])=>p);
  ck(new Set(ps).size===8&&L<a&&b<=R&&b-a===k);
  ck(ps.slice(0,4).every((p,i)=>(p-ps[i+4])**2n>200n**2n));
  const read=[], roots=[];
  for(const [j,row] of rows.entries()){
    ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
      64n*R<=p*q&&p*q<128n*L)));
    const rr=[];
    for(const [i,[p,r]] of row.entries()){
      const e=E[i];
      ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
      ck(e<p&&p<r&&gcd(p*r,c*w)===1n);
      ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
      ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
      ck(mod((D*e+w)/c-p*r,W)===0n&&p%4n===r%4n);
      ck(gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s);
      const x=root(i,p);
      rr.push([x,p]);
      read.push(BigInt((Y[j]-x)%p===0n));
    }
    roots.push(crt(rr));
  }
  const n=read.reduce((a,b)=>a+b,0n), sig=prod(ps)%4n===1n?1n:-1n;
  const primitive=sig*prod(read.map((z,i)=>ps[i]*z-1n));
  const folded=sig*prod(roots.flatMap(([u],j)=>rows[j].map(([p])=>
    p*BigInt((Y[j]-u)%p===0n)-1n)));
  let lower=0n;
  for(let mask=0;mask<255;mask++){
    lower+=sig*prod(read.map((z,i)=>(mask>>i)&1 ? ps[i]*z-1n : 1n));
  }
  ck(n===expected&&primitive===folded);
  ck(primitive+lower===sig*prod(ps)*prod(read));
  if(n===8n)ck(roots.every(([u],j)=>u===Y[j]));
  console.log([n,sig*prod(read),primitive>0n?1n:-1n,
               ...roots.map(x=>x[1])].map(String).join(" "));
}
ck(D===(20n**2n+43n**2n)*d&&gcd(D,w)===1n);
frame(A,B,8n);
frame(AA,BB,6n);
ck(root(0,AA[0][0])===(a+77n)%AA[0][0]);
ck(root(0,BB[0][0])===(b+77n)%BB[0][0]);
