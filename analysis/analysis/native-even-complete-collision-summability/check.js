function pow(a,n,m) {
  let r=1;
  for(;n;n=Math.floor(n/2),a=a*a%m) if(n%2) r=r*a%m;
  return r;
}
function ord(a,p) {
  let r=p-1, n=r;
  for(let d=2;d<=n;d++) if(n%d===0) {
    while(n%d===0) n/=d;
    while(r%d===0 && pow(a,r/d,p)===1) r/=d;
  }
  return r;
}
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }

const steps=[7,11,19,43,14407,216091];
console.log(JSON.stringify(steps.map(p=>[p,ord(9,p),ord(25,p)])));

const B=Array.from({length:3},()=>Array(3).fill(0));
for(let i=0;i<9;i++) for(let j=0;j<9;j++)
  B[i%3][j%3]+=(pow(9,i,19)+pow(25,j,19))%19===2 ? 1 : 20;

const L=Array.from({length:1029},(_,i)=>[i%3,pow(9,i,43),pow(9,i,2401)]);
const R=Array.from({length:1029},(_,j)=>[j%3,pow(25,j,43),pow(25,j,2401)]);
const C=Array(2401).fill(0);
for(const [i,a,x] of L) for(const [j,b,y] of R)
  C[(x+y)%2401]+=B[i][j]*((a+b)%43===2 ? 1 : 44);

const u=Array.from({length:5},(_,v)=>Array(7**v).fill(0n));
for(let x=0;x<2401;x++) for(let v=0;v<=4;v++) u[v][x%(7**v)]+=BigInt(C[x]);
let N=0n,D=1n,count=0n;
for(let x=1;x<2401;x++) if(x%7) {
  const a=u[4][x];
  const b=a+u[0][0]-u[1][x%7]+u[2][x%49]-u[3][x%343];
  if(a*u[2][x%49]>b*u[3][x%343]) throw Error("tree bound");
  const n=N*b+a*D, d=D*b, g=gcd(n,d);
  N=n/g; D=d/g; count++;
}
D*=count;
if(1000000n*N<=584n*D || 1000000n*N>=585n*D) throw Error("average");
console.log(String(u[0][0]),String(count),"584/10^6 < mean < 585/10^6");
