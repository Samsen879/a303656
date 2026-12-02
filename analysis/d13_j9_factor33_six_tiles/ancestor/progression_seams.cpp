#include <gmpxx.h>
#include <algorithm>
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
static Vec convolution_slice(const Ring &R,const Vec &a,const Vec &b,size_t start,size_t count) {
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

static Vec block_products(const Ring &R,const Z &a,const Z &step,unsigned long d,unsigned long count){
    if(!count)return {};
    if(!d || (d&(d-1)) || count>d+1)throw std::runtime_error("invalid block degree");
    if(d==1) {
        if(count==1)return {R.mod(a)};
        return {R.mod(a),R.mod(a+step)};
    }
    Vec ifac(d/2+1);
    Z F=1;
    for(unsigned long j=1;j<=d/2;++j)F=R.mod(F*j);
    ifac[d/2]=R.inv(F);
    for(unsigned long j=d/2;j>0;--j)ifac[j-1]=R.mod(ifac[j]*j);
    Vec val={R.mod(a),R.mod(a+step*d)};
    for(unsigned long h=1;h<d;h*=2){
        unsigned long out=(2*h==d)?count:2*h+1;
        unsigned long extra=out>h+1?out-h-1:0;
        Vec right=shift(R,val,ifac,h,d,out);
        Vec left=shift(R,val,ifac,h+1,1,extra);
        Vec next(out);
        for(unsigned long j=0;j<out;++j)
            next[j]=R.mod((j<=h?val[j]:left[j-h-1])*right[j]);
        val.swap(next);
    }
    return val;
}

int main() {
    try {
        Ring R;
        Z a,step;
        unsigned long n,degree;
        if(!(std::cin>>R.modulus>>a>>step>>n>>degree)
           || R.modulus<=1 || a<=0 || step<=0 || degree==0) return 2;
        unsigned long count=n/degree, tail=n%degree;
        const Vec prods=block_products(R,a,step,degree,count);
        Z acc=1;
        for(const Z &p:prods)acc=R.mod(acc*p);
        Z cur=a+step*(n-tail),tailprod=1;
        for(unsigned long j=0;j<tail;++j){tailprod=R.mod(tailprod*cur);cur+=step;}
        acc=R.mod(acc*tailprod);
        if(prods.size()<2)throw std::runtime_error("this seam format requires at least two complete groups");
        const unsigned long last_group=(count-1)*degree;
        const Z last_seam=R.mod(prods.back()*tailprod);
        std::cout<<"SEAM 0 "<<degree<<" "<<prods.front().get_str(16)<<"\n";
        std::cout<<"SEAM "<<last_group<<" "<<n<<" "<<last_seam.get_str(16)<<"\n";
        Z factor=R.gcd(acc);
        if(factor!=1){
            for(unsigned long b=0;b<count+(tail?1:0);++b){
                const Z &v=(b<count)?prods[b]:tailprod;
                if(R.gcd(v)==1)continue;
                unsigned long m=(b<count)?degree:tail,index=b*degree;
                Z term=a+step*index;
                for(unsigned long j=0;j<m;++j,term+=step){
                    Z d=R.gcd(term);
                    if(d!=1)std::cout<<"HIT "<<index+j<<" "<<d<<"\n";
                }
            }
        }
        std::cout<<"END "<<n<<" "<<degree<<" "<<count<<" "<<tail<<" "
                 <<factor<<" "<<acc.get_str(16)<<"\n";
    } catch(const std::exception &e) {
        std::cerr<<e.what()<<"\n";return 3;
    }
}
