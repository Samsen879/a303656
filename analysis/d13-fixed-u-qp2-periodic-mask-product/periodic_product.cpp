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
struct Work {
    unsigned long convolutions=0, input_coefficients=0, max_coefficients=0;
    unsigned long seed_terms=0, tail_terms=0, block_values=0;
};
static Work work;

static Vec convolution_slice(const Ring &R,const Vec &a,const Vec &b,size_t start,size_t count) {
    const size_t coeffs=a.size()+b.size();
    ++work.convolutions;
    work.input_coefficients+=coeffs;
    work.max_coefficients=std::max(work.max_coefficients,coeffs);
    size_t bits=mpz_sizeinbase(R.modulus.get_mpz_t(),2);
    size_t extra=0;for(size_t u=std::min(a.size(),b.size());u;u>>=1)++extra;
    size_t words=(2*bits+extra+63)/64;
    Z x=pack(a,words);
    {
        Z y=pack(b,words);
        x*=y;
    }
    std::vector<uint64_t> buf((a.size()+b.size()-1)*words,0);
    size_t used=0;
    mpz_export(buf.data(),&used,-1,sizeof(uint64_t),0,0,x.get_mpz_t());
    if(used>buf.size() || start+count>a.size()+b.size()-1)
        throw std::runtime_error("invalid convolution slice");
    x=0;
    Vec result(count);
    for(size_t i=0;i<count;++i){
        Z z;
        mpz_import(z.get_mpz_t(),words,-1,sizeof(uint64_t),0,0,buf.data()+(start+i)*words);
        result[i]=R.mod(z);
    }
    return result;
}

// Values at alpha/lambda+j for 0<=j<count, from the values at 0,...,degree.
static Vec shift(const Ring &R,const Vec &v,const Vec &ifac,long alpha,long lambda,size_t count) {
    if(count==0)return {};
    const size_t degree=v.size()-1;
    if(lambda<=0)throw std::runtime_error("invalid interpolation scale");
    const size_t terms=degree+count;
    Vec weights(v.size()),prefix(terms+1),inverse(terms);
    std::vector<long> den(terms);
    for(size_t i=0;i<v.size();++i){
        weights[i]=R.mod(v[i]*ifac[i]*ifac[degree-i]);
        if((degree-i)&1)weights[i]=R.mod(-weights[i]);
    }
    prefix[0]=1;
    for(size_t i=0;i<terms;++i){
        den[i]=alpha+lambda*(static_cast<long>(i)-static_cast<long>(degree));
        prefix[i+1]=R.mod(prefix[i]*den[i]);
    }
    Z cur=R.inv(prefix.back());
    for(size_t i=terms;i>0;){
        --i;
        inverse[i]=R.mod(cur*prefix[i]);
        cur=R.mod(cur*den[i]);
    }
    Z factor=prefix[degree+1];
    if(lambda!=1){
        Z u=R.inv(Z(lambda)),p;
        mpz_powm_ui(p.get_mpz_t(),u.get_mpz_t(),degree,R.modulus.get_mpz_t());
        factor=R.mod(factor*p);
    }
    prefix.clear();prefix.shrink_to_fit();
    Vec answer=convolution_slice(R,weights,inverse,degree,count);
    for(size_t i=0;i<count;++i){
        answer[i]=R.mod(answer[i]*factor);
        if(i+1<count)factor=R.mod(R.mod(factor*inverse[i])*den[i+degree+1]);
    }
    return answer;
}

using Index = unsigned long;
static_assert(sizeof(Index)>=8, "LP64 unsigned long required");
using Hit = std::pair<Index,Z>;

struct Product {
    Z value;
    std::vector<Hit> hits;
};

