// From here: node code/topverify.js
function topVerify() {
  function demand(x) { if (!x) throw new Error("assert"); }
  const gcd = (x,y)=>{ while(y)[x,y]=[y,x%y]; return Math.abs(x); };
  const lcm = (x,y)=>x/gcd(x,y)*y;
  function pow(a,n,p) {
    let v=1; while(n){ if(n%2)v=v*a%p; a=a*a%p;n=Math.floor(n/2); }
    return v;
  }
  let inert=0,points=0,projections=0;
  for (let p=7;p<=4200;p+=4) {
    let prime=true;
    for(let f=3;f*f<=p;f+=2)if(p%f===0)prime=false;
    if(!prime) continue;
    inert++;
    function order(a) { let n=1,x=a%p;while(x!==1){x=x*a%p;n++;demand(n<p);}return n; }
    let h=order(9),g=order(25),D=lcm(h,g);
    let pairs=[];
    for(let u=0;u<=3;u++)for(let v=-3;v<=3;v++){
      if(gcd(u,v)!==1||(!u&&v<1))continue;
      let a=pow(9,u,p)*pow(25,(D*3+v)%D,p)%p;
      let d=D/order(a);demand(Number.isInteger(d));
      pairs.push([u,v,d]);
    }
    let ys=new Int32Array(p).fill(-1);
    for(let i=0,z=1;i<g;i++,z=z*25%p)ys[z]=i;
    let count=0;
    for(let i=0,z=1;i<D;i++,z=z*9%p){
      for(let j=ys[z];j>=0&&j<D;j+=g){
        count++;
        for(let [u,v,d] of pairs){
          demand((v*i+u*j)%d===0);projections++;
        }
      }
    }
    demand(count===D);
    points+=count;
  }
  const pop=x=>{let n=0;for(;x;x&=x-1n)n++;return n;};
  function local(l,h){
    let out=[[1,0,0]];
    for(let d=1;d<=h;d++){
      let m=l**d;
      for(let b=0;b<m;b++)out.push([m,1,b]);
      for(let a=0;a<m;a+=l)out.push([m,a,1]);
    }
    return out;
  }
  let triples=0;
  for(let [l,h,k,j] of [[3,3,5,0],[5,2,7,0],[7,2,5,0],[3,2,5,1]]){
    let n=l**h*k**j, masks=[];
    for(let [m,a,b] of local(l,h))for(let [f,c,d] of local(k,j)){
      let mask=0n;
      for(let x=0;x<n;x++)for(let y=0;y<n;y++)
        if((a*x+b*y)%m===0&&(c*x+d*y)%f===0)mask|=1n<<BigInt(x*n+y);
      demand(pop(mask)*m*f===n*n);
      masks.push(mask);
    }
    const D=masks.map(a=>masks.map(b=>n*n/pop(a&b)));
    for(let i=0;i<masks.length;i++)for(let a=0;a<=i;a++)for(let b=0;b<=a;b++){
      let d=lcm(D[i][a],lcm(D[a][b],D[i][b]));
      demand(pop(masks[i]&masks[a]&masks[b])*d===n*n);
      triples++;
    }
  }
  let rows=0,fac=0;
  function checkRow(v){
    let x=v.reduce((a,b)=>a+b,0), cost=0,bound=0;
    // Omitted set different for each row, including asymmetric omissions.
    for(let i=0;i<v.length;i++){
      let removed=0;
      for(let j=0;j<v.length;j++)if((j-i+12)%6<=i%3)removed+=v[j];else cost+=v[i]*v[j];
      bound=Math.max(bound,removed);
    }
    demand(x*x<=bound*x+cost);rows++;
    let b=Math.max(...v),e=[1,0,0,0,0,0,0],mfac=1,f=1;
    for(let a of v)for(let i=6;i>0;i--)e[i]+=e[i-1]*a;
    for(let m=1;m<=6;m++){
      mfac*=m;f*=Math.max(0,x-(m-1)*b);
      demand(f<=mfac*e[m]);fac++;
    }
  }
  for(let n=0;n<7**6;n++)checkRow(Array.from({length:6},(_,i)=>Math.floor(n/(7**i))%7));
  return {inert,points,projections,triples,rows,fac};
}
console.log(topVerify());
