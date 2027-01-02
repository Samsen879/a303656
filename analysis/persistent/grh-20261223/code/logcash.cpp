// Here: bash code/logcash.sh 0 32 0
#include "packed.hpp"
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <string>
#include <sys/resource.h>
#include <gmpxx.h>
using namespace std;
using namespace packed;
using U=Word;
using B=__uint128_t;
static string wide(B n){
    string s;
    do{s+=char('0'+n%10);n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
#include "paircash.hpp"
using Z=mpz_class;
static Z large(B b){return (Z(U(b>>64))<<64)+U(b);}
static constexpr U Z0=59049;
struct Row {
    U n=0;
    B l=0;
    void add(U x){chk(l+x>l);l+=x;n++;}
};
struct Tot {
    U nd=0,items=0;
    B mx[2]{};
    U where[2]{};
    Z a[2]{},q[2]{};
    void add(const Row&x,U d,U phi,U w){
        if(!x.n)return;
        items+=x.n;++nd;
        for(int r=0;r<2;r++){
            B y=x.l+r*x.n;
            chk(y>=x.l&&y<=B(-1)/phi);
            if(y*phi>mx[r]){mx[r]=y*phi;where[r]=d;}
            Z t=large(y);
            a[r]+=t*w;
            q[r]+=t*t*w*phi;
        }
    }
    void write(int j,int b)const{
        if(!nd)return;
        cout<<j<<" "<<b<<" "<<nd<<" "<<items;
        for(int r=0;r<2;r++)cout<<" "<<wide(mx[r])<<" "<<where[r]<<" "<<a[r]<<" "<<q[r];
        cout<<"\n";
    }
};
struct Win{
    vector<Row> R;
    U count=0,rare=0;
    void pay(const Entry&e,const vector<unsigned>&pr){
        count++;
        U m=e.p/2;
        B P=B(e.a)*e.b;
        if(P<100000&&P*P*P<=m)return;
        rare++;
        B h=B(m/e.a)*(m/e.b);
        chk(m%e.a==0&&m%e.b==0&&h*P==B(m)*m);
        U v=PairCash::root((B(1)<<124)/h);
#ifdef JOINT_SHORT
        U a=gcd(m/e.a,m/e.b),b=PairCash::root(a);
        chk(B(b)*b<=a&&B(b+1)*(b+1)>a&&b<R.size());
#else
        U b=PairCash::root(PairCash::root(h));
        chk(B(b)*b*b*b<=h&&B(b+1)*(b+1)*(b+1)*(b+1)>h&&b<R.size());
        U a=m;
#endif
        U buf[2048];int n=1;
        buf[0]=1;
        auto put=[&](U t){
            int l=n;
            for(int i=0;i<l;i++)if(t*buf[i]<=b){
                chk(n<2048);buf[n++]=t*buf[i];
            }
        };
        // In the original test q divides M. For the narrower test it need not divide gcd(h,g).
#ifndef JOINT_SHORT
        chk(e.q>=3&&a%e.q==0);
        if(e.q<=b)put(e.q);
        do{a/=e.q;}while(a%e.q==0);
#endif
        for(U t:pr){
            if(t>b||t*t>a)break;
            if(a%t==0){
                put(t);
                do{a/=t;}while(a%t==0);
            }
        }
        if(a>1&&a<=b)put(a);
        for(int i=0;i<n;i++)R[buf[i]].add(v);
    }
    void write(int j)const{
        chk(R[1].n==rare);
        cout<<"window "<<j<<" "<<count<<" "<<rare<<" "<<wide(R[1].l)<<"\n";
        Tot A[24]{};
        for(U d=1;d<R.size();d+=2)if(R[d].n){
            U t=d,phi=d,w=Z0;
            for(U l=3;l*l<=t;l+=2)if(t%l==0){
                t/=l;chk(t%l!=0);
                phi-=phi/l;
                if(l<=31)w/=3;
            }
            if(t>1){phi-=phi/t;if(t<=31)w/=3;}
            if(d==1)w*=2;
            A[63-__builtin_clzll(d)].add(R[d],d,phi,w);
        }
        for(int b=0;b<24;b++)A[b].write(j,b);
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    unsigned lo=stoul(argv[1]),hi=stoul(argv[2]);
    U limit=stoull(argv[3]);
    chk(lo<hi&&hi<=256&&(!limit||(lo==0&&hi==1&&limit>10000000&&limit<=1<<24)));
    auto start=chrono::steady_clock::now();
    Win A[39]{};
    vector<unsigned> pr;
    vector<bool> marked(1<<16);
    for(U l=3;l<marked.size();l+=2)if(!marked[l]){
        pr.push_back(l);
        for(U x=l*l;x<marked.size();x+=l)marked[x]=1;
    }
    chk(pr.size()==6541);
    for(unsigned t=lo;t<hi;t++){
        Reader f(path(".work/p",t));
        chk(f.head.lo==border(t)&&f.head.hi==border(t+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                if(limit&&e.p>limit)continue;
                int j=63-__builtin_clzll(e.p);
                chk(23<=j&&j<=38);
                if(A[j].R.empty())A[j].R.resize(U(1)<<((5*j+11)/12));
                A[j].pay(e,pr);
            }
        }
        if(t%8==7)cerr<<t+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    for(int j=23;j<=38;j++)if(A[j].count)A[j].write(j);
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" RSS "<<r.ru_maxrss<<endl;
}
