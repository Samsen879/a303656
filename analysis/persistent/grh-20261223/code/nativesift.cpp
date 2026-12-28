// Here: bash code/nativesift.sh 15015 8
#define SIFT_LIBRARY
#define CLOSE_STEPS
#include "pairedsift.cpp"

int main(int argc,char**argv){
    check(argc==3);
    int r=stoi(argv[1]),u=stoi(argv[2]);
    check(r>=15&&r%15==0&&255255%r==0&&u>=1&&u<=256&&1LL*r*u<=3000000);
    cout<<"R,u,p,price(2^-150)\n";
    for(int lo:{3,37}){
        int hi=lo==3?31:97;
        int d0=lo==3?54:52;
        int n=d0*u;
        Table t(r,hi,u,4,true);
        t.detail=false;
        t.N=n;t.len=n+1;
        for(auto a:{&t.T,&t.W,&t.H})a->resize(r*t.len);
        constexpr U wunit=unit<<12;
        t.W[1]=wunit;
        if(lo==3)for(int a=0;a<r;a++){
            U c=0;for(int i=1;i<=127;i+=2)c+=gcd(2LL*i*a+1,r)==1;
            t.T[a]=unit*c;
        }
        for(int p=3;p<=hi;p+=2){
            bool prime=true;for(int z=3;z<=p/z;z+=2)if(p%z==0)prime=false;
            if(!prime)continue;
            Z pow;mpz_ui_pow_ui(pow.get_mpz_t(),p,u);
            int b=mpz_sizeinbase(pow.get_mpz_t(),2);
            for(int a=0;a<r;a++)t.next[a]=int(U(a)*p%r);
            t.threshold(p,b);
            if(p>=lo){
                // t.H already sums all positive powers of p. W still excludes p.
                B sum=0;
                for(int i=0;i<=t.N;i++){
                    U* w=t.at(t.W,i),*h=t.at(t.H,max(0,n-i));
                    B row=0;
                    for(int a=0;a<r;a++){
                        if(!w[a])continue;
                        B j=(B(h[a])*h[a]+unit-1)>>44;
                        check(!__builtin_add_overflow(row,B(w[a])*fit(j),&row));
                    }
                    check(!__builtin_add_overflow(sum,row,&sum));
                }
                Z z=ceilz(wide(sum)*S*(lo==3?4:1),Z(wunit)*unit*(lo==3?3:1));
                cout<<r<<','<<u<<','<<p<<','<<z<<'\n';
            }
            if(p<hi)t.masses(p,b);
        }
        cerr<<"top "<<hi<<" cpu "<<clock()/1e6<<endl;
    }
}
