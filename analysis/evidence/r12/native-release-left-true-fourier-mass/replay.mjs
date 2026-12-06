const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=30000n;
const Y=204816885n,R=Y+1000n,V=400000n,L=R-V,T=600000000n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
const parts=[
  [[104399n,176699n],[127921n,164209n]],
  [[104009n,172589n],[129841n,148609n]]
];
const x=204742197n-607180377n,xp=204742197n-1156051911n;
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mod=(a,m)=>(a%m+m)%m,chi=p=>p%4n===1n?1n:-1n;
function prime(p){
  if(p<2n)return false;
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const forms=E.map(e=>{
  const a=D*e+w,b=C*e,g=gcd(a,b);return [a/g,b/g];
});
const F=(i,z)=>forms[i][0]+forms[i][1]*z;

function checkRow(row,z,anchorProduct){
  for(const [i,[p,r]] of row.entries()){
    const e=E[i];
    ck(prime(p)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
    ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&F(i,z)!==0n);
    ck((D*e+w)%(11n*c)===0n&&gate(4n*D*e+t)&&gate(4n*c*p*r+s));
    ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
    ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
    if(i>0)ck(gcd(p,anchorProduct)===1n);
    for(let j=0;j<i;j++){
      const q=row[j][0];
      ck(gcd(F(i,z),F(j,z))===1n&&abs(F(i,z)*q-F(j,z)*p)>p*q);
    }
  }
  ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L)));
}
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n);
ck(2n**50n>X&&2n**40n>X&&2n**80n>X&&12n*H<V&&L<Y&&Y<=R);
const ks=[];
for(const [z,p,r,q,u] of [
  [204805393n,150827n,181499n,144779n,154823n],
  [204788211n,157189n,184837n,160877n,165041n]
]){
  const k=Y-z,g=gcd(F(0,z),k),p0=B[0][0],m=F(0,z)/(g*p),n=F(0,Y)/(g*p0);
  ck(L<z&&z<Y&&0n<k&&k<H&&H<p0&&g===1n);
  ck(F(0,z)%p===0n&&F(3,z)%q===0n&&gcd(m*p,n*p0)===1n);
  ck(B.every(([l],i)=>F(i,Y)%l===0n));
  let count=0;
  for(let zz=L+1n+mod(z-L-1n,p);zz<=R;zz+=p){
    const j=mod(Y-zz,p0);
    if(0n<j&&j<H&&zz+j<=R)count++;
  }
  ck(count===1&&chi(p*q)===1n);
  for(const [j,part] of parts.entries()){
    const row=[[p,r],...part,[q,u]];
    ck(new Set([row,B].flat(2)).size===16);
    ck(row.every(([l],i)=>abs(l-B[i][0])>200n));
    checkRow(row,z,m*n);
    checkRow(B,Y,m*n);
    const a=j?xp:x,[l,b]=part.map(([p])=>p),h=z-a,M=l*b;
    ck(F(1,a)%l===0n&&F(2,a)%b===0n&&T<h&&h<2n*T&&4n*h<M);
    // This integer arc certifies sin((2 floor(M/V)+1) pi h/M) > sin(pi h/M).
    const ph=mod((2n*(M/V)+1n)*h,2n*M);
    ck(h<ph&&ph<M-h);
  }
  const [p1,q1]=parts[0].map(([l])=>l),[p2,q2]=parts[1].map(([l])=>l);
  ck(new Set([p1,q1,p2,q2]).size===4&&abs(x-xp)>V);
  const a=F(1,x),b=F(2,x),ap=F(1,xp),bp=F(2,xp);
  ck([gcd(a,ap),gcd(b,bp),gcd(a,bp),gcd(b,ap)].every(g=>g===1n));
  const U=abs(a)/p1*(abs(bp)/q2),U1=abs(ap)/p2*(abs(b)/q1);
  ck(abs(U-U1)**100n>X**55n);
  const ratio=p1*U*1000000n/(q1*U1);
  ck(800000n<=ratio&&ratio<810000n);
  const sig=chi(p1*q1*p2*q2);
  ck(sig===-1n&&mod(2n*(z-L),V)===mod(2n*(Y-L)-2n*k,V));
  console.log([z,k,count,p,q,ratio,mod(2n*(z-L),V),sig,r*u].join(" "));
  ks.push(k);
}
ck(12n*abs(ks[0]-ks[1])<V);
ck([x,xp].every(a=>0n<(Y-a)%V&&(Y-a)%V<V/2n));
console.log([V,H,mod(2n*(Y-L),V),2n*abs(ks[0]-ks[1])].join(" "));
