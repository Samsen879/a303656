#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <iostream>

using I = mpz_class;
constexpr int n = 20;
using Vec = std::array<I,n>;
using Mat = std::array<Vec,n>;
using DVec = std::array<double,n>;
using DMat = std::array<DVec,n>;

double scale(const I& x, long base) {
    long e;
    double v = mpz_get_d_2exp(&e,x.get_mpz_t());
    return std::ldexp(v,e-base);
}

void reduce(Mat& B, Vec& S) {
    long sh = 0;
    for (auto& row : B)
        for (auto& x : row)
            sh = std::max(sh,long(mpz_sizeinbase(x.get_mpz_t(),2)));
    int k = 1;
    while (k < n) {
        DMat O{}, M{};
        DVec D{};
        for (int i=0; i<=k; ++i) {
            DVec v;
            for (int h=0; h<n; ++h) O[i][h]=v[h]=scale(B[i][h],sh);
            for (int j=0; j<i; ++j) {
                double ip=0;
                for (int h=0; h<n; ++h) ip+=v[h]*O[j][h];
                M[i][j]=ip/D[j];
                for (int h=0; h<n; ++h) O[i][h]-=M[i][j]*O[j][h];
            }
            for (double x : O[i]) D[i]+=x*x;
            if (!(D[i]>0)) std::abort();
        }
        for (int j=k-1; j>=0; --j) {
            double qd=std::round(M[k][j]);
            if (std::abs(qd)>1e12) std::abort();
            long q=long(qd);
            if (q) {
                for (int h=0; h<n; ++h) B[k][h]-=q*B[j][h];
                S[k]-=q*S[j];
                for (int h=0; h<j; ++h) M[k][h]-=q*M[j][h];
                M[k][j]-=q;
            }
        }
        if (D[k]>=(0.75-M[k][k-1]*M[k][k-1])*D[k-1]) ++k;
        else {
            std::swap(B[k],B[k-1]);
            std::swap(S[k],S[k-1]);
            k=std::max(k-1,1);
        }
    }
}

int main() {
    constexpr int depth=170000;
    I C("20186395111860173428050"), U=696150;
    I K=C-U*(127L*103*131*151+1)/2;
    I five=5,three=3,P;
    mpz_pow_ui(P.get_mpz_t(),five.get_mpz_t(),depth);
    std::array<I,4> E={0,C/2,(K+U)/2,K/2};
    Mat B{};
    Vec S{};
    int t=0;
    for (int i=0; i<4; ++i) for (int j=i; j<4; ++j) {
        I e=E[i]+E[j];
        mpz_powm(S[t].get_mpz_t(),three.get_mpz_t(),e.get_mpz_t(),P.get_mpz_t());
        B[t][t]=1;
        ++t;
    }
    
    I root=2;
    for (int bits=1; bits<depth; bits*=2) {
        I mod,inv,den=2*root;
        mpz_pow_ui(mod.get_mpz_t(),five.get_mpz_t(),std::min(depth,2*bits));
        assert(mpz_invert(inv.get_mpz_t(),den.get_mpz_t(),mod.get_mpz_t()));
        root=(root-(root*root+1)*inv)%mod;
        if (root<0) root+=mod;
    }
    assert((root*root+1)%P==0);
    for (int i=0; i<10; ++i) {
        S[i+10]=S[i]*root%P;
        B[i+10][i+10]=1;
    }
    const Vec g=S;
    for (int d=0; d<depth; d+=8) {
        unsigned long m=1;
        for (int u=d; u<std::min(depth,d+8); ++u) m*=5;
        int i=0;
        while (i<n && mpz_divisible_ui_p(S[i].get_mpz_t(),5)) ++i;
        if (i==n) return 1;
        I mod=m,inv;
        if (!mpz_invert(inv.get_mpz_t(),S[i].get_mpz_t(),mod.get_mpz_t())) return 1;
        for (int j=0; j<n; ++j) if (j!=i) {
            auto q=mpz_fdiv_ui(S[j].get_mpz_t(),m)*inv.get_ui()%m;
            for (int h=0; h<n; ++h) B[j][h]-=q*B[i][h];
            S[j]-=q*S[i];
            if (!mpz_divisible_ui_p(S[j].get_mpz_t(),m)) return 1;
            mpz_divexact_ui(S[j].get_mpz_t(),S[j].get_mpz_t(),m);
        }
        for (auto& x : B[i]) x*=m;
        reduce(B,S);
    }
    for (auto& row : B) {
        I sum=0;
        for (int j=0; j<n; ++j) sum+=row[j]*g[j];
        assert(sum%P==0);
    }
    for (int j=0; j<n; ++j) {
        for (int i=0; i<n; ++i) {
            I x;
            mpz_fdiv_q_2exp(x.get_mpz_t(),B[i][j].get_mpz_t(),18981);
            std::cout<<x<<' ';
        }
        std::cout<<'\n';
    }
    I prev=1;
    for (int k=0; k<n-1; ++k) {
        int j=k;
        while (j<n && B[j][k]==0) ++j;
        assert(j<n);
        std::swap(B[j],B[k]);
        I h=B[k][k];
        for (int i=k+1; i<n; ++i) {
            for (int j=k+1; j<n; ++j) {
                I v=h*B[i][j]-B[i][k]*B[k][j];
                assert(mpz_divisible_p(v.get_mpz_t(),prev.get_mpz_t()));
                mpz_divexact(B[i][j].get_mpz_t(),v.get_mpz_t(),prev.get_mpz_t());
            }
            B[i][k]=0;
        }
        prev=h;
    }
    assert(abs(B[n-1][n-1])==P);
    std::cout<<"det=5^"<<depth<<'\n';
}
