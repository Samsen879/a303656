#include <gmpxx.h>
#include <algorithm>
#include <limits>
#include <utility>
#include <string>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Z = mpz_class;
using Vec = std::vector<Z>;

struct Ring {
    Z modulus;
    Z mod(Z a) const {
        mpz_mod(a.get_mpz_t(),a.get_mpz_t(),modulus.get_mpz_t());return a;
    }
    Z inv(const Z &x) const {
        Z y;
        if(!mpz_invert(y.get_mpz_t(),x.get_mpz_t(),modulus.get_mpz_t()))
            throw std::runtime_error("nonunit interpolation denominator");
        return y;
    }
    Z gcd(const Z &x) const {
        Z z;mpz_gcd(z.get_mpz_t(),x.get_mpz_t(),modulus.get_mpz_t());return z;
    }
};

// Genuine integer convolution in a radix large enough to prevent all carries.
static Z pack(const Vec &a,size_t words) {
    std::vector<uint64_t> buf(a.size()*words,0);
    for(size_t i=0;i<a.size();++i){
        size_t used=0;
        mpz_export(buf.data()+i*words,&used,-1,sizeof(uint64_t),0,0,a[i].get_mpz_t());
        if(used>words)throw std::runtime_error("radix overflow");
    }
    Z x;
    mpz_import(x.get_mpz_t(),buf.size(),-1,sizeof(uint64_t),0,0,buf.data());
    return x;
}
using Index = unsigned long;
static_assert(sizeof(Index)>=8,"LP64 unsigned long required");

struct Work {
    Index plans=0, inversions=0, kernel_coeffs=0, convolutions=0;
    Index input_coeffs=0, peak_coeffs=0, seed_factors=0, tail_factors=0;
};
static Work work;

static Z inverse(const Ring &ring,const Z &value) {
    ++work.inversions;
    return ring.inv(value);
}

struct ShiftPlan {
    Vec weights, scales;
    Z kernel;
    Index words=0, kernel_size=0;
};

static ShiftPlan prepare(const Ring &ring,const Vec &ifac,Index degree,
                         long alpha,long lambda,Index count) {
    if(!count || lambda<=0)throw std::runtime_error("invalid shift dimensions");
    ShiftPlan plan;
    const Index terms=degree+count;
    plan.weights.resize(degree+1);
    plan.scales.resize(count);
    plan.kernel_size=terms;

    Vec prefix(terms+1),den_inverse(terms);
    std::vector<long> den(terms);
    for(Index j=0;j<=degree;++j){
        Z w=ifac[j]*ifac[degree-j];
        if((degree-j)&1)w=-w;
        plan.weights[j]=ring.mod(w);
    }
    prefix[0]=1;
    for(Index j=0;j<terms;++j){
        den[j]=alpha+lambda*(static_cast<long>(j)-static_cast<long>(degree));
        prefix[j+1]=ring.mod(prefix[j]*den[j]);
    }
    Z current=inverse(ring,prefix.back());
    for(Index j=terms;j>0;){
        --j;
        den_inverse[j]=ring.mod(current*prefix[j]);
        current=ring.mod(current*den[j]);
    }
    Z factor=prefix[degree+1];
    if(lambda!=1){
        Z u=inverse(ring,Z(lambda)),pow_scale;
        mpz_powm_ui(pow_scale.get_mpz_t(),u.get_mpz_t(),degree,ring.modulus.get_mpz_t());
        factor=ring.mod(factor*pow_scale);
    }
    for(Index j=0;j<count;++j){
        plan.scales[j]=factor;
        if(j+1<count)factor=ring.mod(ring.mod(factor*den_inverse[j])*den[j+degree+1]);
    }
    prefix.clear();prefix.shrink_to_fit();
    const auto bits=mpz_sizeinbase(ring.modulus.get_mpz_t(),2);
    Index extra_bits=0;
    for(Index k=std::min(degree+1,terms);k;k>>=1)++extra_bits;
    plan.words=(2*bits+extra_bits+63)/64;
    plan.kernel=pack(den_inverse,plan.words);
    ++work.plans;
    work.kernel_coeffs+=terms;
    return plan;
}

