#include <algorithm>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <vector>
using Z=mpz_class;
using R=std::array<Z,2>;
const Z E("41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112");
const Z S("13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400");
const Z H=7518364,K("119702367086724");

Z gcd(const Z& x,const Z& y) {
    Z a;
    mpz_gcd(a.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t()); return a;
}
Z qexact(const Z& x,const Z& y) {
    Z a; assert(mpz_divisible_p(x.get_mpz_t(),y.get_mpz_t()));
    mpz_divexact(a.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t()); return a;
}
Z strip(Z x,const Z& y) {
    for(Z a=gcd(x,y);a>1;a=gcd(x,y)) x=qexact(x,a);
    return x;
}
Z mod(const Z& x,const Z& m) {
    Z r; mpz_mod(r.get_mpz_t(),x.get_mpz_t(),m.get_mpz_t()); return r;
}
R mul(const R& x,const R& y) {
    Z w=x[1]*y[1],z=x[0]*y[0];
    return {z-K*w,(x[0]+x[1])*(y[0]+y[1])-z+(H-1)*w};
}
R add(R x,long s) { x[0]+=s; return x; }
R sub(const R& x,const R& y) { return {x[0]-y[0],x[1]-y[1]}; }
R bar(const R& x) { return {x[0]+H*x[1],-x[1]}; }
Z norm(const R& x) { return x[0]*x[0]+H*x[0]*x[1]+K*x[1]*x[1]; }
size_t bits(const Z& x) { return mpz_sizeinbase(x.get_mpz_t(),2); }

template<class Reduce>
R D(unsigned long n,R x,Reduce red) {
    R a={2,0},b=x=red(x);
    for(auto i=bits(Z(n));i-->0;) {
        R mid=red(sub(mul(a,b),x));
        if((n>>i)&1) { a=mid; if(i) b=red(add(mul(b,b),-2)); }
        else { a=red(add(mul(a,a),-2)); b=mid; }
    }
    return a;
}
R D(unsigned long n,R x={0,1}) { return D(n,x,[](R y){return y;}); }

Z trace(const Z& n,const Z& m) {
    const Z t=mod(78960998,m);
    Z a=2,b=t;
    for(auto i=bits(n);i-->0;) {
        Z mid=mod(a*b-t,m);
        if(mpz_tstbit(n.get_mpz_t(),i)) {a=mid; b=mod(b*b-2,m);}
        else {b=mid; a=mod(a*a-2,m);}
    }
    return a;
}
R exclusive(unsigned long u,const R& Y,const Z& low) {
    if(u==5) {
        R S=mul(Y,Y);
        return add(mul(add(S,-4),sub(S,Y)),1);
    }
    R a=mul(add(D(u,Y),1),bar(add(Y,1)));
    return {qexact(a[0],low),qexact(a[1],low)};
}
void old_block(unsigned long M,const Z& C) {
    assert(C%M==0);
    struct Row { unsigned long q,d; Z N; };
    std::vector<Row> rows;
    for(unsigned long q:{5,11,13,17,29,37})
        for(auto d=M;d%q==0;) {
            d/=q;
            rows.push_back({q,d,norm(add(D(d),1))});
        }
    unsigned count=0;
    for(size_t i=0;i<rows.size();++i) for(size_t j=i+1;j<rows.size();++j) {
        const auto &a=rows[i],&b=rows[j];
        if(a.q==b.q) continue;
        Z lower=norm(add(D(std::gcd(a.d,b.d)),1));
        assert(gcd(qexact(a.N,lower),qexact(b.N,lower))==1);
        ++count;
    }
    assert(count==(M==13042315 ? 15 : 14));
    std::cout << M << " " << count << " old unit cuts\n";
}
struct Cut { unsigned long u,v,d,bits; };

void cut(Cut c,const Z& g,const Z& guard) {
    const R Y=D(c.d);
    const Z low=norm(add(Y,1));
    const R f=exclusive(c.u,Y,low);
    const Z N=norm(f);
    if(c.bits) assert(bits(N)==c.bits);
    const Z m=strip(strip(strip(N,low),gcd(f[0],f[1])),guard);
    Z raw=1,delta=1;
    if(m>1) {
        assert(gcd(f[1],m)==1);
        const R fc=bar(f);
        const auto limit=64+std::max(bits(f[0]),bits(f[1]));
        auto red=[&](R a)->R {
            if(bits(a[0])<=limit && bits(a[1])<=limit) return a;
            R b=mul(a,fc);
            return sub(a,mul(f,{b[0]/N,b[1]/N}));
        };
        const R h=add(D(c.v,bar(Y),red),1);
        raw=gcd(m,f[0]*h[1]-f[1]*h[0]);
        if(raw>1) delta=gcd(raw,trace(3*g*c.d,raw)-1);
    }
    assert(raw==1 && delta==1);
    #pragma omp critical
    std::cout<<c.u<<" "<<c.v<<" "<<c.d<<" "<<bits(N)
             <<" "<<raw<<" "<<delta<<std::endl;
}
int main(int argc,char**) {
    const Z g=gcd(E,S),C=qexact(S,657*g);
    const Z guard=2*3*5*11*23*77449*C;
    assert(g==600836544 && gcd(C,657)==1 && C%65211575==0);
    assert(gcd(guard,trace(3*g*C,guard)-1)==1);
    if(argc==1) { old_block(13042315,C); old_block(1762475,C); }
    const Cut rows[]={
        {5,37,352495,0},
        {5,11,1185665,221797349},{5,13,1003255,187674680},
        {5,17,767195,143515932},{5,29,449735,84130029},
        {11,13,456025,213266681},{11,17,348725,163086286},
        {11,29,204425,95602306},{11,37,160225,74931537},
        {13,17,295075,165595306},{13,29,172975,97073110},
        {13,37,135575,76084330},{17,29,132275,98976505},
        {17,37,103675,77576179},{29,37,60775,79582460}
    };
    for(const Cut& c:rows) assert(c.u*c.v*c.d==65211575);
    #pragma omp parallel for schedule(dynamic,1)
    for(int j=0;j<15;++j) cut(rows[j],g,guard);
}
