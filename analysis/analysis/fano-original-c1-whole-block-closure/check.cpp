#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using Z=mpz_class;
Z p3(unsigned k){ Z z; mpz_ui_pow_ui(z.get_mpz_t(),3,k); return z; }
struct Block{ int d, deg; Z w; };
std::vector<Block> blocks;
std::vector<Z> pow3;
Z M;
std::array<std::uint64_t,4> count[2];
void test(const Z& U,const Z& V,int u,int v,int side17){
    auto& c=count[side17];
    ++c[0]; int t=2-u+v;
    if(t==0||std::abs(t)>22610){++c[1];return;}
    assert(std::abs(t)%4==2);
    const int lu=u+std::max(0,t),lv=v+std::max(0,-t);
    if(lu>34885||lv>34885){++c[1];return;}
    Z x=U,y=V;
    if(t>0) x*=pow3[t]; else y*=pow3[-t];
    Z big=x>=y?x:y, small=x>=y?y:x;
    if(!(3*big>4*small&&big<7*small)){++c[1];return;}
    Z F=(x+y)/2;
    if(!mpz_divisible_p(M.get_mpz_t(),F.get_mpz_t())){++c[2];return;}
    Z G=(big-small)/2;
    if(!mpz_divisible_p(M.get_mpz_t(),G.get_mpz_t())){++c[3];return;}
    std::cout<<"HIT "<<side17<<" "<<t<<" "<<lu<<" "<<lv<<"\n"<<x<<"\n"<<y<<"\n";
}
void enumerate(std::size_t i,const Z& U,const Z& V,int u,int v,int side17){
    if(i==blocks.size()){test(U,V,u,v,side17);return;}
    const auto& q=blocks[i];
    enumerate(i+1,U,V,u,v,side17);
    enumerate(i+1,U*q.w,V,u+q.deg,v,side17);
    enumerate(i+1,U,V*q.w,u,v+q.deg,side17);
}
int main(int argc,char**argv){
    for(int i=0;i<=22610;++i) pow3.push_back(i?Z(3*pow3.back()):Z(1));
    std::vector<Block> all;
    for(int d=1;d<=8721;++d) if(8721%d==0){
        Z w=p3(8*d)+1; int deg=0;
        for(int k=1;k<=d;++k) if(std::gcd(k,d)==1) deg+=8;
        for(const auto& q:all)if(d%q.d==0){Z f=q.w*(q.d==1?2:1);assert(mpz_divisible_p(w.get_mpz_t(),f.get_mpz_t()));w/=f;}
        if(d==1)w/=2;
        all.push_back({d,deg,w});
    }
    assert(all.size()==16);
    const Z B=(p3(8*8721)+1)/2;
    M=(p3(8*8721)-1)/4;
    const auto& one=all[0];
    const auto& seventeen=*std::find_if(all.begin(),all.end(),[](auto z){return z.d==17;});
    const Z same=one.w*seventeen.w;
    assert(mpz_divisible_p(B.get_mpz_t(),same.get_mpz_t()));
    assert(one.w==3281&&one.w%17==0&&seventeen.w%17==0);
    for(const auto& x:all) if(x.d!=1&&x.d!=17&&x.d!=8721) blocks.push_back(x);
    assert(blocks.size()==13&&all.back().deg==41472);
    for(int s=0;s<2;++s) {
        if(argc>1&&s!=std::stoi(argv[1]))continue;
        if(!s)enumerate(0,one.w,1,one.deg,0,0);
        else enumerate(0,same,1,one.deg+seventeen.deg,0,1);
        const auto& c=count[s];
        std::cout<<s;for(auto x:c)std::cout<<" "<<x;
        std::cout<<" hits "<<(c[0]-c[1]-c[2]-c[3])<<std::endl;
        assert(c[0]==1594323);
    }
}
