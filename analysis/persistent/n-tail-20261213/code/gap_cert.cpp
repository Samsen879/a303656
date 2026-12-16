// Replay: mkdir -p .work && TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/gap_cert.cpp -lgmpxx -lgmp -o .work/gap_cert && .work/gap_cert 319 65536
// A rational witness at each block. All final tests are exact inequalities with logarithm intervals.
#include <gmpxx.h>
#include <chrono>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using Z=mpz_class;
auto t0=chrono::steady_clock::now();
double elapsed() {return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}
void check(bool ok) {if(!ok) throw logic_error("failed certificate invariant");}
long bits(const Z& x){return x==0?0:(long)mpz_sizeinbase(x.get_mpz_t(),2);}
Z power(unsigned long b,unsigned long k) {
    Z a;
    mpz_ui_pow_ui(a.get_mpz_t(),b,k);
    return a;
}

// T/D=sum_{j=a}^{b-1} r^{b-1-j}/(2j+1); R=r^(b-a).
struct Sum { Z T,D,R; };
Sum split(long a,long b,unsigned long r) {
    if(b-a<=24) {
        Sum x{0,1,1};
        for(long j=a;j<b;++j) {
            x.T*=r;
            x.T*=2*j+1;
            x.T+=x.D;
            x.D*=2*j+1;
            x.R*=r;
        }
        return x;
    }
    long m=(a+b)/2;
    Sum l=split(a,m,r),u=split(m,b,r);
    l.T*=u.R;
    l.T*=u.D;
    l.T+=l.D*u.T;
    l.D*=u.D;
    l.R*=u.R;
    return l;
}
// floor(2^prec times the truncated sum) with error in [0,2) for the full scaled logarithm.
Z log_series(unsigned long b,long prec) {
    long d=bits(Z(b*b))-1, n=(prec+d+1)/d;
    Sum v=split(0,n,b*b);
    check(bits(v.R)>prec);
    v.T*=2*b;
    v.T<<=prec;
    v.D*=v.R;
    return v.T/v.D;
}

struct Matrix {Z a=1,b=0,c=0,d=1;};
void swap_rows(Matrix& m) {m.a.swap(m.c);m.b.swap(m.d);}
Matrix times(const Matrix& l,const Matrix& r) {
    return {l.a*r.a+l.b*r.c,l.a*r.b+l.b*r.d,l.c*r.a+l.d*r.c,l.c*r.b+l.d*r.d};
}
// Fast approximate Euclidean reduction. Quality of approximation is tested afterwards,
// so the proof does not require a theorem about this search routine.
Matrix reduce_rows(Z x,Z y,long goal) {
    Matrix a;
    check(x>=y && y>=0 && goal>0);
    while(y>0 && bits(y)>goal) {
        long n=bits(x);
        if(n-goal<1024 || goal<40 || n>bits(y)+8) {
            Z q,r;
            mpz_fdiv_qr(q.get_mpz_t(),r.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());
            a.a-=q*a.c;
            a.b-=q*a.d;
            swap_rows(a);
            x.swap(y);
            y.swap(r);
        } else {
            long middle=(n+goal)/2, shift=2*middle-n-24;
            check(shift>0);
            Matrix b=reduce_rows(x>>shift,y>>shift,middle-shift);
            Z u=x*b.a+y*b.b,v=x*b.c+y*b.d;
            if(u<0) {b.a=-b.a;b.b=-b.b;u=-u;}
            if(v<0) {b.c=-b.c;b.d=-b.d;v=-v;}
            if(u<v){u.swap(v);swap_rows(b);}
            check(bits(v)+4<bits(y));
            a=times(b,a);
            x.swap(u);y.swap(v);
        }
    }
    return a;
}
struct Logs { Z l3,l5; long prec; };
Logs make_logs(long p) {
    Z x=log_series(17,p),y=log_series(31,p),z=log_series(161,p);
    return {8*x+3*y-3*z,12*x+4*y-5*z,p};
}
void certificate(const Logs& h,long D) {
    // R_0=3^(D+18). Seek a witness with largest coordinate in (3^(D+6),3^(D+30)).
    Z t=power(3,D), w=t*power(3,18);
    long s=bits(w),p=2*s+72;
    check(p<=h.prec);
    Z A=h.l5>>(h.prec-p),B=h.l3>>(h.prec-p);
    auto m=reduce_rows(A,B,p-s);
    Z a=-m.d,b=m.c;
    if(b<0){a=-a;b=-b;}
    check(a>b && b>0);
    Z gap=abs(b*A-a*B)+64*(a+b);
    // Verify coprimality, height and |a log 3 - b log 5| < 3^(-D-10).
    Z determinant=m.a*m.d-m.b*m.c;
    check(abs(determinant)==1);
    check(a>t*729 && a<t*power(3,30));
    check((gap*t*59049)<(Z(1)<<p));
    cout<<D<<" "<<bits(a)<<" "<<bits(b)<<" "<<p-bits(gap)<<" "
        <<mpz_fdiv_ui(a.get_mpz_t(),1000000007)<<" "<<mpz_fdiv_ui(b.get_mpz_t(),1000000007)<<endl;
}

#ifndef A303656_USE_GAP_UTILITIES
int main(int argc,char** argv) {
    if(argc!=3) throw invalid_argument("A_start D_last");
    rlimit cap={2750ul<<20,2750ul<<20};
    check(!setrlimit(RLIMIT_AS,&cap));
    long A=stol(argv[1]),T=stol(argv[2]);
    check(A>=100 && T>=100 && T<=64000000);
    long prec=2*bits(power(3,T+18))+72;
    auto h=make_logs(prec);
    cerr<<"log bits "<<prec<<" time "<<elapsed()<<endl;
    cout<<"D bits_a bits_b guaranteed_gap_bits a_mod b_mod"<<endl;
    for(;;) {
        long D=min((A-50)/2,T);
        certificate(h,D);
        A+=D;
        if(D==T) break;
    }
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"last A "<<A<<" time "<<elapsed()<<" peak_KiB "<<r.ru_maxrss<<endl;
}
#endif
