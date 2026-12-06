#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <gmpxx.h>
#include <sys/resource.h>

using Z = mpz_class;
using U = unsigned long;
struct Pair { Z a,b; };

size_t live=0, peak=0, stages[3]{};
int stage=0;
size_t byte_cap=64ULL<<20;
void start(int s) {
    stage=s;
    stages[s]=live;
}
void* acquire(size_t n) {
    if (n>byte_cap-live) {
        std::fprintf(stderr,"GMP payload limit at %zu + %zu bytes\n",live,n);
        std::abort();
    }
    void* p=std::malloc(n);
    if (!p) {
        std::fprintf(stderr,"address-space allocation failed at stage %d: %zu + %zu GMP bytes\n",
                     stage,live,n);
        std::abort();
    }
    live+=n;
    peak=std::max(peak,live);
    stages[stage]=std::max(stages[stage],live);
    return p;
}
void release(void* p,size_t n) {
    assert(live>=n);
    live-=n;
    std::free(p);
}
void* replace(void* p,size_t old,size_t n) {
    // Count both blocks as live during growth.
    void* q=acquire(n);
    std::memcpy(q,p,std::min(old,n));
    release(p,old);
    return q;
}

Pair wpower(U k) {
    Pair x{1,0};
    for(U i=0;i<k;++i) {
        // This linear recurrence is not used for the large clock.
        const Pair y{3*x.a+10*x.b,x.a+3*x.b};
        x=y;
    }
    return x;
}
Pair wfast(U k) {
    Pair x{1,0},a{3,1};
    auto mul=[](const Pair& x,const Pair& y) -> Pair {
        return {x.a*y.a+10*x.b*y.b,x.a*y.b+x.b*y.a};
    };
    while(k) {
        if(k&1) x=mul(x,a);
        k>>=1;
        if(k) a=mul(a,a);
    }
    return x;
}
Z mod(const Z& a,const Z& N) {
    Z r;
    mpz_mod(r.get_mpz_t(),a.get_mpz_t(),N.get_mpz_t());
    return r;
}
Z inv(const Z& a,const Z& N) {
    Z r;
    if (!mpz_invert(r.get_mpz_t(),a.get_mpz_t(),N.get_mpz_t())) std::abort();
    return r;
}
Z powmod(const Z& a,const Z& e,const Z& N) {
    Z r;
    mpz_powm(r.get_mpz_t(),a.get_mpz_t(),e.get_mpz_t(),N.get_mpz_t());
    return r;
}
Z gcd(const Z& a,const Z& b) {
    Z r;
    mpz_gcd(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return r;
}
size_t bits(const Z& a) { return mpz_sizeinbase(a.get_mpz_t(),2); }

struct Ring {
    const Z& c;
    Z h;
    U w;
    size_t product_peak=0;
    Ring(const Z& base,U word) : c(base),h(base/2),w(word) { assert(c>1000); }

    Pair reduce(Pair x) const {
        for(int pass=0;pass<3;++pass) {
            Z q,r,z=x.a+h;
            mpz_fdiv_qr(q.get_mpz_t(),r.get_mpz_t(),z.get_mpz_t(),c.get_mpz_t());
            x.a=r-h;
            x.b+=q;
            if(x.b>=-h-5 && x.b<=h+5) return x;
            z=x.b+h;
            mpz_fdiv_qr(q.get_mpz_t(),r.get_mpz_t(),z.get_mpz_t(),c.get_mpz_t());
            x.b=r-h;
            x.a-=3*q;
        }
        std::abort();
    }
    Pair digits(const Z& a,const Z& b) {
        assert(abs(a)<c && abs(b)<c);
        Pair out{0,0};
        if(!w) {
            const Z z=a*b;
            product_peak=std::max(product_peak,bits(z));
            mpz_tdiv_qr(out.b.get_mpz_t(),out.a.get_mpz_t(),z.get_mpz_t(),c.get_mpz_t());
            return out;
        }
        assert(w%GMP_NUMB_BITS==0);
        const Z x=abs(a);
        const auto* limbs=mpz_limbs_read(b.get_mpz_t());
        const U stride=w/GMP_NUMB_BITS;
        const U n=mpz_size(b.get_mpz_t());
        Z piece,z,q;
        for(U i=(n+stride-1)/stride;i-- > 0;) {
            const U begin=i*stride, count=std::min(stride,n-begin);
            mpz_import(piece.get_mpz_t(),count,-1,sizeof(mp_limb_t),0,
                       GMP_NAIL_BITS,limbs+begin);
            mpz_mul_2exp(z.get_mpz_t(),out.a.get_mpz_t(),w);
            mpz_addmul(z.get_mpz_t(),x.get_mpz_t(),piece.get_mpz_t());
            product_peak=std::max(product_peak,bits(z));
            mpz_fdiv_qr(q.get_mpz_t(),out.a.get_mpz_t(),z.get_mpz_t(),c.get_mpz_t());
            out.b<<=w;
            out.b+=q;
        }
        assert(out.a<c && out.b<c);
        if ((a<0)!=(b<0)) { out.a=-out.a; out.b=-out.b; }
        return out;
    }
    Pair times(const Pair& a,const Pair& b) {
        Pair z=digits(a.a,b.a);
        {
            const Pair t=digits(a.b,b.b);
            z.a-=3*t.a;
            z.b-=3*t.b;
        }
        {
            const Pair t=digits(a.a,b.b);
            z.a-=(&a==&b?6:3)*t.b;
            z.b+=(&a==&b?2:1)*t.a;
        }
        if (&a!=&b) {
            const Pair t=digits(a.b,b.a);
            z.a-=3*t.b;
            z.b+=t.a;
        }
        return reduce(std::move(z));
    }
    Pair raise(const Pair& a,const Z& e) {
        Pair x{1,0};
        for(mp_bitcnt_t i=bits(e);i-- >0;) {
            x=times(x,x);
            if(mpz_tstbit(e.get_mpz_t(),i)) x=times(x,a);
        }
        return x;
    }
    Pair inv31() const {
        const U c31=mpz_fdiv_ui(c.get_mpz_t(),31),q=(c31*c31+3)%31;
        U k=0;
        while(k<31 && (1+k*q)%31) ++k;
        assert(k<31);
        const Z mid=Z(k)*c;
        const Z hi=mid/31, lo=((mid%31)*c+3*k+1)/31;
        assert(((mid%31)*c+3*k+1)%31==0);
        return reduce({lo,hi});
    }
};

Z scalar_value(const Z& r,const Z& modn,const Z& j,const Z& n) {
    const Z a=mod((7969+2520*r)*inv(31,modn),modn);
    const Z b=mod(39480499+12484830*r,modn);
    const Z w=mod(powmod(a,j,modn)*powmod(b,n,modn),modn);
    const Z z=mod(w*w,modn);
    Z f=1;
    for (U k:{356UL,49286UL,356UL,1UL}) f=mod(f*z+k,modn);
    return f;
}
void controls(const Z& j,const Z& n) {
    const Pair t=wpower(33);
    const Z c=2*t.a,p=199,p3=p*p*p;
    const Z s0=mod(-20*t.b,p);
    assert(mod(c*c+3,p)==0 && s0==127);
    Z s=s0;
    for(int i=0;i<2;++i) s=mod(s-(s*s-10)*inv(2*s,p3),p3);
    assert(mod(s*s-10,p3)==0 && gcd(p3,scalar_value(s,p3,j,n))==p*p);
    const Z B=39480499+12484830*s;
    assert(powmod(B,99,p)==1 && powmod(B,99,p*p)!=1);
    assert(powmod(B,33,p)!=1 && powmod(B,9,p)!=1);
    const Z q=991,Y=mod(c*c+2,q);
    Z a=2,b=Y;
    for(int i=0;i<8;++i) {
        Z z=mod(Y*b-a,q);
        a=b;
        b=z;
    }
    assert(mod(-20*t.b*Y*(Y-1)*(Y-2)*a,q)==694);
    assert(mod(((Y-1)*Y-4)*Y*Y+4*Y+1,q)==0);
    assert(powmod(697,495,q)==1 && scalar_value(694,q,j,n)==282);
    for(U r:{3UL,5UL,11UL}) assert(powmod(697,495/r,q)!=1);
}

int main(int argc,char** argv) {
    const char* mode=argc>1 ? argv[1] : "stream";
    assert(!std::strcmp(mode,"stream") || !std::strcmp(mode,"wide") ||
           !std::strcmp(mode,"explicit"));
    const U as_mib=argc>2 ? std::strtoul(argv[2],nullptr,10) : 64;
    if(argc>3) byte_cap=std::strtoul(argv[3],nullptr,10);
    const rlim_t bytes=static_cast<rlim_t>(as_mib)<<20;
    const struct rlimit cap{bytes,bytes};
    if(setrlimit(RLIMIT_AS,&cap)!=0) return 2;
    mp_set_memory_functions(acquire,replace,release);

    {
        const Z J("136817663614266234600099"), N("14859089425478202632110960");
        const Z M("398053948983179311191600000");
        const U m=529515,a=882525;
        assert(3*a==5*m && M%m==0 && m%(9*5)==0);
        controls(J,N);
        Z c,b;
        {
            Pair t=wfast(a);
            c=2*t.a;
            b=std::move(t.b);
        }
        assert(bits(c)==2315273 && c%2==0);
        const Z c31=c%31;
        assert((c31*c31+3)%31!=0);
        Z result;
        size_t product_peak=0, terminal_bits=0;
        Z terminal_q;
        if(!std::strcmp(mode,"explicit")) {
            start(1);
            const Z Q=c*c+3,s=mod(-20*b,Q);
            assert(bits(Q)==4630545 && mod(s*s-10,Q)==0);
            assert(powmod(39480499+12484830*s,m,Q)==1);
            const Z F=scalar_value(s,Q,J,N%m);
            start(2);
            result=gcd(Q,F);
            terminal_bits=bits(F);
        } else {
            start(1);
            const U word=4096*GMP_NUMB_BITS;
            Ring R(c,!std::strcmp(mode,"wide")?0:word);
            if(R.w) assert(bits(c)+R.w+1<=2600000);
            Pair F;
            {
                const Pair s=R.reduce({-20*b,0});
                const Pair s2=R.times(s,s);
                assert(s2.a==10 && s2.b==0);
                const Pair A=R.times(R.reduce({7969+2520*s.a,2520*s.b}),R.inv31());
                const Pair B=R.reduce({39480499+12484830*s.a,12484830*s.b});
                const Pair WB=R.raise(B,N%m);
                const Pair w=R.times(R.raise(A,J),WB);
                const Pair z=R.times(w,w);
                F={1,0};
                for(U k:{356UL,49286UL,356UL,1UL}) {
                    F=R.times(F,z);
                    F.a+=k;
                    F=R.reduce(std::move(F));
                }
            }
            product_peak=R.product_peak;
            if(R.w) assert(product_peak<=2600000);
            start(2);
            if(F.b<0) { F.a=-F.a; F.b=-F.b; }
            if(F.b==0) {
                const Z d=abs(F.a);
                assert(d>0);
                terminal_bits=bits(d);
                result=gcd(d,mod(powmod(c,2,d)+3,d));
            } else {
                Z r;
                mpz_fdiv_qr(terminal_q.get_mpz_t(),r.get_mpz_t(),c.get_mpz_t(),F.b.get_mpz_t());
                const Z d=F.a+c*F.b, u=3-terminal_q*F.a+c*r;
                assert(d>0);
                terminal_bits=bits(d);
                result=gcd(d,u);
            }
        }
        assert(result==1);
        std::cout<<mode<<" gcd "<<result<<" process cap MiB "<<as_mib
                 <<" biggest phase product bits "<<product_peak
                 <<" terminal residue bits "<<terminal_bits<<" terminal q "<<terminal_q
                 <<" GMP payload peaks "<<stages[0]<<' '<<stages[1]<<' '
                 <<stages[2]<<" total "<<peak<<'\n';
    }
    assert(live==0);
}