static Vec apply(const Ring &ring,const ShiftPlan &plan,const Vec &values) {
    if(values.size()!=plan.weights.size())throw std::runtime_error("shift input length");
    Vec weighted(values.size());
    for(Index j=0;j<values.size();++j)
        weighted[j]=ring.mod(values[j]*plan.weights[j]);
    Z product=pack(weighted,plan.words)*plan.kernel;
    weighted.clear();
    const Index size=values.size()+plan.kernel_size;
    ++work.convolutions;
    work.input_coeffs+=size;
    work.peak_coeffs=std::max(work.peak_coeffs,size);
    std::vector<uint64_t> buf((size-1)*plan.words,0);
    size_t used=0;
    mpz_export(buf.data(),&used,-1,sizeof(uint64_t),0,0,product.get_mpz_t());
    if(used>buf.size())throw std::runtime_error("radix too small");
    Vec answer(plan.scales.size());
    const Index degree=values.size()-1;
    for(Index j=0;j<answer.size();++j){
        Z z;
        mpz_import(z.get_mpz_t(),plan.words,-1,sizeof(uint64_t),0,0,
                   buf.data()+(degree+j)*plan.words);
        answer[j]=ring.mod(ring.mod(z)*plan.scales[j]);
    }
    return answer;
}

struct Lane {
    Z a,b;
    Index n;
    std::vector<Index> mask;
    Vec values;
};

static void seed(const Ring &ring,Lane &lane,Index period,Index cycles) {
    const Z stride=lane.b*period*cycles;
    Vec factors;
    for(Index off:lane.mask)factors.push_back(ring.mod(lane.a+lane.b*off));
    lane.values.resize(lane.mask.size()+1);
    Z delta=0;
    for(Z &v:lane.values){
        v=1;
        for(const Z &factor:factors){
            v=ring.mod(v*ring.mod(factor+delta));
            ++work.seed_factors;
        }
        delta=ring.mod(delta+stride);
    }
}

static void evaluate_batch(const Ring &ring,std::vector<Lane> &lanes,Index period,
                           Index cycles,Index width,Index count,bool transport) {
    const Index degree=width*cycles/2;
    Vec ifac(degree+1);
    Z f=1;
    for(Index j=1;j<=degree;++j)f=ring.mod(f*j);
    ifac[degree]=inverse(ring,f);
    for(Index j=degree;j>0;--j)ifac[j-1]=ring.mod(ifac[j]*j);
    if(!transport){
        for(Lane &lane:lanes)seed(ring,lane,period,cycles);
    }else{
        if(lanes.size()!=2 || lanes[0].b!=lanes[1].b ||
           lanes[0].mask!=lanes[1].mask)
            throw std::runtime_error("seed transfer requires two equal masks and steps");
        const Z stride=lanes[0].b*period*cycles;
        const Z delta=lanes[1].a-lanes[0].a;
        if(delta<=0 || delta%stride!=0)
            throw std::runtime_error("nonintegral seed shift");
        const Z shift=delta/stride;
        if(!shift.fits_slong_p() || shift<=width ||
           shift>std::numeric_limits<long>::max()-static_cast<long>(width))
            throw std::runtime_error("seed shift overlaps nodes or exceeds precision");
        seed(ring,lanes[0],period,cycles);
        const auto plan=prepare(ring,ifac,width,shift.get_si(),1,width+1);
        lanes[1].values=apply(ring,plan,lanes[0].values);
    }

    for(Index h=1;h<cycles;h*=2){
        const Index hd=width*h;
        const Index out=2*h==cycles?count:2*hd+1;
        const Index extra=out>hd+1?out-hd-1:0;
        if((hd+out)>(std::numeric_limits<long>::max()-h)/cycles)
            throw std::runtime_error("interpolation denominator overflow");
        std::vector<Vec> right;
        {
            auto plan=prepare(ring,ifac,hd,h,cycles,out);
            for(const Lane &lane:lanes)right.push_back(apply(ring,plan,lane.values));
        }
        ShiftPlan left_plan;
        if(extra)left_plan=prepare(ring,ifac,hd,hd+1,1,extra);
        for(Index i=0;i<lanes.size();++i){
            Lane &lane=lanes[i];
            Vec left;
            if(extra)left=apply(ring,left_plan,lane.values);
            for(Index j=0;j<out;++j)
                right[i][j]=ring.mod(right[i][j]*(j<=hd?lane.values[j]:left[j-hd-1]));
            lane.values=std::move(right[i]);
        }
    }
}
template<class Visitor>
static void visit_mask(Index first,Index size,Index period,
                       const std::vector<Index> &mask,Visitor visit) {
    for(Index block=0;block<size;){
        for(Index offset:mask){
            if(offset>=size-block)break;
            visit(first+block+offset);
        }
        if(period>=size-block)break;
        block+=period;
    }
}


