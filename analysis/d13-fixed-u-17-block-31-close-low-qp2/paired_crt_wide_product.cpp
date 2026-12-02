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

static Z product_tree(const U *v,U n,const Z& base) {
    if(n<=24){
        Z z=1,factor;
        for(U i=0;i<n;++i){
            mpz_add_ui(factor.get_mpz_t(),base.get_mpz_t(),v[i]);
            z*=factor;
        }
        return z;
    }
    Z x=product_tree(v,n/2,base);
    Z y=product_tree(v+n/2,n-n/2,base);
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
    U p,origin;
    std::vector<unsigned char> pass;
};
struct Cylinder{
    U modulus,origin;
    std::vector<U> allowed;
};

static U shifted_residue(U origin,U offset,U modulus){
    const U r=origin+offset%modulus;
    return r>=modulus?r-modulus:r;
}

int main(int argc,char **argv){
    try{
        const bool transpose=argc==2 && std::string(argv[1])=="--transpose";
        if(argc!=1 && !transpose)return 2;
        Z modulus,a0,b0;
        U n,P,Q,L1,L2,L3,L4,L5;
        if(!(std::cin>>modulus>>a0>>b0>>n>>P>>Q>>L1>>L2>>L3>>L4>>L5) ||
           modulus<=1 || a0<=0 || b0<=0 || !b0.fits_ulong_p() ||
           !n || P<2 || Q<2 || P>1000000000UL || Q>1000000000UL || L3>16 || L4>64 || L5>100000)return 2;
        const U b=b0.get_ui(),stride=P*Q;
        if(n-1>std::numeric_limits<U>::max()/b)return 2;
        const auto M1=read_set(L1,P);
        const auto M2=read_set(L2,Q);
        std::vector<Gate> gates;
        for(U i=0;i<L3;++i){
            U p,k;
            if(!(std::cin>>p>>k) || p<2 || p>1000)return 2;
            Gate entry{p,transpose?0:mpz_fdiv_ui(a0.get_mpz_t(),p),std::vector<unsigned char>(p,0)};
            for(U r:read_set(k,p))entry.pass[r]=1;
            gates.push_back(std::move(entry));
        }
        // Sparse union of residue cylinders, followed by exact terminal atoms.
        std::vector<Cylinder> cylinders;
        for(U i=0;i<L4;++i){
            U m,k;
            if(!(std::cin>>m>>k) || m<2 || m>std::numeric_limits<U>::max()/2)return 2;
            cylinders.push_back(Cylinder{m,transpose?0:mpz_fdiv_ui(a0.get_mpz_t(),m),read_set(k,m)});
        }
        const auto atoms=L5?read_set(L5,std::numeric_limits<U>::max()):std::vector<U>{};
        auto depth_ok=[&](U address){
            if(cylinders.empty() && atoms.empty())return true;
            for(const auto& [m,origin,allowed]:cylinders){
                if(std::binary_search(allowed.begin(),allowed.end(),shifted_residue(origin,address,m)))return true;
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
                        const U delta=b*x;
                        bool good=true;
                        const U address=transpose?x:delta;
                        for(const Gate& g:gates){
                            if(!g.pass[shifted_residue(g.origin,address,g.p)]){good=false;break;}
                        }
                        visit(x,delta,good?(depth_ok(address)?2:1):0);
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
            const Z q=product_tree(chunk.data(),chunk.size(),a0);
            Z rem;
            mpz_mod(rem.get_mpz_t(),q.get_mpz_t(),modulus.get_mpz_t());
            product*=rem;
            mpz_mod(product.get_mpz_t(),product.get_mpz_t(),modulus.get_mpz_t());
            ++reductions;
            chunk.clear();
        };
        iterate([&](U x,U delta,int status){
            ++visited;
            if(status==0)return;
            ++screened;
            if(status!=2)return;
            ++terms;
            sum+=x;
            if(transpose){
                Z factor;
                mpz_add_ui(factor.get_mpz_t(),a0.get_mpz_t(),delta);
                product*=factor;
                mpz_mod(product.get_mpz_t(),product.get_mpz_t(),modulus.get_mpz_t());
                ++reductions;
            }else{
                chunk.push_back(delta);
                if(chunk.size()==chunk_size)flush();
            }
        });
        flush();
        Z g;
        mpz_gcd(g.get_mpz_t(),product.get_mpz_t(),modulus.get_mpz_t());
        if(g!=1){
            std::vector<std::pair<U,Z>> hits;
            iterate([&](U x,U delta,int status){
                if(status!=2)return;
                Z factor,h;
                mpz_add_ui(factor.get_mpz_t(),a0.get_mpz_t(),delta);
                mpz_gcd(h.get_mpz_t(),g.get_mpz_t(),factor.get_mpz_t());
                if(h!=1)hits.emplace_back(x,std::move(h));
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
