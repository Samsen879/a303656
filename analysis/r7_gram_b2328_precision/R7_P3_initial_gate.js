// Complete necessary initial gate for all Gram9/Gram10 in the displayed2328 root ball.
{
 const pp=11,mod=x=>((x%11)+11)%11;
 const conv=(f,g)=>{let h=Array(f.length+g.length-1).fill(0);for(let i=0;i<f.length;i++)for(let j=0;j<g.length;j++)h[i+j]=mod(h[i+j]+f[i]*g[j]);return h};
 const cofactor=(x,y,z)=>{const Q=[[8,7,2,4,x],[3,3,6,0,y],[8,2,3,6,z]];const sq=Q.map(q=>conv(q,q));return sq[0].map((v,k)=>mod(v+sq[1][k]+9*sq[2][k]))};
 let tops=[];
 for(let x=0;x<11;x++)for(let y=0;y<11;y++)for(let z=0;z<11;z++)if(cofactor(x,y,z).slice(4,8).every(v=>v===0))tops.push([x,y,z]);
 if(JSON.stringify(tops)!=="[[7,1,6]]")throw Error("cofactor coverage");
 const hits=[];
 for(let w=0;w<11;w++){
  const qs=[[3,3,6,0,1],[8,2,3,6,6],[6,4,3,7,w]].map(q=>conv(q,q));
  const A=qs[0].map((v,k)=>mod(v+qs[1][k]+9*qs[2][k]));
  const B=qs[0].map((v,k)=>mod(9*v+10*qs[1][k]+3*qs[2][k]));
  const AB=conv(A,B),C=[2],R=[2];
  for(let k=1;k<=7;k++){let z=0;for(let j=1;j<k;j++)z+=C[j]*C[k-j];C[k]=mod((AB[k]-z)*3)}
  for(let k=1;k<=7;k++){let z=0;for(let j=1;j<=k;j++)z+=(A[j]||0)*R[k-j];R[k]=mod(C[k]-z)}
  for(let g1=0;g1<11;g1++)for(let g2=0;g2<11;g2++)for(let g3=0;g3<11;g3++)for(let g4=0;g4<11;g4++){
   const g=[0,g1,g2,g3,g4],f=[1,0,0,0,0];
   for(let k=1;k<=4;k++){let z=0;for(let j=1;j<k;j++)z+=f[j]*f[k-j]+g[j]*g[k-j];f[k]=mod((A[k]-z)*6)}
   const ff=conv(f,f),gg=conv(g,g);if([5,6,7].some(k=>mod(ff[k]+gg[k]-A[k])))continue;
   const rf=conv(R,f),rg=conv(R,g);if([5,6,7].some(k=>rf[k]||rg[k]))continue;
   if(mod(ff[8]+gg[8]-A[8]))throw Error("survivor highest norm coefficient");
   hits.push({w,f,g});
  }
 }
 const expected=[{w:5,f:[1,10,5,0,7],g:[0,2,1,6,9]},{w:5,f:[1,10,5,0,7],g:[0,9,10,5,2]}];
 if(JSON.stringify(hits)!==JSON.stringify(expected))throw Error("initial gate coverage");
 console.log("PASS initial cofactor1331 cases and all11*11^4 Gaussian choices; two initial types; fourth root highest coefficient not frozen.");
}
