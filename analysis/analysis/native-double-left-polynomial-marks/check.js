const D=10000n, s=3**8+5**8, t=3**16+5**8;
const fixtures=[
  [71,122714423,911,19181,0],
  [179,139932323,911,21881,1],
  [179,413566523,1091,54101,2],
  [179,149051195,967,21961,3]
];
function factors(n) {
  const a=[];
  for (let p=2;p*p<=n;++p)
    while (n%p===0) { a.push(p); n/=p; }
  if (n>1) a.push(n);
  return a;
}
function subsets(a) {
  let b=[[1n,1]];
  for (const p of a) b=b.concat(b.map(([v,e])=>[v*p,-e]));
  return b;
}
function multiply([a,b],[c,d],sign) {
  return sign===1 ? [a*c,b*d] : [a*d,b*c];
}
function ramp(a,d=1n) {
  let v=[1n,1n];
  for (const [b,e] of subsets(a))
    if (d*b<=D) v=multiply(v,[D,d*b],e);
  return v;
}
for (const [r,n,p1,P,R] of fixtures) {
  const x=n-1000, Y=2000, X=2*x;
  const left=factors(n-s), right=factors(n-t);
  const inert=a=>a.filter(p=>p%4===3);
  const l=inert(left), rr=inert(right), [q,...c]=rr.map(BigInt);
  const low=c.filter(p=>p<=D), p=BigInt(p1), a=7n;
  if (!(X/2<=x && x<n && n<=x+Y && x+Y<=X && n%216===r))
    throw Error("window");
  if (left.join()!==[7,p1,P].join() || P%4!==1 ||
      (t-s)%p1===0 || (t-s)%7===0 ||
      new Set(rr).size!==rr.length ||
      !(rr.length===2 || rr.length===4) || low.length!==R)
    throw Error("Boolean or factor gate");
  if (!(p*a<=D && p*q>D && a*q<=D &&
        c.every(v=>v>q && p*v>D)))
    throw Error("cutoff gate");

  const S=[p,a,q], direct=ramp([...S,...low]);
  let switched=ramp(S);
  for (const [d,e] of subsets(low))
    if (d!==1n) switched=multiply(switched,ramp([a,q],d),e);
  if (direct[0]*switched[1]!==switched[0]*direct[1])
    throw Error("ramp identity");
  const sign=Number(direct[0]>direct[1])-Number(direct[0]<direct[1]);
  if (R<=1 && sign!==-1) throw Error("sign");
  console.log(r,n,R,l,rr,sign);
}