static Vec masked_blocks(const Ring &ring,const Z &a,const Z &b,
                         Index period,const std::vector<Index> &mask,
                         Index cycles,Index count) {
    if(count==0)return {};
    const Index width=mask.size();
    if(count>width*cycles+1)throw std::runtime_error("too many block points");
    const Z stride=b*period*cycles;
    Vec at0, values(cycles==1?count:width+1);
    for(Index offset:mask)at0.push_back(ring.mod(a+b*offset));
    Z delta=0;
    for(Z &v:values){
        v=1;
        for(const Z &factor:at0){
            v=ring.mod(v*ring.mod(factor+delta));
            ++work.seed_terms;
        }
        delta=ring.mod(delta+stride);
    }
    if(cycles==1)return values;

    const Index degree=width*cycles/2;
    Vec inverse_factorial(degree+1);
    Z factorial=1;
    for(Index j=1;j<=degree;++j)factorial=ring.mod(factorial*j);
    inverse_factorial[degree]=ring.inv(factorial);
    for(Index j=degree;j>0;--j)inverse_factorial[j-1]=ring.mod(inverse_factorial[j]*j);

    for(Index h=1;h<cycles;h*=2){
        const Index hd=width*h;
        const Index out=2*h==cycles?count:2*hd+1;
        const Index extra=out>hd+1?out-hd-1:0;
        if((hd+out)>(std::numeric_limits<long>::max()-h)/cycles)
            throw std::runtime_error("interpolation denominator overflow");
        Vec right=shift(ring,values,inverse_factorial,h,cycles,out);
        Vec left=shift(ring,values,inverse_factorial,hd+1,1,extra);
        Vec next(out);
        for(Index j=0;j<out;++j)
            next[j]=ring.mod((j<=hd?values[j]:left[j-hd-1])*right[j]);
        values.swap(next);
    }
    return values;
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

static Product masked(const Ring &ring,const Z &a,const Z &b,Index n,Index period,
                      const std::vector<Index> &mask,Index cycles) {
    const auto signed_limit=static_cast<Index>(std::numeric_limits<long>::max());
    if(!cycles || (cycles&(cycles-1)) || cycles>signed_limit ||
       period>std::numeric_limits<Index>::max()/cycles ||
       mask.size()>(signed_limit-1)/cycles)
        throw std::runtime_error("invalid mask parameters");
    const Index span=period*cycles;
    const Index count=n/span, tail=n%span;
    const Vec full=masked_blocks(ring,a,b,period,mask,cycles,count);
    work.block_values+=full.size();
    Z tail_value=1;
    visit_mask(n-tail,tail,period,mask,[&](Index j){
        tail_value=ring.mod(tail_value*ring.mod(a+b*j));
        ++work.tail_terms;
    });
    Z product=tail_value;
    for(const Z &z:full)product=ring.mod(product*z);
    std::vector<Hit> hits;
    if(ring.gcd(product)!=1){
        auto inspect=[&](Index j){
            Z divisor=ring.gcd(a+b*j);
            if(divisor!=1)hits.emplace_back(j,divisor);
        };
        for(Index j=0;j<count;++j)
            if(ring.gcd(full[j])!=1)visit_mask(j*span,span,period,mask,inspect);
        if(ring.gcd(tail_value)!=1)visit_mask(n-tail,tail,period,mask,inspect);
    }
    return {product,std::move(hits)};
}

int main() {
    try {
        Ring ring;
        Z a,b;
        std::string mode;
        Index n,period,cycles,width;
        if(!(std::cin>>mode>>ring.modulus>>a>>b>>n>>period>>cycles>>width)
           || ring.modulus<=1 || a<=0 || b<=0 || !period || !width || width>period) return 2;
        if(mode!="fold" && mode!="split")return 2;
        std::vector<Index> mask(width);
        for(Index &offset:mask)if(!(std::cin>>offset) || offset>=period)return 2;
        if(!std::is_sorted(mask.begin(),mask.end()) ||
           std::adjacent_find(mask.begin(),mask.end())!=mask.end())return 2;
        Product result{1,{}};
        Index addresses=0;
        for(Index offset:mask)if(offset<n)addresses+=1+(n-1-offset)/period;
        if(mode=="fold"){
            result=masked(ring,a,b,n,period,mask,cycles);
        } else {
            for(Index offset:mask){
                if(offset>=n)break;
                const Index local_n=1+(n-1-offset)/period;
                Index d=1;
                while(local_n/d>d+1)d*=2;
                Product col=masked(ring,a+b*offset,b*period,local_n,1,{0},d);
                result.value=ring.mod(result.value*col.value);
                for(auto &hit:col.hits)result.hits.emplace_back(offset+period*hit.first,std::move(hit.second));
            }
            std::sort(result.hits.begin(),result.hits.end(),[](const Hit &x,const Hit &y){return x.first<y.first;});
        }
        for(const auto &hit:result.hits)std::cout<<"HIT "<<hit.first<<" "<<hit.second<<"\n";
        std::cout<<"END "<<addresses<<" "<<ring.gcd(result.value)<<" "<<result.value.get_str(16)<<"\n";
        std::cout<<"WORK "<<work.convolutions<<" "<<work.input_coefficients<<" "<<work.max_coefficients
                 <<" "<<work.seed_terms<<" "<<work.tail_terms<<" "<<work.block_values<<"\n";
    } catch(const std::exception &e) {
        std::cerr<<e.what()<<"\n";return 3;
    }
}
