// From the GRH directory: bash code/lowdirect.sh high
// Reuse the authored directed recurrence. W before q, and one copy of H at q.
#define SIFT_LIBRARY
#define CLOSE_STEPS
#include "pairedsift.cpp"

static Z price(Table& t,int p,int b,int top,bool last_only) {
    B z=0;
    for (int i=0;i<=t.N;++i) {
        U* w=t.at(t.W,i);
        int index=max(0,top*t.u-b-i);
        U* v=t.at(t.T,index);
        U* h=t.at(t.H,index);
        for (int a=0;a<t.R;++a) {
            int r=t.next[a];
            U f=v[r];
            if (last_only) {
                check(f>=h[r]);
                f-=h[r];
            }
            U f2=fit((B(f)*f+unit-1)>>44);
            check(!__builtin_add_overflow(z,B(w[a])*f2,&z));
        }
    }
    return ceilz(wide(z)*S,Z(p)*p*unit*unit);
}
int main(int argc,char** argv) {
    check(argc==3);
    int end=stoi(argv[1]),top=stoi(argv[2]);
    check(37<=end && end<=251 && 38<=top && top<=52);
    Table t(15015,end,16,4,false);
    vector<bool> composite(end+1);
    for (int p=3;p<=end;p+=2) if (!composite[p]) {
        for (int j=p*p;j<=end;j+=2*p) composite[j]=true;
        Z pow;
        mpz_ui_pow_ui(pow.get_mpz_t(),p,t.u);
        int b=mpz_sizeinbase(pow.get_mpz_t(),2);
        for (int a=0;a<t.R;++a) t.next[a]=int(U(a)*p%t.R);
        t.threshold(p,b);
        Z bound=0;
        if (p>31) bound=price(t,p,b,top,true);
        t.masses(p,b);
        if (p>31) {
            Z original=price(t,p,b,top,false);
            check(original>=bound);
            cout<<"high "<<p<<' '<<top<<' '<<bound<<' '<<original<<'\n';
        }
    }
    cerr<<"lowdirect high CPU "<<double(clock())/CLOCKS_PER_SEC<<" s\n";
}
