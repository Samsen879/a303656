const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=100000n;
const es=[82231n,102427n,122623n,142819n], vp=[82231n,7879n,2609n,569n];
const data=[
 [204742197,204816885,
  [[109589,172517],[118369,141829],[133633,165553],[143509,179833]],
  [[117329,179897],[152729,189389],[147229,161461],[143291,195047]]],
 [264232420,264251476,
  [[151603,157411],[126107,127343],[155861,163469],[145543,159979]],
  [[119489,143177],[111317,159233],[153059,189851],[157637,170441]]]
];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
const gcd=(a,b)=>b?gcd(b,a%b):a, ceil=(a,b)=>(a+b-1n)/b;
const chi=p=>p%4n===1n?1n:-1n;
function prime(p){
  if(p<2n)return false;
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(y=>(n-y)%16n===4n&&gcd(n-y,35n)===1n);
const fs=es.map(e=>{const a=D*e+w,b=C*e,h=gcd(a,b);return[a/h,b/h]});
const F=(i,z)=>fs[i][0]+fs[i][1]*z;
function cut(intervals,a,b){
  if(a>b)return intervals;
  return intervals.flatMap(([l,r])=>[[l,min(r,a-1n)],[max(l,b+1n),r]]
    .filter(([u,v])=>u<=v));
}
function dyad(l,r,n,out){
  function go(a,b){
    if(r<a||b<l)return;
    if(l<=a&&b<=r){out.push([a,b]);return}
    const m=(a+b)>>1;go(a,m);go(m+1,b);
  }
  go(0,n-1);
}
ck(gcd(D,w)===1n&&D===(20n**2n+43n**2n)*1399n);
for(const [zz,yy,left,right] of data){
  const Z=BigInt(zz),Y=BigInt(yy),k=Y-Z,L=Z-1000n,R=Y+1000n;
  const rows=[left,right].map(row=>row.map(x=>x.map(BigInt)));
  const i=1,p0=rows[0][i][0],r=rows[0][i][1],q=rows[1][i][0];
  const pA=rows[0][0][0],qA=rows[1][0][0];
  ck(0n<k&&k<H&&R-L<pA&&H<qA);
  const g=gcd(F(0,Z),k),m=F(0,Z)/(g*pA),n=F(0,Y)/(g*qA);
  const fixed=rows.flatMap((row,j)=>row.flatMap((pair,h)=>
    j===0&&h===i?[pair[1]]:pair));
  for(const [j,row] of rows.entries()){
    const cof=[];
    for(const [h,[p,r]] of row.entries()){
      const e=es[h], f=F(h,j?Y:Z);
      ck(prime(p)&&prime(r)&&prime(vp[h])&&e%vp[h]===0n&&vp[h]**80n>X);
      ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n);
      ck(gate(4n*D*e+t)&&gate(4n*c*p*r+s)&&(D*e+w)%(11n*c)===0n);
      ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
      ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
      if(h)ck(gcd(p,m*n)===1n);
      cof.push(f/p);
    }
    ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
  }
  ck(new Set(rows.flat(2)).size===16);
  ck(rows[0].every(([p],h)=>abs(p-rows[1][h][0])>200n));
  ck(rows.every(row=>row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
    64n*R<=p*q&&p*q<128n*L))));

  // At X=10^12 the integer cutoffs for a, b and T are all 1.
  const f=F(i,Z),us=rows[0].flatMap(([p],j)=>j===i?[]:[F(j,Z)/p]);
  const opp=rows[0].slice(2).map(a=>a[0]), low=64n*R,high=128n*L;
  const pLo=104001n,pHi=171500n;
  let lo=max(pLo,max(es[i]+1n,max((X-s)/(4n*c*r)+1n,(2n*X-s)/(8n*c*r)+1n)));
  let hi=min(pHi,min(r-1n,(2n*X-s)/(4n*c*r)));
  for(const b of opp){lo=max(lo,ceil(low,b));hi=min(hi,(high-1n)/b)}
  let intervals=lo<=hi?[[lo,hi]]:[];
  intervals=cut(intervals,q-200n,q+200n);
  for(const u of us)intervals=cut(intervals,ceil(f,u+1n),f/(u-1n));
  for(const a of fixed)intervals=cut(intervals,a,a);

  const phase=p=>(D*es[i]+w)/c%W===p*r%W;
  const universe=[],direct=[],compiled=[];
  let bare=0;
  for(let p=pLo;p<=pHi;p++){
    if(!prime(p)||gcd(p,c*w*C*g*m*n)!==1n)continue;
    const a=intervals.some(([l,r])=>l<=p&&p<=r);
    const b=es[i]<p&&p<r&&X<4n*c*p*r+s&&4n*c*p*r+s<=2n*X&&
      8n*c*p*r>2n*X-s&&abs(p-q)>200n&&!fixed.includes(p)&&
      opp.every(v=>low<=p*v&&p*v<high)&&us.every(u=>abs(f-u*p)>p);
    ck(a===b);
    if(b)bare++;
    if(phase(p)){
      universe.push(p);
      if(b){ck(gate(4n*c*p*r+s));direct.push(p)}
    }
  }
  let padded=1;
  while(padded<universe.length)padded*=2;
  const blocks=[];
  for(const [l,r] of intervals){
    const a=universe.findIndex(p=>p>=l),b=universe.findLastIndex(p=>p<=r);
    if(a>=0&&a<=b)dyad(a,b,padded,blocks);
  }
  for(const [a,b] of blocks)compiled.push(...universe.slice(a,b+1));
  ck(direct.join()===compiled.join());
  const actual=direct.filter(p=>f%p===0n);
  ck(actual.join()===p0.toString());
  const sign=rows.flat().reduce((a,[p])=>a*chi(p),1n);
  console.log([zz,bare,direct.join(","),actual.join(","),sign].join(" "));
}
