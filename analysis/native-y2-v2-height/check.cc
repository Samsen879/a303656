// g++ -O3 check.cc -lgmpxx -lgmp -o check && ./check
#include <gmpxx.h>
#include <array>
#include <cassert>
#include <iostream>
using Z=mpz_class;
using V=std::array<Z,3>;

Z dot(const V&a,const V&b){
    Z r=0; for(int j=0;j<3;++j) r+=a[j]*b[j]; return r;
}
Z nearest(const Z&a,const Z&b){
    Z r,n=2*a+b,d=2*b;
    mpz_fdiv_q(r.get_mpz_t(),n.get_mpz_t(),d.get_mpz_t());
    return r;
}
void sub(V&a,const V&b,const Z&q){
    if(q!=0) for(int j=0;j<3;++j) a[j]-=q*b[j];
}
Z powm(Z a,Z e,const Z&m){
    Z r; mpz_powm(r.get_mpz_t(),a.get_mpz_t(),e.get_mpz_t(),m.get_mpz_t());
    return r;
}
Z power(unsigned a,unsigned e){
    Z r; mpz_ui_pow_ui(r.get_mpz_t(),a,e); return r;
}
int main(){
    Z E("20186395111860173428050"),U(696150),W("156026934144900");
    Z m=power(3,40000),a=powm(5,W/2,m),b=powm(5,(E-U)/2,m);
    std::array<V,3> B={V{m,0,0},V{-a,1,0},V{-b,0,1}};
    int k=1;
    while(k<3){
        Z s=dot(B[0],B[0]);
        if(k==2){
            Z h=dot(B[0],B[1]),g=s*dot(B[1],B[1])-h*h;
            sub(B[2],B[1],nearest(s*dot(B[1],B[2])-h*dot(B[0],B[2]),g));
        }
        sub(B[k],B[0],nearest(dot(B[k],B[0]),s));
        Z n=dot(B[k],B[k]);
        bool swap;
        if(k==1) swap=4*n<3*s;
        else{
            Z h=dot(B[0],B[1]),t=dot(B[0],B[2]);
            swap=4*(s*n-t*t)<3*(s*dot(B[1],B[1])-h*h);
        }
        if(swap){std::swap(B[k],B[k-1]);k=1;} else ++k;
    }
    Z det=0;
    for(int j=0;j<3;++j)
        det+=B[0][j]*(B[1][(j+1)%3]*B[2][(j+2)%3]
                     -B[1][(j+2)%3]*B[2][(j+1)%3]);
    assert(abs(det)==m);
    for(auto &v:B) assert((v[0]+a*v[1]+b*v[2])%m==0);
    Z s=dot(B[0],B[0]),h=dot(B[0],B[1]),g=s*dot(B[1],B[1])-h*h;
    Z q=3*power(2,42260);
    assert(s>q && g>q*s && m*m>q*g);
    for(Z n:std::array<Z,3>{s,Z(g/s),Z(m*m/g)})
        std::cout<<mpz_sizeinbase(n.get_mpz_t(),2)<<" ";
    std::cout<<"PASS\n";
}

