#include <array>
#include <cassert>
#include <gmpxx.h>
#include <iostream>
#include <string>
using Z=mpz_class;
using R=std::array<Z,2>;

const Z E("41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112");
const Z S("13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400");

Z mod(const Z& x,const Z& m) {
    Z r;
    mpz_mod(r.get_mpz_t(),x.get_mpz_t(),m.get_mpz_t());
    return r;
}
Z gg(const Z& a,const Z& b) {
    Z r;
    mpz_gcd(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return r;
}
Z trace(const Z& n,const Z& t,const Z& m) {
    Z a=2,b=t;
    for(auto i=mpz_sizeinbase(n.get_mpz_t(),2);i-->0;) {
        Z c=mod(a*b-t,m);
        if(mpz_tstbit(n.get_mpz_t(),i)) {a=c;b=mod(b*b-2,m);}
        else {b=c;a=mod(a*a-2,m);}
    }
    return a;
}
R mul(const R& x,const R& y) {
    const Z t=x[1]*y[1];
    return {x[0]*y[0]-28164*t, x[0]*y[1]+x[1]*y[0]+49284*t};
}
Z K(unsigned n) {
    const R t={0,1};
    R prev={2,0}, curr=t;
    Z a=1,b=0;
    assert(n%2==1);
    for(unsigned i=1;i<=(n-1)/2;++i){
        a+=curr[0]; b+=curr[1];
        const R next=mul(t,curr);
        prev={next[0]-prev[0],next[1]-prev[1]};
        prev.swap(curr);
    }
    Z r=a*a+49284*a*b+28164*b*b;
    return r>=0?r:-r;
}
int main() {
    const Z g=gg(E,S), C=S/(657*g), d=C/275;
    const Z n=15*g*d, guard=2L*3*5*7*11*19*23*31*C;
    assert(g==600836544 && S==657*g*C && C==275*d && gg(d,330)==1);
    assert(gg(trace(275*n,38,guard)-1,guard)==1);
    for(unsigned h : {1U,13U}) {
        assert(d%h==0);
        const Z numerator=K(2475*h)*K(9*h), denominator=K(225*h)*K(99*h);
        assert(numerator%denominator==0);
        const Z J=numerator/denominator, Td=trace(n,38,J);
        const Z gd=gg(J,Td-1), gc=gg(J,trace(275,Td,J)-1);
        const auto bits=mpz_sizeinbase(J.get_mpz_t(),2);
        assert(bits==(h==1?16838:218865) && gd==1 && gc==1);
        std::cout<<h<<" "<<bits<<" "<<gd<<" "<<gc<<std::endl;
    }
}
