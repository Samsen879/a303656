// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/common_cf.cpp -lgmpxx -lgmp -o .work/common_cf && timeout 6300 .work/common_cf 100000000
#include <gmpxx.h>
#include <algorithm>
#include <ctime>
#include <iostream>
#include <stdexcept>
#include <string>
using Z=mpz_class;
using std::cout;
using std::cerr;
void check(bool test){if(!test)throw std::runtime_error("certificate check");}
long bits(const Z &x){return x==0 ? 0 : long(mpz_sizeinbase(x.get_mpz_t(),2));}
Z pow2(long n){check(n>=0);return Z(1)<<n;}
double now(){return double(clock())/CLOCKS_PER_SEC;}
struct Pair{Z a,b;};

// Return integer bounds, both scaled by 2^(2n+106).
Pair agm(long n,unsigned long c,unsigned long k){
    Z den;
    mpz_ui_pow_ui(den.get_mpz_t(),c,k);
    check(bits(den)>n+80);
    long p=bits(den)+2*n+140;
    Z a=pow2(p),b=pow2(p+2)/den,t,u;
    unsigned h=0;
    while(a-b>(a>>(2*n+80))){
        check(a>=b && bits(b)>2*n+128 && ++h<=200);
        t=a*b;u=(a+b)>>1;
        mpz_sqrt(b.get_mpz_t(),t.get_mpz_t());a.swap(u);
        long m=std::max(0L,bits(b)-(2*n+132));
        a>>=m;b>>=m;p-=m;
        if(!(h%10))cerr<<"AGM "<<c<<" steps "<<h<<" CPU "<<now()<<"\n";
    }
    check(a>=b && bits(b)>2*n+128 && p>2*n+106);
    Z hi=a+(a>>(2*n+110))+1;
    long drop=p-2*n-106;
    Z lo=b>>drop;hi=(hi>>drop)+1;
    cerr<<"AGM "<<c<<" done "<<h<<" CPU "<<now()<<"\n";
    return {lo,hi};
}
Z angle(long n){
    unsigned long j=(2*(n+80)+2)/3,k=(n+81)/2;
    Pair a=agm(n,3,j),b=agm(n,5,k);
    check(a.a>0 && a.a<=a.b && b.a>0 && b.a<=b.b);
    Z f=((b.a*k)<<(2*n))/(a.b*j),g=((b.b*k)<<(2*n))/(a.a*j);
    check(f<=g && g<=f+1 && bits(f)==2*n);
    cerr<<"angle width <= 1 bin between floors. CPU "<<now()<<"\n";
    return f;
}
unsigned long maxq=0,steps=0;
struct Mat{
    Z a=1,b=0,c=0,d=1;
    void step(const Z &q){
        check(q>0 && bits(q)<=38 && mpz_fits_ulong_p(q.get_mpz_t()));
        maxq=std::max(maxq,q.get_ui());++steps;
        a-=c*q;b-=d*q;a.swap(c);b.swap(d);
    }
    void order(Z &x,Z &y){
        check(x>=y && y>=0);
    }
    Pair apply(const Z &x,const Z &y)const{return {a*x+b*y,c*x+d*y};}
    Mat compose(const Mat &m)const{return {a*m.a+b*m.c,a*m.b+b*m.d,c*m.a+d*m.c,c*m.b+d*m.d};}
};

// Candidate generator. The positive steps and final integer tests certify the bound.
Mat search_basis(const Z &f,const Z &g,long k){
    Mat m;
    if(k<=0 || g==0)return m;
    check(f>=g && g>=0);
    long cut=std::max(0L,bits(f)-2*k-64);
    Z x=f>>cut,y=g>>cut;
    long goal=bits(x)-k;
    if(k<=768){
        Z q,r;
        while(y>0 && bits(x)>goal){
            mpz_tdiv_qr(q.get_mpz_t(),r.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());
            m.step(q);x.swap(y);y.swap(r);
        }
        return m;
    }
    m=search_basis(x,y,k/2);
    auto z=m.apply(x,y);
    m.order(z.a,z.b);
    long remaining=bits(z.a)-goal;
    check(remaining<k);
    if(remaining>0 && z.b>0){
        Mat q=search_basis(z.a,z.b,remaining);
        return q.compose(m);
    }
    return m;
}

void certificate(long n,const Z &f){
    Z m=pow2(2*n);maxq=steps=0;
    Mat t=search_basis(m,f,n-3);
    cerr<<"basis CPU "<<now()<<"\n";
    check(abs(t.a*t.d-t.b*t.c)==1);
    Pair z=t.apply(m,f);
    check(bits(t.d)>n-40 && bits(t.d)<=n+40 && bits(z.b)<=n+40);
    Z q=abs(t.d),u=abs(t.c);
    check(q>=u && u>0 && abs(q*f-u*m)==abs(z.b));
    cout<<"N "<<n<<" qbits "<<bits(q)<<" ubits "<<bits(u)<<" residual bits "<<bits(z.b)
        <<" qmod "<<q%1000000007<<" umod "<<u%1000000007<<" count "<<steps
        <<" maxq "<<maxq<<" CPU "<<now()<<std::endl;
}
int main(int argc,char **argv){
    check(argc>=2);
    long n=std::stol(argv[1]);
    check(n>=64 && n<=(1L<<28));
    const Z f=angle(n);
    for(int i=1;i<argc;++i){
        long k=std::stol(argv[i]);
        check(k>=64 && k<=n);
        certificate(k,f>>(2*(n-k)));
    }
}
