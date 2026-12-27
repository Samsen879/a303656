// From here: node code/topcert.cjs
function independent(d){
let primes=[];
for(let p=2;p<65536;p++)if(!primes.some(l=>l*l<=p&&p%l===0))primes.push(p);
const S=1n<<36n,A=1000n,H=512n*36n, ceil=(a,b)=>(a+b-1n)/b;
let pow=[];
for(let i=0;i<512;i++){
 let n=BigInt(Math.ceil(2**(i/512)*2**36));
 while((n-1n)**512n>=1n<<(H+BigInt(i)))n--
 if(n**512n<1n<<(H+BigInt(i)))n++
 if(n**512n<1n<<(H+BigInt(i)))throw Error("power")
 pow.push(n)
}
function upper(a){
 let b=Math.floor(a/512),v=pow[a-b*512];
 return b<0?ceil(v,1n<<BigInt(-b)):v<<BigInt(b)
}
let blocks=Array(145).fill(0n)
for (let p of primes)if(p>2){let i=1;while(2**(i+1)<p)i++;blocks[i]+=ceil((p>31?2n:4n)*S,(p>31?1n:3n)*BigInt(p))}
let count=0,spare=null;
let C=1n<<30n
for(let {b,result} of d){
 for(let [i,x,u,y,v] of result){
  for(let [a,z,top] of [[x,u,true],[y,v,false]]){
   if(top&&i>=86+2*b)continue
   let m=0n
   for(let j=1;j<=i;j++){
    let pj=j>=16?ceil(4n*S,BigInt(j)):blocks[j]
    m+=ceil(C*pj*(upper(z*(j+1))-S)*A*2n**BigInt(b),693n*S*(S-upper(j*(z-512))))
   }
   let g=87+2*Math.ceil(Math.log2(i+1))+(top?2*b-i:i)
   let sr=C*BigInt(z*(a-(top?i+1:0))-g*512)-512n*m
   if(sr<0n)throw Error([i,b,z,a,String(sr)])
   if(spare==null||sr<spare)spare=sr
   count++
  }
 }
}
return {count,primecount:primes.length,minspare:String(spare)}
}
const fs=require('fs');
const d=Array.from({length:8},(_,i)=>({b:i+1,result:[]}));
const rows=fs.readFileSync('code/receipts/toplines.csv','utf8').trim().split(/\r?\n/).slice(1);
for(const row of rows){
 let [b,...a]=row.split(',').map(Number);
 if (a.length!==5 || !a.every(Number.isSafeInteger) || a[0]!==d[b-1].result.length+1 ||
     a[4]<=0 || a[4]>=512 || (a[0]<86+2*b?(a[2]<=0||a[2]>=512):(a[1]!==0||a[2]!==0)))
   throw Error(row);
 d[b-1].result.push(a);
}
if(!d.every(({result})=>result.length===144))throw Error("rows");
console.log(independent(d));