static void emit(const Ring &ring,const Lane &lane,Index period,Index span,Index id) {
    const Index n=lane.n,tail=n%span,count=n/span;
    Index selected=0;
    for(Index offset:lane.mask)
        if(offset<n)selected+=1+(n-1-offset)/period;
    Z last=1;
    visit_mask(n-tail,tail,period,lane.mask,[&](Index j){
        last=ring.mod(last*ring.mod(lane.a+lane.b*j));
        ++work.tail_factors;
    });
    Z total=last;
    for(const Z &z:lane.values)total=ring.mod(total*z);
    auto hit=[&](Index j){
        Z g=ring.gcd(lane.a+lane.b*j);
        if(g!=1)std::cout<<"HIT "<<id<<" "<<j<<" "<<g<<"\n";
    };
    const Z divisor=ring.gcd(total);
    if(divisor!=1){
        for(Index j=0;j<count;++j)
            if(ring.gcd(lane.values[j])!=1)visit_mask(j*span,span,period,lane.mask,hit);
        if(ring.gcd(last)!=1)visit_mask(n-tail,tail,period,lane.mask,hit);
    }
    std::cout<<"END "<<id<<" "<<selected<<" "<<divisor<<" "<<total.get_str(16)<<"\n";
}

int main(int argc,char **argv) {
    try{
        const bool transport=argc==2 && std::string(argv[1])=="--transport-seed";
        if(argc!=1 && !transport)return 2;
        Ring ring;
        Index period,cycles,width,njobs;
        if(!(std::cin>>ring.modulus>>period>>cycles>>width>>njobs) ||
           ring.modulus<=1 || !period || !width || width>period ||
           cycles<2 || (cycles&(cycles-1)) || !njobs || njobs>2) return 2;
        const auto signed_limit=static_cast<Index>(std::numeric_limits<long>::max());
        if(cycles>signed_limit || period>std::numeric_limits<Index>::max()/cycles ||
           width>(signed_limit-1)/cycles) return 2;
        const Index span=period*cycles;
        std::vector<Lane> lanes(njobs);
        Index count=0;
        for(Index i=0;i<njobs;++i){
            auto &lane=lanes[i];
            if(!(std::cin>>lane.a>>lane.b>>lane.n) || lane.a<=0 || lane.b<=0)return 2;
            const Index c=lane.n/span;
            if(!c || c>width*cycles+1 || (i && c!=count))return 2;
            count=c;
            lane.mask.resize(width);
            for(Index &off:lane.mask)if(!(std::cin>>off) || off>=period)return 2;
            if(!std::is_sorted(lane.mask.begin(),lane.mask.end()) ||
               std::adjacent_find(lane.mask.begin(),lane.mask.end())!=lane.mask.end())return 2;
        }
        evaluate_batch(ring,lanes,period,cycles,width,count,transport);
        for(Index i=0;i<njobs;++i)emit(ring,lanes[i],period,span,i);
        std::cout<<"WORK "<<work.plans<<" "<<work.inversions<<" "<<work.kernel_coeffs
                 <<" "<<work.convolutions<<" "<<work.input_coeffs<<" "<<work.peak_coeffs
                 <<" "<<work.seed_factors<<" "<<work.tail_factors<<"\n";
    }catch(const std::exception &e){
        std::cerr<<e.what()<<"\n";return 3;
    }
}
