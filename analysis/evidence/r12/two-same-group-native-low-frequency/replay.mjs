const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=100000n,K=12n;
const es=[82231n,102427n,122623n,142819n],vp=[82231n,7879n,2609n,569n];
const data=[
 [204742197,204816885,
  [[109589,172517],[118369,141829],[133633,165553],[143509,179833]],
  [[117329,179897],[152729,189389],[147229,161461],[143291,195047]]],
 [264232420,264251476,
  [[151603,157411],[126107,127343],[155861,163469],[145543,159979]],
  [[119489,143177],[111317,159233],[153059,189851],[157637,170441]]]
];
function ck(x){if(!x)throw Error("check")}
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):a;
const chi=p=>p%4n===1n?1n:-1n,ceil=(a,b)=>(a+b-1n)/b;
function prime(p){
  if(p<2n)return false;
  for(let a=2n;a*a<=p;a++)if(p%a===0n)return false;
  return true;
}
const gate=n=>X<n&&n<=2n*X&&n%216n===4n&&
  [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n);
const fs=es.map(e=>{const a=D*e+w,b=C*e,h=gcd(a,b);return[a/h,b/h]});
const F=(i,z)=>fs[i][0]+fs[i][1]*z;
const Pmin=104001n,Pmax=171500n;
ck(K**100n<=X**9n&&X**9n<(K+1n)**100n&&2n**50n>X&&2n**40n>X);
ck(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n&&es.every(e=>gcd(e,w)===1n));

for(const [z0,y0,A,B] of data){
  const Z=BigInt(z0),Y=BigInt(y0),L=Z-1000n,R=Y+1000n,k=Y-Z;
  const rows=[A,B].map(a=>a.map(b=>b.map(BigInt)));
  const anchors=rows.map(a=>a[0][0]);
  ck(0n<k&&k<H&&H<anchors[1]&&R-L<anchors[0]);
  ck(new Set(rows.flat(2)).size===16);
  ck(rows[0].every(([p],i)=>abs(p-rows[1][i][0])>200n));
  const g=gcd(F(0,Z),k),m=F(0,Z)/(g*anchors[0]),n=F(0,Y)/(g*anchors[1]);
  ck(gcd(m*anchors[0],n*anchors[1])===1n);

  for(const [j,row] of rows.entries()){
    const cof=[];
    for(const [i,[p,r]] of row.entries()){
      const e=es[i],f=F(i,j?Y:Z);
      ck(prime(p)&&prime(r)&&prime(vp[i])&&e%vp[i]===0n&&vp[i]**80n>X);
      ck(e<p&&p<r&&gcd(p*r,c*w)===1n&&f%p===0n&&(!i||gcd(p,m*n)===1n));
      ck(gate(4n*D*e+t)&&gate(4n*c*p*r+s)&&(D*e+w)%(11n*c)===0n);
      ck((D*e+w)/c%W===p*r%W&&8n*c*p*r>2n*X-s&&chi(p)===chi(r));
      ck((1399n*e)**3n>X**2n&&(1399n*e)**10n<=X**7n);
      cof.push(f/p);
    }
    ck(cof.every((a,i)=>cof.slice(i+1).every(b=>gcd(a,b)===1n&&abs(a-b)>1n)));
    ck(row.slice(0,2).every(([p])=>row.slice(2).every(([q])=>
      64n*R<=p*q&&p*q<128n*L)));
  }

  const fixed=rows[0].slice(0,2).concat(rows[1]).flat()
    .concat(rows[0].slice(2).map(x=>x[1]));
  const bases=[];
  for(const i of [2,3]){
    const r=rows[0][i][1],pOther=rows[1][i][0],out=[];
    for(let p=Pmin;p<=Pmax;p++){
      if(es[i]>=p||p>=r||fixed.includes(p)||abs(p-pOther)<=200n)continue;
      if(gcd(p,c*w*C*m*n)!==1n||!prime(p))continue;
      if(!gate(4n*c*p*r+s)||8n*c*p*r<=2n*X-s||(D*es[i]+w)/c%W!==p*r%W)continue;
      if(rows[0].slice(0,2).some(([q])=>p*q<64n*R||128n*L<=p*q))continue;
      out.push(p);
    }
    bases.push(out);
  }
  function erase(i,u,p){
    const f=F(i,Z);
    ck(u-1n>2n*Pmax);
    const lo=ceil(f,u+1n),hi=f/(u-1n);
    ck(lo>hi||hi-lo<1n||hi<Pmin||lo>Pmax);
    const short=abs(f-u*p)<=p;
    ck(short===(lo<=p&&p<=hi));
    return short;
  }

  let kept=0,hit=0;
  for(const p of bases[0])for(const q of bases[1]){
    const other=rows[0].slice(0,2).map(([l],i)=>F(i,Z)/l);
    const cross=abs(F(2,Z)*q-F(3,Z)*p)<=p*q;
    const lo=ceil(F(2,Z)*q,F(3,Z)+q),hi=F(2,Z)*q/(F(3,Z)-q);
    ck(F(3,Z)-q>2n*Pmax*q);
    ck(lo>hi||hi-lo<1n||hi<Pmin||lo>Pmax);
    ck(cross===(lo<=p&&p<=hi));
    if(p===q||cross||other.some(u=>erase(2,u,p)||erase(3,u,q)))continue;
    kept++;
    if(F(2,Z)%p===0n&&F(3,Z)%q===0n)hit++;
  }
  ck(hit===1);
  const [p,q]=rows[0].slice(2).map(x=>x[0]);
  const sign=rows.flat().reduce((a,[l])=>a*chi(l),1n);
  const difference=sign*(p*q-(p-2n*K)*(q-2n*K));
  ck(difference===sign*(2n*K*(p+q)-4n*K*K));
  console.log([z0,...bases.map(x=>x.length),kept,hit,sign,difference].join(" "));
}
