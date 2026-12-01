
const X=46656,H=1296,B=54,win=[21025,22190,22321];
function gcd(a,b){while(b!==0){[a,b]=[b,a%b]}return Math.abs(a)}
const mod=(a,m)=>((a%m)+m)%m;
function add(s,A,B,C,D){
 if(A*D-B*C!==24)throw Error("det");
 if(mod(A-D,2)||mod(B-C,2)||C*C+D*D>54**2)return;
 const g=gcd(A,B),q=(A*A+B*B)/g**2;
 if(q<=X/32||q>X/16)return;
 const nn=A*A+B*B+C*C+D*D-48;
 if(nn%4)throw Error("parity");
 const M=nn/4, alpha=mod(M,216);if(alpha!==73&&alpha!==181)return;
 if(win.some(z=>z<M&&M<=z+H))s.add([A,B,C,D].join(","));
}
const sf=new Set(), sb=new Set();
const ymax=win.at(-1)+H, L=Math.floor(Math.sqrt(4*ymax+48));
for(let A=-L;A<=L;A++)for(let B=-L;B<=L;B++){
 const g=gcd(A,B);if(!g||24%g)continue;
 const q=(A*A+B*B)/g**2;if(q<=X/32||q>X/16)continue;
 if(A===0){if((-24)%B===0)for(let D=-54;D<=54;D++)add(sf,A,B,(-24)/B,D);}
 else for(let C=-54;C<=54;C++){if((24+B*C)%A===0)add(sf,A,B,C,(24+B*C)/A);}
}
for(let C=-B;C<=B;C++)for(let D=-B;D<=B;D++){
 if(C*C+D*D>B*B||gcd(C,D)===0||24%gcd(C,D))continue;
 if(C===0){if(24%D===0)for(let bb=-L;bb<=L;bb++)add(sb,24/D,bb,C,D);}
 else for(let aa=-L;aa<=L;aa++){if((aa*D-24)%C===0)add(sb,aa,(aa*D-24)/C,C,D);}
}
if(sf.size!==sb.size||[...sf].some(v=>!sb.has(v)))throw Error("row swap not exact");
const out=win.map(z=>[73,181].map(ph=>[...sf].filter(k=>{let [a,b,c,d]=k.split(",").map(Number);let m=(a*a+b*b+c*c+d*d-48)/4;return z<m&&m<=z+H&&m%216===ph}).length));
if(JSON.stringify(out)!=="[[16,8],[16,8],[0,0]]")throw Error(JSON.stringify(out));
console.log(JSON.stringify({out,matches:sf.size}));
