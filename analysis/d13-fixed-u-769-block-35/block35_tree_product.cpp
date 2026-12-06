#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using U = unsigned long;
using Z = mpz_class;
static_assert(sizeof(U)==8, "LP64 required");
static constexpr U chunk_size=16384;

static Z tree(const U *a,U n){
    if(n<=24){
        Z out=1;
        for(U i=0;i<n;++i) mpz_mul_ui(out.get_mpz_t(),out.get_mpz_t(),a[i]);
        return out;
    }
    Z left=tree(a,n/2);
    Z right=tree(a+n/2,n-n/2);
    return left*right;
}

template<typename Consumer>
static void iterate(U n,U period,const std::vector<U>& mask,Consumer consume){
    for(U off=0;off<n;){
        for(U r:mask){
            if(r>=n-off)break;
            consume(off+r);
        }
        if(n-off<=period)break;
        off+=period;
    }
}

int main(){
    try{
        Z modulus,begin,step;
        U n,period,width;
        if(!(std::cin>>modulus>>begin>>step>>n>>period>>width) ||
           modulus<=1 || begin<=0 || step<=0 || !n || !period || !width ||
           width>period || !begin.fits_ulong_p() || !step.fits_ulong_p())return 2;
        const U a=begin.get_ui(),b=step.get_ui();
        if(n-1>(std::numeric_limits<U>::max()-a)/b)return 2;
        std::vector<U> mask(width);
        for(U& offset:mask)if(!(std::cin>>offset) || offset>=period)return 2;
        if(!std::is_sorted(mask.begin(),mask.end()) ||
           std::adjacent_find(mask.begin(),mask.end())!=mask.end())return 2;
        Z result=1;
        U seen=0,chunks=0;
        std::vector<U> vals;
        vals.reserve(chunk_size);
        auto flush=[&](){
            if(vals.empty())return;
            Z partial=tree(vals.data(),vals.size());
            mpz_mod(partial.get_mpz_t(),partial.get_mpz_t(),modulus.get_mpz_t());
            result*=partial;
            mpz_mod(result.get_mpz_t(),result.get_mpz_t(),modulus.get_mpz_t());
            ++chunks;
            vals.clear();
        };
        iterate(n,period,mask,[&](U x){
            vals.push_back(a+b*x);
            ++seen;
            if(vals.size()==chunk_size)flush();
        });
        flush();
        Z gcd0;
        mpz_gcd(gcd0.get_mpz_t(),result.get_mpz_t(),modulus.get_mpz_t());
        if(gcd0!=1){
            std::vector<U> addresses;
            addresses.reserve(chunk_size);
            auto localize=[&](){
                if(vals.empty())return;
                Z partial=tree(vals.data(),vals.size()),g;
                mpz_gcd(g.get_mpz_t(),partial.get_mpz_t(),gcd0.get_mpz_t());
                if(g!=1){
                    Z value;
                    for(U i=0;i<vals.size();++i){
                        value=vals[i];
                        mpz_gcd(g.get_mpz_t(),value.get_mpz_t(),modulus.get_mpz_t());
                        if(g!=1)std::cout<<"HIT "<<addresses[i]<<" "<<g<<"\n";
                    }
                }
                addresses.clear();
                vals.clear();
            };
            iterate(n,period,mask,[&](U x){
                vals.push_back(a+b*x);
                addresses.push_back(x);
                if(vals.size()==chunk_size)localize();
            });
            localize();
        }
        std::cout<<"END "<<seen<<" "<<gcd0<<" "<<result.get_str(16)<<" "<<chunks<<"\n";
    }catch(const std::exception& e){
        std::cerr<<e.what()<<"\n";
        return 3;
    }
}
