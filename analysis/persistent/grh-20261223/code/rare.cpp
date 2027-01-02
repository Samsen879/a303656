// From here: bash code/rare.sh 0 256
#include "packed.hpp"
#include <chrono>
#include <cmath>
#include <numeric>
#include <array>
#include <iostream>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using U=Word;
int main(int argc,char **argv){
    chk(argc==3);
    int begin=stoi(argv[1]),end=stoi(argv[2]);
    chk(begin>=0&&end<=256&&begin<end);
    rlimit lim{2500ull<<20,2500ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    vector<Entry> selected;
    array<array<U,40>,40> total{},high{};
    array<U,40> peak{},atm{},bottom{},smallest{};
    U all=0;
    for(int i=begin;i<end;i++){
        Reader file(path(".work/p",i));
        chk(file.head.lo==border(i)&&file.head.hi==border(i+1));
        U n=0;
        for(int j=0;j<packed::count;j++){
            file.start(j);
            Entry prev{};
            while(file.left){
                Entry x=file.next();
                chk(prev<x);prev=x;n++;
                U c=x.a==1||x.b==1?1:gcd(x.a,x.b);
                int bit=63-__builtin_clzll(x.p),b=63-__builtin_clzll(c);
                total[bit][b]++;
                if(x.q>97)high[bit][b]++;
                if(c>=33){
                    selected.push_back(x);
                    chk(selected.size()<15000000);
                }
                if(c>peak[bit]||(c==peak[bit]&&x.p<atm[bit]))peak[bit]=c,atm[bit]=x.p;
                // The minimum of M/C is attained at some C>=33, or in the first group.
                if(c>=33||!i){
                    U d=(x.p/2)/c;
                    if(!bottom[bit]||d<bottom[bit]||(d==bottom[bit]&&x.p<smallest[bit]))
                        bottom[bit]=d,smallest[bit]=x.p;
                }
            }
        }
        chk(n==file.head.rows[packed::count]);
        all+=n;
        if((i+1)%8==0||i+1==end){
            cerr<<"to "<<i+1<<" total "<<all<<" selected "<<selected.size()
                <<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
                <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
    }
    cout<<"range,"<<begin<<','<<end<<','<<all<<','<<selected.size()<<'\n';
    for(int j=0;j<40;j++)if(peak[j]){
        chk(j<=30||bottom[j]<(U(1)<<(j-1))/31);
        cout<<"extreme,"<<j<<','<<peak[j]<<','<<atm[j]<<','<<bottom[j]<<','<<smallest[j]<<'\n';
        for(int b=0;b<40;b++)if(total[j][b])
            cout<<"group,"<<j<<','<<b<<','<<total[j][b]<<','<<high[j][b]<<'\n';
    }
    sort(selected.begin(),selected.end());
    const string filename=".work/rare"+to_string(begin)+"_"+to_string(end)+".pack";
    Writer out(filename,border(begin),border(end),selected);
    Reader in(filename);
    U k=0;
    for(int i=0;i<packed::count;i++){
        in.start(i);
        while(in.left){
            Entry t=in.next(),x=selected.at(k++);
            chk(t.q==x.q&&t.p==x.p&&t.a==x.a&&t.b==x.b);
        }
    }
    chk(k==selected.size());
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"checked "<<k<<" time "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<ru.ru_maxrss<<endl;
}
