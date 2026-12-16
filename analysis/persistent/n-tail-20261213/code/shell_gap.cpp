// Replay: g++ -O3 -std=c++17 -Wall -Wextra code/shell_gap.cpp -lgmpxx -lgmp -o .work/shell_gap && .work/shell_gap 210 785823
#define A303656_USE_GAP_UTILITIES
#include "gap_cert.cpp"
bool attempt(const Logs& h,long A,long d) {
    Z B=8080*power(3,d),L=power(3,A);
    long s=bits(B),p=2*s+96;
    check(p<=h.prec);
    Z l5=h.l5>>(h.prec-p),l3=h.l3>>(h.prec-p);
    for(int i=0;i<20;++i){
        auto u=reduce_rows(l5,l3,p-s-i);
        Z a=-u.d,b=u.c;
        if(b<0){a=-a;b=-b;}
        check(a>b && b>0 && abs(u.a*u.d-u.b*u.c)==1);
        Z gap=abs(b*l5-a*l3)+64*(a+b);
        if(a<=B || 2*B*gap>=(Z(1)<<p))continue;
        if(2*b*1026*B>=L)return false;
        cout<<A<<" "<<d<<" "<<bits(a)<<" "<<bits(b)<<" "<<p-bits(gap)<<" "
            <<mpz_fdiv_ui(a.get_mpz_t(),1000000007)<<" "<<mpz_fdiv_ui(b.get_mpz_t(),1000000007)<<endl;
        return true;
    }
    return false;
}
int main(int argc,char** argv){
    if(argc!=3)throw invalid_argument("A start, end");
    rlimit cap={740ul<<20,740ul<<20};
    check(!setrlimit(RLIMIT_AS,&cap));
    long A=stol(argv[1]),last=stol(argv[2]);
    check(A>=100 && A<last && last<=3000000);
    auto h=make_logs(2*bits(8080*power(3,last/3+1))+96);
    cout<<"A D bits_a bits_b guaranteed_gap_bits a_mod b_mod"<<endl;
    while(A<last){
        long d=min((A-24)/2,last-A);
        check(d<=last/3+1);
        while(d>=1 && !attempt(h,A,d))--d;
        check(d>=1);
        A+=d;
    }
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"last A "<<A<<" time "<<elapsed()<<" peak_KiB "<<r.ru_maxrss<<endl;
}
