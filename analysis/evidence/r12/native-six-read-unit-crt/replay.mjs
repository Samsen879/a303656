const X=10n**12n,s=3n**3n+5n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,d=1399n,H=100000n;
const es=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const cases=[
 [204742197,204816885,
  [[109589,172517],[118369,141829],[133633,165553],[143509,179833]],
  [[117329,179897],[152729,189389],[147229,161461],[143291,195047]],-1],
 [264232420,264251476,
  [[151603,157411],[126107,127343],[155861,163469],[145543,159979]],
  [[119489,143177],[111317,159233],[153059,189851],[157637,170441]],1]
];
function ck(x){if(!x)throw Error("check")}
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
const abs=a=>a<0n?-a:a,prod=a=>a.reduce((b,c)=>b*c,1n);
function inv(a,m){
  let b=m,x=1n,y=0n;a=mod(a,m);
  while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}
  ck(a===1n);
  return mod(x,m);
}
function prime(n){
  if(n<2n)return false;
  for(let j=2n;j*j<=n;j++)if(n%j===0n)return false;
  return true;
}
const chi=n=>n%4n===1n?1:-1;
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const fs=es.map(e=>{
  const a=D*e+w,b=C*e,h=gcd(a,b);return [a/h,b/h];
});
const [A,B]=fs[0],F=(i,z)=>fs[i][0]+fs[i][1]*z;
const root=p=>mod(-A*inv(B,p),p);
ck(D===(20n**2n+43n**2n)*d&&gcd(D,w)===1n&&B%4n===0n);

for(const [z0,y0,left,right,sign] of cases){
  const Z=BigInt(z0),Y=BigInt(y0),k=Y-Z,L=Z-1000n,R=Y+1000n;
  const rows=[left,right].map(row=>row.map(pair=>pair.map(BigInt)));
  const p=rows[0][0][0],q=rows[1][0][0];
  ck(new Set(rows.flat(2)).size===16&&R-L<p&&0n<k&&k<H&&H<q);
  ck(L+1n+mod(root(p)-L-1n,p)===Z&&mod(root(q)-Z,q)===k);
  const g=gcd(F(0,Z),k),j=k/g,m=F(0,Z)/(g*p),n=F(0,Y)/(g*q),x=m*p;
  ck(gcd(m*p,n*q)===1n&&n*q-x===B*j&&chi(p*q)===chi(m*n));
  let u=0n,S=1n;
  for(const [tau,row] of rows.entries()){
    const z=tau?Y:Z,cof=[];
    for(const [i,[ell,r]] of row.entries()){
      const e=es[i],ff=F(i,z);
      ck(prime(ell)&&prime(r)&&prime(v[i])&&e%v[i]===0n&&v[i]**80n>X);
      ck(e<ell&&ell<r&&gcd(ell*r,c*w)===1n&&gate(4n*D*e+t));
      ck((D*e+w)%(11n*c)===0n&&(D*e+w)/c%W===ell*r%W);
      ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n&&8n*c*ell*r>2n*X-s);
      ck(gate(4n*c*ell*r+s)&&chi(ell)===chi(r)&&ff%ell===0n);
      cof.push(ff/ell);
      if(i===0)continue;
      ck(C*es[0]*e>abs(w*(es[0]-e))&&gcd(ell,m*n*g*B*p*q)===1n);
      const [a,b]=fs[i];
      const h=mod((A-B*a*inv(b,ell))*inv(g,ell)-BigInt(tau)*B*j,ell);
      ck(h===mod(x,ell)&&mod(n*q-h-B*j,ell)===0n);
      ck(h!==0n&&mod(h+B*j,ell)!==0n);
      u+=S*mod((h-u)*inv(S,ell),ell);
      S*=ell;
    }
    ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>2n)));
    ck(row.slice(0,2).every(([a])=>row.slice(2).every(([b])=>
      64n*R<=a*b&&a*b<128n*L)));
  }
  ck(rows[0].every(([a],i)=>abs(a-rows[1][i][0])>200n));
  ck(chi(prod(rows.flat().map(([p])=>p)))===sign);
  ck(mod(x,S)===u&&gcd(S,m*n*B)===1n);
  console.log([Z,k,g,chi(p*q),sign,S,u].join(" "));
}
