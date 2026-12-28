// Used by: bash code/linegrid.sh 288 40 6 4 13 3 2
#pragma once
#include <cstdint>
#include <cassert>
#include <cstring>
#include <algorithm>
// Nonnegative dyadics with the binary64 bit layout, no floating-point arithmetic.
struct Ceil {
    using U=std::uint64_t;
    using W=__uint128_t;
    static constexpr U B=U(1)<<52;
    U a;
    Ceil():a(0){}
    Ceil(double d){std::memcpy(&a,&d,8);assert(a==0 || (a>=B&&a/B<2047));}
    double show() const {double d;std::memcpy(&d,&a,8);return d;}
    static Ceil pack(int e,U m){
        assert(B<=m&&m<=B*2);
        Ceil d;
        if(e<=0)d.a=B;
        else {
            assert(e<=2046);d.a=U(e-1)*B+m;
            assert(d.a/B<2047);
        }
        return d;
    }
    friend Ceil operator+(Ceil x,Ceil y){
        if(x.a<y.a)std::swap(x,y);
        if(!y.a)return x;
        int e=x.a/B;
        int s=e-int(y.a/B);
        U low=(y.a%B)+B;
        U m=x.a%B+B+(s>=53?1:(((low-1)>>s)+1));
        if(m>=2*B)return pack(e+1,(m+1)>>1);
        return pack(e,m);
    }
    friend Ceil operator*(Ceil x,Ceil y){
        if(!x.a||!y.a)return Ceil();
        W w=W(B+x.a%B)*(B+y.a%B);
        int v=int(w>>105);
        U m=U(((w-1)>>(52+v))+1);
        return pack(int(x.a/B+y.a/B)-1023+v,m);
    }
    Ceil& operator+=(Ceil y){return *this=*this+y;}
};
#ifdef GRID_FLOAT
using Scalar=double;
inline double asdouble(double x){return x;}
#else
using Scalar=Ceil;
inline double asdouble(Ceil x){return x.show();}
#endif
