function pow(a,n,m) {
  let r=1;
  for(;n;n>>=1,a=a*a%m) if(n&1) r=r*a%m;
  return r;
}
function ord(a,p) {
  for(let j=1;;j++) if(pow(a,j,p)===1) return j;
}
function prime(n) {
  for(let d=2;d*d<=n;d++) if(n%d===0) return false;
  return n>=2;
}
function depth(v,p,k) {
  let d=0;
  while(d<k && v%p===0) {v/=p; d++;}
  return d;
}
const readers=[];
for(let q=7;q<131;q+=4)
  if(prime(q) && ord(9,q)%13===0) readers.push(q);
console.log([11,79,131].map(p=>[ord(9,p),ord(25,p)]),readers);

const roots=new Set(), v79=[];
for(let k=0;k<13;k++) {
  const i=3*5*79*k;
  roots.add((pow(9,i,131)+1)%131);
  v79.push(depth(81-pow(9,i,79**2)-1,79,2));
}
console.log(roots.size,v79);

const v7=[];
for(let k=0;k<7;k++) {
  const i=[k,k+49,k+98].find(j=>j%3===0);
  v7.push(depth(51-pow(9,i,343)-1,7,3));
}
console.log(ord(9,43),ord(25,43),v7);

const C=Array(43).fill(0);
let root=0;
for(let i=0;i<21;i++) for(let j=0;j<21;j++) {
  const d=depth(51-pow(9,i,49)-pow(25,j,49),7,2);
  root+=Number(d>0);
  C[(pow(9,i,43)+pow(25,j,43))%43]+=[8,0,7][d];
}
console.log(root,21*21,Math.max(...C),C.reduce((a,b)=>a+b));
