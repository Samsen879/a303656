// Here: bash code/beyondrows.sh 0 32
#define DUALROW_TYPES
#include "dualrows.cpp"
int main(int argc,char **argv){
    chk(argc==3);int a=stoi(argv[1]),b=stoi(argv[2]);
    chk((a==0&&b==32)||(a==32&&b==256));
    auto start=chrono::steady_clock::now();
    U n[39]={},hi[39]={};
    for(int i=a;i<b;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                auto e=f.next();auto c=gcd(e.a,e.b);
                int j=63-__builtin_clzll(e.p);
                chk(j>=23&&j<=38);
                U X=1ull<<j;
                n[j]++;
                if(c>=256||c*c*c*c*c>X){
                    cout<<e.p<<" "<<c<<"\n";
                    hi[j]++;
                }
            }
        }
        if(i%16==15)cerr<<"block "<<i+1<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;
    }
    cout<<"0 0\n";
    for(int j=23;j<=38;j++)if(n[j])cout<<j<<" "<<n[j]<<" "<<hi[j]<<"\n";
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<" RSS "<<r.ru_maxrss<<endl;
}
