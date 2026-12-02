#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using U=unsigned long;
using Z=mpz_class;
static_assert(sizeof(U)==8,"LP64 required");
static constexpr U chunk_size=8192;

static Z product_tree(const U *v,U n) {
    if(n<=24){
        Z z=1;
        for(U i=0;i<n;++i)mpz_mul_ui(z.get_mpz_t(),z.get_mpz_t(),v[i]);
        return z;
    }
    Z x=product_tree(v,n/2);
    Z y=product_tree(v+n/2,n-n/2);
    return x*y;
}

static U inverse(U a,U m){
    long x=0,y=1;
    U r=m,t=a%m;
    while(t){
        const U q=r/t;
        const long ny=x-static_cast<long>(q)*y;
        x=y;y=ny;
        const U next=r%t;
        r=t;t=next;
    }
    if(r!=1)throw std::runtime_error("CRT periods are not coprime");
    const long m0=static_cast<long>(m);
    return static_cast<U>((x%m0+m0)%m0);
}

static std::vector<U> read_set(U length,U modulus){
    if(!length || length>modulus)throw std::runtime_error("invalid mask size");
    std::vector<U> values(length);
    for(U& r:values)if(!(std::cin>>r) || r>=modulus)
        throw std::runtime_error("invalid mask entry");
    if(!std::is_sorted(values.begin(),values.end()) ||
       std::adjacent_find(values.begin(),values.end())!=values.end())
        throw std::runtime_error("mask is not strictly increasing");
    return values;
}
struct Gate{
    U p;
    std::vector<unsigned char> pass;
};

int main(int argc,char **argv){
    try{
        const bool transpose=argc==2 && std::string(argv[1])=="--transpose";
        if(argc!=1 && !transpose)return 2;
        Z modulus,a0,b0;
        U n,P,Q,L1,L2,L3,L4,L5;
        if(!(std::cin>>modulus>>a0>>b0>>n>>P>>Q>>L1>>L2>>L3>>L4>>L5) ||
           modulus<=1 || a0<=0 || b0<=0 || !a0.fits_ulong_p() || !b0.fits_ulong_p() ||
           !n || P<2 || Q<2 || P>1000000000UL || Q>1000000000UL || L3>16 || L4>64 || L5>100000)return 2;
        const U a=a0.get_ui(),b=b0.get_ui(),stride=P*Q;
        if(n-1>(std::numeric_limits<U>::max()-a)/b)return 2;
        const auto M1=read_set(L1,P);
        const auto M2=read_set(L2,Q);
        std::vector<Gate> gates;
        for(U i=0;i<L3;++i){
            U p,k;
            if(!(std::cin>>p>>k) || p<2 || p>1000)return 2;
            Gate entry{p,std::vector<unsigned char>(p,0)};
            for(U r:read_set(k,p))entry.pass[r]=1;
            gates.push_back(std::move(entry));
        }
        // Sparse union of residue cylinders, followed by exact terminal atoms.
        std::vector<std::pair<U,std::vector<U>>> cylinders;
        for(U i=0;i<L4;++i){
            U m,k;
            if(!(std::cin>>m>>k) || m<2)return 2;
            cylinders.emplace_back(m,read_set(k,m));
        }
        const auto atoms=L5?read_set(L5,std::numeric_limits<U>::max()):std::vector<U>{};
        auto depth_ok=[&](U address){
            if(cylinders.empty() && atoms.empty())return true;
            for(const auto& [m,allowed]:cylinders){
                if(std::binary_search(allowed.begin(),allowed.end(),address%m))return true;
            }
            return std::binary_search(atoms.begin(),atoms.end(),address);
        };
        auto iterate=[&](auto visit){
            const U M=transpose?Q:P,N=transpose?P:Q;
            const U u=inverse(M,N);
            const auto& outer=transpose?M2:M1;
            const auto& inner=transpose?M1:M2;
            for(U y:outer){
                const U y0=y%N;
                for(U z:inner){
                    const U x0=y+M*((z+N-y0)*u%N);
                    for(U x=x0;x<n;){
                        const U ell=a+b*x;
                        bool good=true;
                        const U address=transpose?x:ell;
                        for(const Gate& g:gates){
                            if(!g.pass[address%g.p]){good=false;break;}
                        }
                        visit(x,ell,good?(depth_ok(address)?2:1):0);
                        if(n-x<=stride)break;
                        x+=stride;
                    }
                }
            }
        };
        U visited=0,screened=0,terms=0,sum=0,reductions=0;
        Z product=1;
        std::vector<U> chunk;
        chunk.reserve(chunk_size);
        auto flush=[&](){
            if(chunk.empty())return;
            const Z q=product_tree(chunk.data(),chunk.size());
            Z rem;
            mpz_mod(rem.get_mpz_t(),q.get_mpz_t(),modulus.get_mpz_t());
            product*=rem;
            mpz_mod(product.get_mpz_t(),product.get_mpz_t(),modulus.get_mpz_t());
            ++reductions;
            chunk.clear();
        };
        iterate([&](U x,U ell,int status){
            ++visited;
            if(status==0)return;
            ++screened;
            if(status!=2)return;
            ++terms;
            sum+=x;
            if(transpose){
                mpz_mul_ui(product.get_mpz_t(),product.get_mpz_t(),ell);
                mpz_mod(product.get_mpz_t(),product.get_mpz_t(),modulus.get_mpz_t());
                ++reductions;
            }else{
                chunk.push_back(ell);
                if(chunk.size()==chunk_size)flush();
            }
        });
        flush();
        Z g;
        mpz_gcd(g.get_mpz_t(),product.get_mpz_t(),modulus.get_mpz_t());
        if(g!=1){
            std::vector<std::pair<U,U>> hits;
            iterate([&](U x,U ell,int status){
                if(status!=2)return;
                Z h;
                mpz_gcd_ui(h.get_mpz_t(),g.get_mpz_t(),ell);
                if(h!=1)hits.emplace_back(x,h.get_ui());
            });
            std::sort(hits.begin(),hits.end());
            for(auto [x,h]:hits)std::cout<<"HIT "<<x<<" "<<h<<"\n";
        }
        std::cout<<"END "<<visited<<" "<<screened<<" "<<terms<<" "<<sum<<" "<<g<<" "
                 <<product.get_str(16)<<" "<<reductions<<"\n";
    }catch(const std::exception& e){
        std::cerr<<e.what()<<"\n";
        return 3;
    }
}
