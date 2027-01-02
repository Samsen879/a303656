// Here: bash code/qmask.sh 4 16 3001 3012
#pragma once
#include "qdirect.hpp"
#include <fstream>
#include <sstream>
namespace masked {
using namespace direct;
struct Partners {
    static constexpr int bound=27;
    static constexpr int nf=20;
    static constexpr int lim=192;
    int which[8192]{},l[lim]{},h[lim]{},k=0;
    U ok[nf][80]{},inv[nf]{},bottom=0,top=0;
    T possible[lim][lim]{},total[lim]{};
    U visits=0,alive=0,M=0;
    int index=0;
    void prepare(int a,int b) {
        must(a>=4&&a<b&&b<=8192&&2*b<=9*a);
        bottom=U(a)<<30;
        top=U(b)<<30;
        int c=a;
        for(string row;getline(cin,row);) {
            istringstream s(row);
            must(k<lim&&bool(s>>l[k]>>h[k]));
            must(l[k]==c&&c<h[k]&&h[k]<=b);
            for(;c<h[k];++c)which[c]=k;
            ++k;
        }
        must(c==b&&k>0&&primes[nf-1]==73);
        for(int j=0;j<nf;++j){
            I f=primes[j];
            inv[j]=~U(0)/f;
            for(I e=0;e<f;++e){
                U z=0;
                for(int r=0;r<64;++r)
                    if((2*e*(2*r+1)+1)%f)z|=U(1)<<r;
                ok[j][e]=z;
            }
        }
    }
    inline void start(U p){
        M=p/2;
        index=which[M>>30];
    }
    inline void add(U w,T v){
        if(w>bound)return;
        ++visits;
        U x=M/w;
        must(x*w==M);
        U a=bottom/x+1,b=(top-1)/x;
        must(a<=w&&w<=b&&b<127);
        U mask=(~U(0)<<(a/2))&((U(1)<<((b+1)/2))-1);
        for(int j=0;j<nf;++j){
            I f=primes[j];
            U d=(T(x)*inv[j])>>64;
            I e=x-d*f;
            mask&=ok[j][e>=f?e-f:e];
        }
        must((mask>>(w/2))&1);
        T& u=total[index];u+=v;must(u>=v);
        int last=-1;
        while(mask){
            U t=2*__builtin_ctzll(mask)+1;
            int j=which[(t*x)>>30];
            if(j!=last){
                T& z=possible[index][j];z+=v;must(z>=v);
                ++alive;last=j;
            }
            mask&=mask-1;
        }
    }
    void save(const char* path)const{
        ofstream f(path);
        must(bool(f));
        f<<"mask "<<k<<' '<<bound<<' '<<nf<<' '<<visits<<' '<<alive<<"\n";
        T s=0;
        for(int i=0;i<k;++i){
            must(total[i]==possible[i][i]);
            f<<l[i]<<' '<<h[i]<<' '<<digits(total[i]);
            for(int j=0;j<k;++j){
                must(total[i]>=possible[i][j]);
                f<<' '<<digits(total[i]-possible[i][j]);
            }
            f<<'\n';
            s+=total[i];must(s>=total[i]);
        }
        f<<"end "<<digits(s)<<'\n';
        f.close();
        must(bool(f));
    }
};
static Partners wheel;
}
