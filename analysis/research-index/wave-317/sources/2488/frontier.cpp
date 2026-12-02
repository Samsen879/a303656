#include <array>
#include <cassert>
#include <gmpxx.h>
#include <iostream>
#include <string>
#include <vector>
using Z=mpz_class;
using R=std::array<Z,2>;

const Z E("41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112");
const Z S("13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400");

Z mod(const Z& x,const Z& m) {
    Z r; mpz_mod(r.get_mpz_t(),x.get_mpz_t(),m.get_mpz_t()); return r;
}
Z gg(const Z& a,const Z& b) {
    Z r; mpz_gcd(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t()); return r;
}
Z trace(const Z& n,const Z& m) {
    Z a=2,b=38;
    for(auto i=mpz_sizeinbase(n.get_mpz_t(),2);i-->0;) {
        Z c=mod(a*b-38,m);
        if(mpz_tstbit(n.get_mpz_t(),i)) {a=c;b=mod(b*b-2,m);}
        else {b=c;a=mod(a*a-2,m);}
    }
    return a;
}
R mul(const R& x,const R& y) {
    Z a=x[0]*y[0],b=x[1]*y[1];
    return {a-49284*b,(x[0]+x[1])*(y[0]+y[1])-a-357*b};
}
R D(unsigned long n,const R& t) {
    R a={2,0},b=t;
    for(auto i=mpz_sizeinbase(Z(n).get_mpz_t(),2);i-->0;) {
        R z=mul(a,b);
        z={z[0]-t[0],z[1]-t[1]};
        if((n>>i)&1) {a=z;b=mul(b,b);b[0]-=2;}
        else {b=z;a=mul(a,a);a[0]-=2;}
    }
    return a;
}
Z plusnorm(const R& x) {
    Z a=x[0]+1,b=x[1];
    return a*a-356*a*b+49284*b*b;
}
int main(int argc,char** argv) {
    const Z g=gg(E,S),C=S/(657*g),d=C/275,n=15*g*C;
    assert(g==600836544 && S==657*g*C && C==275*d && gg(d,330)==1);
    const Z guard=2L*3*5*7*11*19*23*31*C;
    assert(gg(trace(n,guard)-1,guard)==1);

    const unsigned long a=argc>1 ? std::stoul(argv[1]) : 1;
    assert(a<=2);
    const unsigned long B=1UL<<18, scale=a==2 ? 5 : 1, u=a==0 ? 11 : 5;
    const unsigned long cap=B/(a==0 ? 480 : a==1 ? 192 : 960);
    std::vector<unsigned long> divisors,frontier;
    for(unsigned long h=1;h<=cap;++h)
        if(d%h==0) divisors.push_back(h);
    for(auto h:divisors) {
        bool maximal=true;
        for(auto k:divisors) if(k>h && k%h==0) maximal=false;
        if(maximal) frontier.push_back(h);
    }

    std::cout<<"branch "<<a<<" cap "<<cap<<" count "<<divisors.size()
             <<" frontier "<<frontier.size()<<"\n";
    for(auto h:frontier) {
        const R y=D(3*scale*h,{0,1});
        const Z low=plusnorm(y),high=plusnorm(D(u,y));
        assert(high%low==0);
        const Z Q=high/low;
        const auto bits=mpz_sizeinbase(Q.get_mpz_t(),2);
        assert(bits<=B);
        const Z q=gg(Q,trace(n,Q)-1);
        assert(q==1);
        std::cout<<h<<" "<<bits<<" "<<q<<"\n";
    }
}
