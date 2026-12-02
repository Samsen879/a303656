const assert = require('node:assert/strict');
const literalSmith = function(p,d,degree,k,radii=Array(d).fill(1)){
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
for (const [p,d,degree,k,r,expected] of [[5,3,6,12,[1,1,1],78],[5,3,6,21,[1,1,2],47],[5,3,6,25,[1,2,3],22],[11,2,12,14,[1,1],88]]) {
 const counts = literalSmith(p,d,degree,k,r);
 const active = counts.slice(0,p+2).reduce((x,y)=>x+y,0);
 assert.equal(active,expected);
 assert.equal(counts.at(-1),0);
 console.log({p,d,r,active,counts});
}
