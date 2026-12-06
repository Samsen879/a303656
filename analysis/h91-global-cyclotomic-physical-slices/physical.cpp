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
    Z r; mpz_mod(r.get_mpz_t(),x.get_mpz_t(),m.get_mpz_t()); return r;
}
Z gg(const Z& x,const Z& y) {
    Z r; mpz_gcd(r.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t()); return r;
}
Z trace(unsigned long n,long t) {
    Z a=2,b=t;
    for(auto i=mpz_sizeinbase(Z(n).get_mpz_t(),2);i-->0;) {
        Z z=a*b-t;
        if((n>>i)&1) {a=z;b=b*b-2;} else {a=a*a-2;b=z;}
    }
    return a;
}
R mul(const R& x,const R& y,const Z& m) {
    Z a=x[0]*y[0],b=x[1]*y[1];
    return {mod(a-49284*b,m),
            mod((x[0]+x[1])*(y[0]+y[1])-a-357*b,m)};
}
R D(const Z& n,const R& t,const Z& m) {
    R a={2,0},b=t;
    for(auto i=mpz_sizeinbase(n.get_mpz_t(),2);i-->0;) {
        R z=mul(a,b,m);
        z={mod(z[0]-t[0],m),mod(z[1]-t[1],m)};
        if(mpz_tstbit(n.get_mpz_t(),i)) {
            a=z; b=mul(b,b,m); b[0]=mod(b[0]-2,m);
        } else {
            b=z; a=mul(a,a,m); a[0]=mod(a[0]-2,m);
        }
    }
    return a;
}
Z norm(const R& x,const Z& m) {
    return mod(x[0]*x[0]-356*x[0]*x[1]+49284*x[1]*x[1],m);
}
int main(int argc,char** argv) {
    const Z g=gg(E,S),C=S/(657*g),d=C/275,H=180*g*d/20736;
    assert(g==600836544 && S==657*g*C && C==275*d && 20736*H==180*g*d);
    assert(H==5L*7*11*19*23*31*d && gg(H,6)==1);
    assert(gg(d,5*7*11*19*23*31)==1 && gg(E/g,3)==1);
    const Z guard=2L*3*5*7*11*19*23*31*C;
    assert(gg(guard,D(15*g*d,{38,0},guard)[0]-1)==1);

    const unsigned long h=argc>1 ? std::stoul(argv[1]) : 385;
    assert((h==221 || h==385) && H%h==0);
    const Z P=trace(1728*h,38)-1;
    const size_t bits=mpz_sizeinbase(P.get_mpz_t(),2);
    assert(bits==(h==385 ? 3490676 : 2003739));
    R r=D(3*C,{0,1},P);
    r[0]=mod(r[0]+1,P);
    const Z q=gg(P,norm(r,P));
    std::cout<<h<<" bits "<<bits<<" gcd with N_C "<<q<<"\n";
    assert(q==1);
}
