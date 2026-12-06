#include <array>
#include <cassert>
#include <gmpxx.h>
#include <iostream>
#include <vector>
using Z=mpz_class;
using R=std::array<Z,2>;
const Z E("41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112");
const Z S("13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400");
const Z h=7518364,k("119702367086724");
Z g(const Z& a,const Z& b) {
    Z d,x,y;
    mpz_gcdext(d.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t(),
               a.get_mpz_t(),b.get_mpz_t());
    assert(x*a+y*b==d); return d;
}
R mul(R x,R y) {
    Z z=x[1]*y[1];
    return {x[0]*y[0]-k*z,x[0]*y[1]+x[1]*y[0]+h*z};
}
R d(unsigned long n) {
    R x{2,0},y{0,1};
    for(int i=mpz_sizeinbase(Z(n).get_mpz_t(),2)-1;i>=0;--i) {
        R z=mul(x,y); --z[1];
        if((n>>i)&1){x=z;y=mul(y,y);y[0]-=2;}
        else{x=mul(x,x);x[0]-=2;y=z;}
    }
    ++x[0]; return x;
}
Z norm(R x){return x[0]*x[0]+h*x[0]*x[1]+k*x[1]*x[1];}
Z M(unsigned long r) {
    unsigned long u=r; std::vector<unsigned long> ps;
    for(unsigned long q=2;q*q<=u;++q) if(u%q==0) {
        ps.push_back(q); do{u/=q;}while(u%q==0);
    }
    if(u>1)ps.push_back(u);
    R A{1,0},B{1,0};
    for(unsigned long mask=0;mask<(1UL<<ps.size());++mask) {
        unsigned long v=r; bool neg=false;
        for(size_t i=0;i<ps.size();++i) if((mask>>i)&1){v/=ps[i];neg=!neg;}
        if(neg)B=mul(B,d(v)); else A=mul(A,d(v));
    }
    A=mul(A,{B[0]+h*B[1],-B[1]});
    Z b=norm(B);
    for(auto& t:A){assert(t%b==0);t/=b;}
    return norm(A);
}
Z mod(Z x,const Z& m){mpz_mod(x.get_mpz_t(),x.get_mpz_t(),m.get_mpz_t());return x;}
Z D(const Z& n,const Z& t,const Z& m) {
    Z x=2,y=t;
    for(auto i=mpz_sizeinbase(n.get_mpz_t(),2);i-->0;) {
        Z z=mod(x*y-t,m);
        if(mpz_tstbit(n.get_mpz_t(),i)){x=z;y=mod(y*y-2,m);}
        else{x=mod(x*x-2,m);y=z;}
    }
    return x;
}
Z tr(const Z& n,const Z& m,bool gamma=false) {
    const Z t=78960998;
    return D(n,mod(gamma?t:Z(t*t-2),m),m);
}
Z f(const Z& x){return x*x+356*x+49284;}
int main() {
    const Z G=g(E,S),C=S/(657*G),p=173827;
    assert(G==600836544 && 657*G*C==S && g(C,657)==1);
    auto V=[&](const Z& r,const Z& m)->Z{return tr(3*G*r,m)+1;};
    assert(C%1384175==0 && C%11803==0 && C%167==0 && C%163==0);
    const Z base=norm(d(55367)); assert(g(base,V(55367,base))==1);
    for(unsigned long r:{5,25,65,325,21295,106475,276835,1384175}) {
        const Z n=M(r),t=tr(3*G*r,n,true);
        assert(g(n,t+1)==1 && g(n,t-1)==1);
    }
    for(unsigned long r:{1,11,29,37,167,319,407,1073,11803}) {
        const Z n=M(r),b=g(n,V(C,n));
        assert(b==(r==1073?p:r==167?Z(189377):Z(1)));
        assert(g(b,f(tr(E,b)))==1);
    }
    for(unsigned long r:{29,37,1073}) {
        Z n=norm(d(r)); assert(g(n,V(r,n))==(r==1073?p:Z(1)));
    }
    Z p2=p*p,O=E+7461*(S/9657);
    assert(tr(9657*G,p)==2);
    for(unsigned long q:{3,29,37})assert(tr((9657/q)*G,p)!=2);
    assert(g(O,S)==G && g(p2,tr(3219*G,p2,true)+1)==p);
    assert(g(p2,f(tr(E,p2)))==1 && mod(f(tr(O,p2)),p2)==128637*p);
    const Z t3=tr(3*O,p2);
    assert(g(p2,t3*t3-h*t3+k)==p && g(p2,t3-17545104-77449*tr(O,p2))==p);
    for(unsigned long j:{1,2}) {
        Z a=O+j*p*(S/3);
        assert(g(a,S)==G && tr(3*a,p2)==t3 && g(p2,f(tr(a,p2)))==1);
    }
    const Z b=163*163*p, probe=V(1,b);
    assert(g(C,V(C,C))==163);
    assert(g(b,tr(3*G*C,b,true)+1)==b && g(b,probe)==163);
    Z left=b;
    while(g(left,probe)>1)left/=g(left,probe);
    assert(left==p && b/left==163*163);
    assert(g(Z(163*163),V(C/163,Z(163*163)))==163);

    auto ch=[](const Z& u,const Z& v){return mpz_legendre(u.get_mpz_t(),v.get_mpz_t());};
    for(unsigned long q:{1254527,1067903}) {
        const Z P=q,Q=P*P,r=(q==1254527?11:103);
        for(unsigned long t=2;t*t<=q;++t)assert(q%t);
        assert(C%r==0 && ch(10,P)==-1);
        assert(g(Q,tr(3*G*r,Q,true)-1)==P);
        assert(tr(9*G*r,P)==2 && tr(3*G*r,P)!=2 && tr(9*G,P)!=2);
    }
    const Z P=1067903,u=490621,v=576926;
    assert(ch(-11,Z(1254527))==-1 && g(M(11),Z(1254527))==1);
    assert(mod(f(u),P)==0 && mod(f(v),P)==0 &&
           ch(u-2,P)==-1 && ch(u+2,P)==1 && ch(v*v-4,P)==1);
    assert(D(29664,u,P)==2);
    for(unsigned long q:{2,3,103})assert(D(29664/q,u,P)!=2);
    std::cout<<"20 labels, signed join and saturated 163^2 passed\n";
}
