const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const mul=([a,b],[c,d])=>[a*c,b*d];
const lt=([a,b],[c,d])=>a*d<b*c;

function logUpper(p,q) {
  const a=p-q, b=p+q, N=12n;
  let s=[0n,1n];
  for (let k=0n;k<N;k++)
    s=add(s,[2n*a**(2n*k+1n),(2n*k+1n)*b**(2n*k+1n)]);
  return add(s,[
    2n*a**(2n*N+1n)*b*b,
    (2n*N+1n)*b**(2n*N+1n)*(b*b-a*a)
  ]);
}

const pi=[22n,7n];
const box=mul(mul(mul([3n,320000n],pi),logUpper(3n,2n)),
              logUpper(13n,12n));
const family=mul(mul([6n,1n],pi),
  add([1n,1024n],mul([1n,200n],add(logUpper(8n,3n),[-105n,128n]))));

if (!lt(box,[1n,1000000n]) || !lt(family,[17n,500n]))
  throw Error("rounding failed");
console.log(String(box[0]*10n**12n/box[1]),
            String(family[0]*10n**9n/family[1]));
