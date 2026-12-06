const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3146351n,C=2827440n,c=17n,W=15120n,H=100000n,K=12n;
const E=[82231n,102427n,122623n,142819n],v=[82231n,7879n,2609n,569n];
const Z=204742197n,Y=204816885n,L=Z-1000n,R=Y+1000n;
const A=[[109589n,172517n],[118369n,141829n],[133633n,165553n],[143509n,179833n]];
const B=[[117329n,179897n],[152729n,189389n],[147229n,161461n],[143291n,195047n]];
const abs=a=>a<0n?-a:a,gcd=(a,b)=>b?gcd(b,a%b):a;
const chi=p=>p%4n===1n?1n:-1n;
function ok(a){if(!a)throw Error("check")}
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
const lo=64n*R,hi=128n*L;
ok(D===(20n**2n+43n**2n)*1399n&&gcd(D,w)===1n&&E.every(e=>gcd(e,w)===1n));
ok(2n**50n>X&&2n**40n>X&&K**100n<=X**9n&&X**9n<(K+1n)**100n);
ok(Z<Y&&Y-Z<H&&H<B[0][0]&&R-L<A[0][0]&&new Set([A,B].flat(2)).size===16);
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
  const fixedPrime=A[i===1?3:0][0],out=[];
  for(let p=104001n;p<=171500n;p++){
    if(p>=r||p<=E[i]||gcd(p,m*n*C*c*w)!==1n||frozen.includes(p))continue;
    if(!support(i,p,r)||abs(p-B[i][0])<=200n||
       p*fixedPrime<lo||p*fixedPrime>=hi)continue;
    if([0,3].some(j=>abs(F(i,Z)-p*(F(j,Z)/A[j][0]))<=p))continue;
    out.push(p);
  }
  return out;
}
function pieces(t,n){
  const out=[];
  for(let l=0,size=n;size>0;size/=2)
    if(t>=size){out.push([l,l+size]);l+=size;t-=size}
  return out;
}
function staircase(P,Q,T){
  let cap=1;
  while(cap<Q.length)cap*=2;
  const blocks=new Map();
  for(const [i,p] of P.entries()){
    const n=Q.filter(q=>p*q<=T).length;
    for(const [l,r] of pieces(n,cap)){
      const id=l+','+r;
      if(!blocks.has(id))blocks.set(id,{l,r,rows:[]});
      blocks.get(id).rows.push(i);
    }
  }
  const used=new Set(),lev=new Set();
  let sum=0n;
  for(const {l,r,rows} of blocks.values()){
    ok(rows.every((i,j)=>j===0||i===rows[j-1]+1));
    for(const i of rows){
      const key=(r-l)+','+i;
      ok(!lev.has(key));lev.add(key);
      for(let j=l;j<r;j++){
        const key=i+','+j;
        ok(!used.has(key));used.add(key);
        sum+=chi(P[i])*chi(Q[j]);
      }
    }
  }
  ok(P.every((p,i)=>Q.every((q,j)=>used.has(i+','+j)===(p*q<=T))));
  return sum;
}
for(const [r,s] of [[A[1][1],A[2][1]],[138647n,138637n]]){
  ok(r!==s&&!frozen.includes(r)&&!frozen.includes(s));
  const P=options(1,r).filter(p=>p!==s),Q=options(2,s).filter(q=>q!==r);
  const all=P.flatMap(p=>Q.map(q=>[p,q]));
  for(const T of [lo-1n,hi-1n,...all.flatMap(([p,q])=>[p*q-1n,p*q])])
    staircase(P,Q,T);
  const win=all.filter(([p,q])=>lo<=p*q&&p*q<hi);
  const sum=staircase(P,Q,hi-1n)-staircase(P,Q,lo-1n);
  ok(sum===win.reduce((z,[p,q])=>z+chi(p)*chi(q),0n));
  const kept=win.filter(([p,q])=>p!==q&&abs(F(1,Z)*q-F(2,Z)*p)>p*q);
  const hits=kept.filter(([p,q])=>F(1,Z)%p===0n&&F(2,Z)%q===0n);
  if(r===A[1][1]){
    ok(hits.length===1&&hits[0][0]===A[1][0]&&hits[0][1]===A[2][0]);
  }else{
    ok(win.length>0&&win.length<all.length&&hits.length===0);
  }
  console.log([r,s,P.join(","),Q.join(","),all.length,win.length,sum,hits.length].join(" "));
}
ok([A,B].flat().reduce((a,[p])=>a*chi(p),1n)===-1n);
const [p,q]=[A[1][0],A[2][0]];
const delta=p*q-(p-2n*K)*(q-2n*K);
ok(delta===2n*K*(p+q)-4n*K*K);
console.log([lo,hi,-delta].join(" "));
