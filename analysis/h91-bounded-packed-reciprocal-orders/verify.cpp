// g++ -O3 -std=c++17 verify.cpp -lgmpxx -lgmp -o verify && ./verify
#include <cassert>
#include <iostream>
#include <vector>
#include <gmpxx.h>

using Z = mpz_class;
using U = unsigned long;
struct Pair { Z x, y; };

Pair mul(const Pair& a, const Pair& b, const Z& mod) {
    Pair c{a.x*b.x+10*a.y*b.y, a.x*b.y+a.y*b.x};
    if (mod != 0) {
        c.x %= mod;
        c.y %= mod;
    }
    return c;
}

Pair power(Pair a, Z n, const Z& mod=0) {
    Pair z{1,0};
    while (n != 0) {
        if (mpz_odd_p(n.get_mpz_t())) z = mul(z,a,mod);
        n /= 2;
        if (n != 0) a = mul(a,a,mod);
    }
    return z;
}

const Pair W{4443,1405}, B{39480499,12484830};
const Z M("398053948983179311191600000");
const Z j("136817663614266234600099");
const Z n("14859089425478202632110960");

Z limb(U h, U floor) {
    U a = 0;
    for (U u=h; u%2==0; u/=2) ++a;
    if (floor == 0) {
        assert(a == 0);
        return power(W,h).x;
    }
    assert(2 <= floor && floor <= a);
    Z z = 1;
    for (U s=floor; s<=a; ++s)
        z *= power(B,h>>(a-s+2)).x;
    return z;
}

Z quotient(U h, U floor, const std::vector<U>& axes) {
    Z top=1, bottom=1;
    for (U mask=0; mask<(1UL<<axes.size()); ++mask) {
        U k=h, parity=0;
        for (U i=0; i<axes.size(); ++i) {
            if ((mask>>i)&1) {
                assert(k%axes[i]==0 && axes[i]%2==1);
                k /= axes[i];
                parity ^= 1;
            }
        }
        (parity ? bottom : top) *= limb(k,floor);
    }
    assert(top%bottom == 0);
    return top/bottom;
}

Pair phase(const Z& N, const Z& index) {
    Z inv, q=31;
    assert(mpz_invert(inv.get_mpz_t(),q.get_mpz_t(),N.get_mpz_t()));
    return mul(power({7969*inv,2520*inv},j,N),power(B,index,N),N);
}

Z root_gcd(const Z& N, const Z& index) {
    const Pair z=phase(N,index);
    const Z y2=z.y*z.y%N;
    const Z F=(4*y2+36)*y2+125;
    Z g;
    mpz_gcd(g.get_mpz_t(),N.get_mpz_t(),F.get_mpz_t());
    return g;
}

Z stripped(Z N) {
    for (Z p : {2,3,5,7,11,23,31,37,41})
        mpz_remove(N.get_mpz_t(),N.get_mpz_t(),p.get_mpz_t());
    return N;
}

#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>

struct Cell { U h, floor; std::vector<U> axes; };
const std::vector<Cell> cells{
    {128205,0,{11,37}}, {258300,2,{25,41}}, {41328,3,{41}},
    {37296,3,{37}}, {55473,0,{41,11}}, {168100,2,{41,25}},
    {242064,3,{41}}, {210125,0,{41,25}}, {52500,2,{25}},
    {61875,0,{5,11}}
};

U rank2(U h) {
    U v=0;
    while (h%2==0) { ++v; h/=2; }
    return v;
}

bool contains(const Cell& c, U m) {
    if (c.h%m || rank2(m)<c.floor) return false;
    for (U d:c.axes) if ((c.h/d)%m==0) return false;
    return true;
}

std::vector<Z> batch(const std::vector<Cell>& rows, U expected_bits) {
    Z N=1,L=1;
    U degree=0;
    for (const Cell& c:rows) {
        assert(M%c.h==0);
        const U F=c.floor==0 ? c.h : c.h-(c.h>>(rank2(c.h)-c.floor+1));
        U selected=F, construction=F;
        for (U a:c.axes) {
            selected=selected/a*(a-1);
            construction=construction/a*(a+1);
        }
        assert(selected%2==0);
        degree+=selected/2;
        assert((656*degree+24)/25<=2600000);
        assert((656*construction+49)/50<=3000000);

        const Z P=stripped(quotient(c.h,c.floor,c.axes));
        Z common,h=c.h;
        mpz_gcd(common.get_mpz_t(),P.get_mpz_t(),N.get_mpz_t());
        assert(common==1);
        N*=P;
        mpz_lcm(L.get_mpz_t(),L.get_mpz_t(),h.get_mpz_t());
    }
    assert(M%L==0 && mpz_sizeinbase(N.get_mpz_t(),2)==expected_bits);

    const Z g=root_gcd(N,n%L);
    std::vector<Z> out(rows.size(),1);
    if (g!=1) {
        for (U i=0;i<rows.size();++i) {
            const Cell& c=rows[i];
            const Z P=stripped(quotient(c.h,c.floor,c.axes));
            mpz_gcd(out[i].get_mpz_t(),P.get_mpz_t(),g.get_mpz_t());
        }
    }
    return out;
}

int main() {
    const rlim_t cap=64ULL*1024*1024;
    const struct rlimit lim{cap,cap};
    if (setrlimit(RLIMIT_AS,&lim)!=0) return 2;

    Z upper=78961000, powered;
    mpz_pow_ui(powered.get_mpz_t(),upper.get_mpz_t(),25);
    assert(powered<(Z(1)<<656));

    const std::vector<Cell> old{
        {142065,0,{11,41}}, {233100,2,{25,37}}, {149184,5,{37}}
    };
    for (U m=1;m<=258300;++m) {
        U hits=0;
        for (const Cell& c:cells) hits+=contains(c,m);
        assert(hits<=1);
        if (hits) {
            assert(630432%m!=0);
            for (const Cell& c:old) assert(!contains(c,m));
        }
    }
    for (U r:{7UL,37UL,41UL}) assert(root_gcd(Z(r),n)==1);
    assert((batch({{693,0,{3,11}}, {861,0,{7,41}}},14954)
            ==std::vector<Z>{199,1}));
    assert(root_gcd(Z(199)*199*199,n)==Z(199)*199);
    const Pair w=phase(Z(199),n), label=mul(w,w,Z(199));
    assert(label.x==44 && label.y==33);
    const Pair clock=power(B,99,Z(199)*199);
    assert(clock.x%199==1 && clock.y%199==0 &&
           (clock.x!=1 || clock.y!=0));
    for (U d:{3UL,11UL}) {
        const Pair c=power(B,99/d,Z(199));
        assert(c.x!=1 || c.y!=0);
    }

    const std::vector<std::vector<U>> plan{{0,2,3,8},{1,4},{5,9},{6},{7}};
    const std::vector<U> widths{2571729,2232043,1622875,2323340,2581489};
    for (U i=0;i<plan.size();i+=2) {
        std::vector<pid_t> workers;
        for (U k=i;k<i+2 && k<plan.size();++k) {
            const pid_t pid=fork();
            assert(pid>=0);
            if (pid==0) {
                std::vector<Cell> rows;
                for (U u:plan[k]) rows.push_back(cells.at(u));
                for (const Z& g:batch(rows,widths[k]))
                    if (g!=1) _exit(1);
                _exit(0);
            }
            workers.push_back(pid);
        }
        for (pid_t pid:workers) {
            int status;
            assert(waitpid(pid,&status,0)==pid);
            assert(WIFEXITED(status) && WEXITSTATUS(status)==0);
        }
    }
    std::cout << "PASS five packed blocks and mixed native control\n";
}
