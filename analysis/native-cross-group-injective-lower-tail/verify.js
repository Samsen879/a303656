function ck(ok) { if (!ok) throw Error("certificate"); }
function gcd(a,b) { if(a<0n)a=-a; while(b)[a,b]=[b,a%b]; return a; }
function F(a,b=1n) { const g=gcd(a,b); return [a/g,b/g]; }
const add=([a,b],[c,d])=>F(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>F(a*c,b*d);
const sub=(a,[c,d])=>add(a,[-c,d]);
const div=([a,b],[c,d])=>F(a*d,b*c);
const cmp=([a,b],[c,d])=>a*d-b*c;
const sum=X=>X.reduce(add,F(0n)), prod=X=>X.reduce(mul,F(1n));
const one=F(1n), pc=x=>BigInt(x.toString(2).replaceAll("0","").length);
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function ord(a,p) {
  let z=1n;
  for(let j=1;j<Number(p);j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
const P=[7n,19n,31n,11n,71n], Q=[4159n,43n,34651n], g=463n;
const read=(u,v,p)=>(pow(3n,2n*u,p)+pow(5n,5n+18n*v,p))%p;
ck(JSON.stringify(Q.map(p=>[
  ord(pow(9n,945n,p),p),ord(pow(5n,2970n,p),p)
]))==="[[11,1],[1,7],[11,7]]");
const E=[];
for(let i=0n;i<11n;i++) for(let j=0n;j<7n;j++) {
  const u=8n+945n*i,v=165n*j;
  ck(P.every(p=>read(u,v,p)!==3n));
  if(read(u,v,g)!==106n) E.push(Q.map(p=>read(u,v,p)));
}
const m=BigInt(E.length);
ck(m===75n);
for(let i=0;i<3;i++) for(let j=0;j<i;j++)
  ck(new Set(E.map(e=>[e[i],e[j]].join())).size===E.length);

const info=Q.map((p,i)=>{
  const B=new Map();
  E.forEach((e,j)=>B.set(e[i],(B.get(e[i])||0n)|(1n<<BigInt(j))));
  const H=new Map([[0n,p-BigInt(B.size)]]);
  for(const mask of B.values()) {
    const h=pc(mask);
    H.set(h,(H.get(h)||0n)+1n);
  }
  return { H, rows:[...[...B.values()].map(x=>[x,1n]),
                    [0n,p-BigInt(B.size)]] };
});
const r=(i,k)=>F((m-k)*Q[i],m*(Q[i]-1n));
const E2=info.map(({H},i)=>sum([...H].map(([k,c])=>{
  const z=r(i,k);
  return mul(F(c,Q[i]),mul(z,z));
})));
const A=Q.map(p=>F(p*(p-2n),(p-1n)**2n));
const z=Q.map(p=>F(1n,p-2n));
const mix=sub(sub(prod(z.map(x=>add(one,x))),one),sum(z));
const second=mul(prod(A),add(add(one,sum(E2.map((x,i)=>
  sub(div(x,A[i]),one)))),mul(F(1n,m),mix)));
const D=sub(sub(second,one),sum(E2.map(x=>sub(x,one))));
ck(cmp(D,F(10702901907277n,143032280600307656250n))===0n);

const N=Q.reduce((a,b)=>a*b,1n);
const additive=(a,b,c)=>sub(sum([r(0,a),r(1,b),r(2,c)]),F(2n));
let count=0n;
for(const [a,x] of info[0].H) for(const [b,y] of info[1].H)
  for(const [c,z] of info[2].H)
    if(cmp(additive(a,b,c),F(86n,100n))<=0n) count+=x*y*z;
ck(count===2688867n && N===6196880887n);
const cert=add(F(count,N),mul(D,F(10000n)));
ck(cmp(cert,F(3n,2500n))<0n);

// Independent control using literal union of hit masks.
const delta=prod(Q.map(p=>F(p-1n,p)));
let direct=F(0n), truth=0n, tests=0;
for(const [a,x] of info[0].rows) for(const [b,y] of info[1].rows)
  for(const [c,z] of info[2].rows) {
    const R=div(F(m-pc(a|b|c),m),delta);
    const diff=sub(R,additive(pc(a),pc(b),pc(c)));
    direct=add(direct,mul(F(x*y*z,N),mul(diff,diff)));
    if(cmp(R,F(85n,100n))<=0n) truth+=x*y*z;
    tests++;
  }
ck(cmp(direct,D)===0n && truth===2684719n);
const V=sub(second,one), cant=div(V,add(V,F(225n,10000n)));
const up9=([a,b])=>String((10n**9n*a+b-1n)/b);
console.log("addresses, direct cases",E.length,tests);
console.log("lower-tail certificate and Cantelli at 1e9",up9(cert),up9(cant));
console.log("observed numerator and denominator",String(truth),String(N));
