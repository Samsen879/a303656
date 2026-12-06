const X=10n**12n,s=3n**3n+5n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,d=1399n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
const L=204741197n,R=204817885n,H=75000n,V=R-L;
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
const prod=x=>x.reduce((a,b)=>a*b,1n),abs=x=>x<0n?-x:x;
function ck(x){if(!x)throw Error("check")}
function inv(a,m){
  let b=m,x=1n,y=0n;a=mod(a,m);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);return mod(x,m);
}
function prime(n){
  if(n<2n)return false;
  for(let j=2n;j*j<=n;j++)if(n%j===0n)return false;
  return true;
}
const chi=n=>n%4n===1n?1n:-1n;
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(l=>(n-l)%16n===4n&&gcd(n-l,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;
function support(row){
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
  for(const [i,[p,r]] of row.entries()){
    const e=E[i];
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t));
    ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
    ck(mod((D*e+w)/c-p*r,W)===0n&&p%4n===r%4n);
    ck(gate(4n*c*p*r+s)&&8n*c*p*r>2n*X-s);
  }
}
ck(D===(20n**2n+43n**2n)*d&&gcd(D,w)===1n&&gcd(E[0],w)===1n);
support(A);
for(const [row,expected] of [[B,8],[[[114041n,148913n],...B.slice(1)],5]]){
  support(row);
  ck(new Set([A,row].flat(2)).size===16);
  ck(A.every(([p],i)=>abs(p-row[i][0])>200n));
  const p=A[0][0],q=row[0][0],[a,b]=forms[0];
  const rp=mod(-a*inv(b,p),p),rq=mod(-a*inv(b,q),q),pts=[];
  for(let Z=L+1n+mod(rp-L-1n,p);Z<=R;Z+=p){
    const k=mod(rq-Z,q);
    ck(H<p&&H<q);
    if(k>0n&&k<H&&Z+k<=R)pts.push([Z,k]);
  }
  ck(pts.length===1);
  const [[Z,k]]=pts,Y=Z+k;
  const g=gcd(F(0,Z),k),m=F(0,Z)/(g*p),n=F(0,Y)/(g*q),j=k/g;
  ck(gcd(F(0,Z),F(0,Y))===g&&gcd(m*p,n*q)===1n&&n*q-m*p===b*j);
  ck((g*m*p-a)/b===Z&&g*m*n>V&&gcd(g*m*n,b)===1n);
  ck(mod(p+b*j*inv(m,n),n)===0n&&mod(g*m*p-a,b)===0n);
  ck(b%4n===0n&&a%2n===1n&&chi(p*q)===chi(m*n));
  let hits=0;
  for(const [rs,z] of [[A,Z],[row,Y]]){
    const cof=rs.map(([p],i)=>{const f=F(i,z);hits+=Number(f%p===0n);return f/p});
    if(expected===8)for(let i=0;i<4;i++)for(let h=i+1;h<4;h++)
      ck(gcd(cof[i],cof[h])===1n&&abs(cof[i]-cof[h])>2n);
  }
  ck(hits===expected);
  const sign=hits===8?chi(prod([A,row].flat().map(([p])=>p))):0n;
  console.log([Z,k,hits,sign,g,m,n,g*m*n].join(" "));
}
