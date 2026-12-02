const gcd=(a,b)=>b ? gcd(b,a%b) : a;
const ck=x=>{if(!x) throw Error("check failed")};
for(const [D,e,w,p,l,x,y,G] of [
  [6661859,4687,532560,39971,39047,60091,79939,1],
  [5190013,5969,32304564,39079,40429,61043,72869,1],
  [2653607,10039,532560,46507,44123,139,167,317],
]){
  const c=13, j=108, f=e+c*j, n1=e*l, n2=f*p;
  ck(gcd(n1,n2)===1 && G*(n2*x-n1*y)===w*j);
  ck(c*G*p*x-w===D*e && c*G*l*y-w===D*f);
  const pairs=[[2,108],[1,216]], Q=4096;
  ck(pairs.every(([r,v])=>r*v===216));
  const mask=pairs.map(([,v])=>Number((f-e-c*v)%Q===0));
  console.log(n2*x-n1*y,...mask,p*l%4===1 ? 1 : -1);
}
