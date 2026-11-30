const X = 10n**11n, s = 32n, q = 13n, W = 15120n;
const gcd = (a,b) => b ? gcd(b,a%b) : a;
const prime = p => {
  for (let d=2n; d*d<=p; d++) if (p%d===0n) return false;
  return p>1n;
};
const chi = p => p%4n===1n ? 1n : -1n;
const check = ok => { if (!ok) throw Error("check failed"); };
for (const [u,v,x,y,d,e,A,B,C] of [
  [11n,9n,20n,23n,7171n,4687n,[39971n,60091n],[39047n,79939n],[39161n,81853n]],
  [17n,7n,20n,27n,4597n,5969n,[39079n,61043n],[40429n,72869n],[39323n,77587n]],
]) {
  const t = 3n**u+5n**v, h = (t-s)/4n, D = (x*x+y*y)*d;
  const e2 = e+108n*q, V1 = D*e+h, V2 = D*e2+h;
  const K = ([l,r]) => l*r;
  check(gcd(D,q)===1n && V1===q*K(A) && V2===q*K(B));
  check(K(B)%W===K(C)%W && chi(B[0])===-chi(C[0]));
  for (const z of [e,e2]) check((d*z)**3n>X**2n && (d*z)**10n<=X**7n);
  for (const S of [B,C]) {
    check(new Set([...A,...S]).size===4 && [...A,...S,q].every(prime));
    for (const P of [A,S]) {
      const n = 4n*q*K(P)+s;
      check(e2<P[0] && P[0]<P[1] && gcd(q*h,K(P))===1n);
      check(X<n && n<=2n*X && 8n*q*K(P)>2n*X-s && n%216n===4n);
      check([s,t].every(f => (n-f)%16n===4n && gcd(n-f,35n)===1n));
    }
    const [l,r] = [A[0],S[0]];
    const value = chi(l)*chi(r)*
      ((V1%l===0n ? l : 0n)-1n)*((V2%r===0n ? r : 0n)-1n);
    console.log(Number(V2%r), value>0n ? 1 : -1);
  }
}
