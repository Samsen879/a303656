#include <gmpxx.h>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <algorithm>
#include <cassert>

#ifndef DIM
#define DIM 16
#endif
using I=mpz_class;
constexpr int n=DIM, depth=(n==16 ? 280000 : 330000);
static_assert(n==16 || n==19);
static_assert(sizeof(unsigned long)>=8);
using Vec=std::array<I,n>;
using Mat=std::array<Vec,n>;
using DVec=std::array<double,n>;
using DMat=std::array<DVec,n>;

double scale(const I& x,long base) {
    long e;
    double v=mpz_get_d_2exp(&e,x.get_mpz_t());
    return std::ldexp(v,e-base);
}

// Floating point selects integer row operations only.
void reduce(Mat& B,Vec& S) {
    long sh=0;
    for(auto& row:B) for(auto& x:row)
        sh=std::max(sh,long(mpz_sizeinbase(x.get_mpz_t(),2)));
    int k=1;
    while(k<n) {
        DMat O{}, M{};
        DVec D{};
        for(int i=0;i<=k;++i) {
            DVec v;
            for(int h=0;h<n;++h) O[i][h]=v[h]=scale(B[i][h],sh);
            for(int j=0;j<i;++j) {
                double ip=0;
                for(int h=0;h<n;++h) ip+=v[h]*O[j][h];
                M[i][j]=ip/D[j];
                for(int h=0;h<n;++h) O[i][h]-=M[i][j]*O[j][h];
            }
            for(double x:O[i]) D[i]+=x*x;
            if(!(D[i]>0)) std::abort();
        }
        for(int j=k-1;j>=0;--j) {
            double qd=std::round(M[k][j]);
            if(std::abs(qd)>1e12) std::abort();
            long q=long(qd);
            if(q!=0) {
                for(int h=0;h<n;++h) B[k][h]-=q*B[j][h];
                S[k]-=q*S[j];
                for(int h=0;h<j;++h) M[k][h]-=q*M[j][h];
                M[k][j]-=q;
            }
        }
        if(D[k]>=(0.75-M[k][k-1]*M[k][k-1])*D[k-1]) ++k;
        else {
            std::swap(B[k],B[k-1]);
            std::swap(S[k],S[k-1]);
            k=std::max(k-1,1);
        }
    }
}

int main() {
    I C("20186395111860173428050"), U=696150;
    I K=C-U*(127L*103*131*151+1)/2;
    I P,three=3;
    mpz_ui_pow_ui(P.get_mpz_t(),5,depth);
    std::array<I,4> E={0,C/2,(K+U)/2,K/2};
    Mat B{};
    Vec S{};
    int t=0;
    auto append=[&](I exponent) {
        mpz_powm(S[t].get_mpz_t(),three.get_mpz_t(),
                 exponent.get_mpz_t(),P.get_mpz_t());
        B[t][t]=1;
        ++t;
    };
    for(int i=0;i<4;++i) for(int j=i;j<4;++j)
        append(E[i]+E[j]);
#if DIM == 16
    for(int i=1;i<4;++i) for(int j=i;j<4;++j)
        append(E[i]+E[j]+K);
#else
    for(int i=1;i<4;++i) for(int j=i;j<4;++j)
        for(int k=j;k<4;++k) if(t<19)
            append(E[i]+E[j]+E[k]);
#endif
    assert(t==n);
    const Vec g=S;
    for(int d=0;d<depth;d+=12) {
        unsigned long m=1;
        for(int u=d;u<std::min(depth,d+12);++u) m*=5;
        int i=0;
        while(i<n && mpz_divisible_ui_p(S[i].get_mpz_t(),5)) ++i;
        assert(i<n);
        I mod=m,inv;
        assert(mpz_invert(inv.get_mpz_t(),S[i].get_mpz_t(),mod.get_mpz_t()));
        for(int j=0;j<n;++j) if(j!=i) {
            auto q=mpz_fdiv_ui(S[j].get_mpz_t(),m)*inv.get_ui()%m;
            for(int h=0;h<n;++h) B[j][h]-=q*B[i][h];
            S[j]-=q*S[i];
            assert(mpz_divisible_ui_p(S[j].get_mpz_t(),m));
            mpz_divexact_ui(S[j].get_mpz_t(),S[j].get_mpz_t(),m);
        }
        for(auto& x:B[i]) x*=m;
        reduce(B,S);
        if(d%12000==0) std::cerr<<d<<'\n';
    }

    for(auto& row:B) {
        I sum=0;
        for(int j=0;j<n;++j) sum+=row[j]*g[j];
        assert(sum%P==0);
    }
    for(int j=0;j<n;++j) {
        for(int i=0;i<n;++i) {
            I x;
            mpz_fdiv_q_2exp(x.get_mpz_t(),B[i][j].get_mpz_t(),40000);
            std::cout<<x<<' ';
        }
        std::cout<<'\n';
    }

    // Exact fraction-free determinant. Row swaps affect only its sign.
    I prev=1;
    for(int k=0;k<n-1;++k) {
        int j=k;
        while(j<n && B[j][k]==0) ++j;
        assert(j<n);
        std::swap(B[j],B[k]);
        I pivot=B[k][k];
        for(int i=k+1;i<n;++i) {
            for(int j=k+1;j<n;++j) {
                I x=pivot*B[i][j]-B[i][k]*B[k][j];
                assert(mpz_divisible_p(x.get_mpz_t(),prev.get_mpz_t()));
                mpz_divexact(B[i][j].get_mpz_t(),x.get_mpz_t(),prev.get_mpz_t());
            }
            B[i][k]=0;
        }
        prev=pivot;
    }
    assert(abs(B[n-1][n-1])==P);
    std::cout<<"det=5^"<<depth<<'\n';
}
