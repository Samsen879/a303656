const a=25,g=4,n=6;const mod=(x,m)=>(x%m+m)%m;
const inv=(x,p)=>{for(let v=1;v<p;v++)if(mod(x*v,p)===1)return v;throw Error("nonunit");};
const M=(a,b,c,e,g,m)=>{[a,b,c,e,g]=[a,b,c,e,g].map(x=>mod(x,m));return mod(g*g*(a*a+b*b)+c*c+e*e-48,m);};
const N={73:[],181:[]},ia=inv(a,864),it=inv(864,125);
for(let b=0;b<864;b++)for(let c=0;c<864;c++){
 let e=mod((n+b*c)*ia,864); if(mod(g*a-e,2)||mod(g*b-c,2))continue;
 const w=M(a,b,c,e,g,864);
 if(w===292)N[73].push([b,c]);if(w===724)N[181].push([b,c]);
}
const v=[];
for(let b=0;b<125;b++)for(let c=0;c<125;c++){
 if(b%5===0||(n+b*c)%25!==0)continue;
 const e=(n+b*c)/25,m=mod(M(a,b,c,e,g,5)*4,5);
 if(m*(m+24)%5===0)v.push([b,c]);
}
if(v.length!==300)throw Error("shared gate");
const join=(u,w)=>u+864*mod((w-u)*it,125),out={};
for(const alpha of [73,181]){
 if(N[alpha].length!==6912)throw Error("native 2/3 gate");
 let k=0;
 for(const [b0,c0] of N[alpha])for(const [b1,c1] of v){
  const b=join(b0,b1),c=join(c0,c1);
  if((n+b*c)%a||b%5===0)throw Error("determinant");
  const e=(n+b*c)/a;
  if(mod(g*a-e,2)||mod(g*b-c,2)||M(a,b,c,e,g,864)!==4*alpha)throw Error("phase");
  const m=mod(M(a,b,c,e,g,5)*4,5);if(m*(m+24)%5)throw Error("shared gate");k++;
 }
 if(k!==2073600)throw Error("CRT coverage");out[alpha]=k;
}
let p=13,k=0,dup=[],hits=0;
for(let b=0;b<p;b++){
 const branches=new Map();
 for(const i of [5,8])for(const sig of [-1,1]){
  let w=mod(a+i*b,p);if(!w)continue;
  let c=mod(sig*i*a*g-i*n*inv(w,p),p);
  branches.set(c,(branches.get(c)??0)+1);k++;
 }
 for(const [c,count] of branches)if(count>1)dup.push([b,c]);
 for(let c=0;c<p;c++){
  const e=mod((n+b*c)*inv(a,p),p);
  const q=mod(M(a,b,c,e,g,p)*inv(4,p),p),accept=q*(q+24)%p===0;
  if(accept!==branches.has(c))throw Error("prime branches"); if(accept)hits++;
 }
}
if(k!==48||hits!==46||JSON.stringify(dup)!=="[[2,8],[11,5]]")throw Error("duplicates or poles");
for(const [c,ok] of [[119,true],[44,false]]){
 const e=(n+c)/a,m=mod(M(a,1,c,e,g,5)*4,5);
 if((m*(m+24)%5===0)!==ok)throw Error("lost shared square power");
}
console.log(JSON.stringify({out,goodPrimeBranchTerms:k,goodPrimeGateHits:hits,dup}));
