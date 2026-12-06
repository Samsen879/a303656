const assert=require('node:assert/strict');
const actual=function(p,d,degree,k,radii=Array(d).fill(1)){
const ix=(d,t)=>d===0?[[]]:Array.from({length:t+1},(_,i)=>ix(d-1,t-i).map(a=>[i,...a])).flat();
const P=BigInt(p),M=P**BigInt(k),rs=radii.map(r=>P**BigInt(r)), I=ix(d,degree);
const comb=(a,b)=>{let c=1n;for(let j=1n;j<=BigInt(b);j++)c=c*(a-j+1n)/j;return c};
const A=I.map(a=>I.map(beta=>beta.reduce((z,b,i)=>z*comb(rs[i]*BigInt(a[i]),b),1n)%M));
function v(x){if(!x)return k;let e=0;while(x%P===0n){x/=P;e++};return e;}
const pow=(a,n)=>{let x=1n;while(n){if(n&1n)x=x*a%M;n>>=1n;a=a*a%M;}return x;};
const C=Array(k+1).fill(0),N=I.length;
for(let i=0;i<N;i++){
let j1=i,l1=i,r=k;for(let j=i;j<N&&r;j++)for(let l=i;l<N;l++){let x=v(A[j][l]);if(x<r){r=x;j1=j;l1=l;}if(!r)break;}
if(r===k){C[k]+=N-i;break;}
[A[i],A[j1]]=[A[j1],A[i]];for(let row of A)[row[i],row[l1]]=[row[l1],row[i]];
let q=P**BigInt(r),inv=pow(A[i][i]/q,M-M/P-1n);
for(let j=i+1;j<N;j++){let f=A[j][i]/q*inv%M;if(f)for(let l=i;l<N;l++)A[j][l]=((A[j][l]-f*A[i][l])%M+M)%M;}C[r]++;
}
return C;};
const predicted=function(p,d,D,k){
  const ix=(d,t)=>d===0?[[]]:Array.from({length:t+1},(_,i)=>ix(d-1,t-i).map(a=>[i,...a])).flat();
  const exponents=[];for(const a of ix(d,D)){
    if(a.some(x=>x>=p))continue;
    const m=a.reduce((x,y)=>x+y,0),t=a.filter(x=>x>0).length;
    if(D===2*p-1&&m===1)exponents.push(0,p,2*p);
    else if(m>0&&m<=D-p+1)exponents.push(m-1,...Array(t-1).fill(p+m-1),p+m);
    else exponents.push(m);
  }
  const C=Array(k+1).fill(0);for(const e of exponents)C[Math.min(e,k)]++;return C;
};
let cases=0;
for(const p of [2,3,5,7]) for(const d of (p===7?[2]:[1,2,3])) for(let D=(p===7?13:p);D<2*p;D++){ const k=2*p+1; assert.deepEqual(actual(p,d,D,k),predicted(p,d,D,k)); cases++; }
console.log(`Verified ${cases} full independently computed Smith histograms`);
