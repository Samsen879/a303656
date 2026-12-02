const s=3**8+5**8, t=3**16+5**8;
const M=216, x=50_000_005, Y=216*257+17;

function flags(n) {
  let k=true, b=true;
  for (let p=2; p*p<=n; ++p) {
    let v=0;
    while (n%p===0) { n/=p; ++v; }
    if (p%4===3 && v) {
      k=false;
      if (v%2) b=false;
    }
  }
  if (n%4===3) { k=false; b=false; }
  return [+k,+b];
}

for (const r of [71,179]) {
  const lo=Math.floor((x-r)/M), hi=Math.floor((x+Y-r)/M);
  const a=[], b=[];
  for (let j=lo+1; j<=hi; ++j) {
    a.push(flags(r+M*j-s)[0]);
    b.push(flags(r+M*j-t)[1]);
  }
  const T=a.length, zero=a.reduce((z,v,j)=>z+v*b[j],0);
  let lag=0, edge=0, increment=0;
  for (let k=0; k<6; ++k) {
    const h=7*k;
    for (let j=0; j<T-h; ++j) {
      lag+=a[j]*b[j+h]+b[j]*a[j+h];
      increment+=(a[j]-a[j+h])*(b[j]-b[j+h]);
    }
    for (let j=0; j<h; ++j)
      edge+=a[j]*b[j]+a[T-1-j]*b[T-1-j];
  }
  if (increment!==12*zero-lag-edge) throw Error("identity failed");
  console.log(r,T,zero,lag,edge,increment);
}
