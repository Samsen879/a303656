// Here: bash code/lasttop.sh 4064 4096 34
// Enumerate q and p=2tq+1 separately from the sieve for all primes.
#define BRIDGE_GENERATOR_ONLY
#include "extend.cpp"
#define BRIDGE_SHARED_ONLY
#include "cost39.cpp"
#include <cstring>

struct Cursor{I r,a,b;};
I inv0(I a,I r){
    // r prime and a nonzero mod r.
    I x=1;
    for(I k=r-2;k;k>>=1){
        if(k&1)x=U(x)*a%r;
        a=U(a)*a%r;
    }
    return x;
}
static vector<I> table(){
    const I L=1<<22;
    vector<bool> ok(L,true);
    vector<I> v;
    for(I r=3;r<L;r+=2)if(ok[r]){
        v.push_back(r);
        if(U(r)*r<L)for(I j=r*r;j<L;j+=2*r)ok[j]=false;
    }
    return v;
}
int main(int argc,char **argv){
    chk(argc==4);
    int a=stoi(argv[1]),b=stoi(argv[2]),s=stoi(argv[3]);
    chk(2048<=a&&a<b&&b<=4096&&b-a<=32&&(s==33||s==34));
    const auto start=chrono::steady_clock::now();
    init();Work core(10);
    auto show=[&](U t){
        rusage ru{};chk(!getrusage(RUSAGE_SELF,&ru));
        cerr<<"t "<<t<<" rows "<<core.stat.fresh
            <<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
            <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<ru.ru_maxrss<<endl;
    };
    const auto sieve=table();
    const U lo=U(a)<<31,hi=U(b)<<31,B=cuts[s],C=cuts[s+1];
    chk(B>512&&hi-lo<=U(1)<<36&&hi/(2*B)<=512);
    const I step=1<<20;
    vector<unsigned char> composite(step);
    vector<Cursor> vec;
    vector<Entry> prev,v;
    U hits=0,candidates=0;
    auto flush=[&](U lim){
        // prev in descending q. No future t can contribute at q>lim.
        for(size_t i=0;i<prev.size();){
            if(prev[i].q<=lim){
                prev.erase(prev.begin(),prev.begin()+i);
                return;
            }
            size_t j=i+1;
            while(j<prev.size()&&prev[j].q==prev[i].q)j++;
            chk(j-i<=2);
            if(j>i+1)chk(prev[i].p<prev[i+1].p);
            core.round(prev.data()+i,prev.data()+j,0);i=j;
        }
        prev.clear();
    };
    for(I t=1;t<=hi/(2*B);t+=2){
        // q=2x+1, p=4tx+2t+1, lo<p<=hi, B<=q<C.
        U qlo=max(B,lo/(2*t)+1),qhi=min(C-1,(hi-1)/(2*t));
        if(qlo>qhi)continue;
        U x=qlo/2,end=(qhi+1)/2;
        if(x>=end)continue;
        Factorization f;
        for(I d=3;d<=t;d+=2)if(t%d==0){
            bool prime=true;
            for(I k=3;k*k<=d;k+=2)if(d%k==0){prime=false;break;}
            if(prime)f.append(d);
        }
        candidates+=end-x;
        vec.clear();
        for(I r:sieve){
            if(U(r)*r>hi)break;
            I a0=(U(r)+(r-1)/2-x%r)%r;
            I b0=a0;
            if(t%r){
                b0=(r+U(r-(2*t+1)%r)*inv0(4*t%r,r)%r-x%r)%r;
                chk((4*t*(x+b0)+2*t+1)%r==0);
            }
            chk((2*(x+a0)+1)%r==0);
            vec.push_back({r,a0,b0});
        }
        v.clear();
        for(;x<end;){
            I size=min<U>(step,end-x);
            memset(composite.data(),0,size);
            for(auto& c:vec){
                I u=c.a,w=c.b;
                for(;u<size;u+=c.r)composite[u]=1;
                for(;w<size;w+=c.r)composite[w]=1;
                c.a=u-size;c.b=w-size;
            }
            const auto z=composite.data();
            for(I i=0;i<size;){
                auto p0=static_cast<unsigned char*>(memchr(z+i,0,size-i));
                if(!p0)break;
                i=p0-z+1;
                U q=2*(x+i-1)+1,p=2*t*q+1;
                chk(q>=B&&q<C&&p>lo&&p<=hi&&p%4==3);
                auto e=f.compute(p);
                if(e.q!=q){chk(e.q<=t);continue;}
                hits++;
                if(s==34)core.round(&e,&e+1,0);
                else {chk(v.size()<(1u<<24));v.push_back(e);}
            }
            x+=size;
        }
        if(s==33){
            // Smaller t at the same q always comes first.
            reverse(v.begin(),v.end());
            size_t old=prev.size();
            chk(old+v.size()<(1u<<24));
            prev.insert(prev.end(),v.begin(),v.end());
            inplace_merge(prev.begin(),prev.begin()+old,prev.end(),
                        [](const Entry&x,const Entry&y){return x.q>y.q;});
            flush((hi-1)/(2*(t+2)));
        }
        if(t<10||t%32==31)show(t);
    }
    flush(0);
    chk(hits>0&&core.stat.fresh==hits);
    cerr<<"candidate (q,t) "<<candidates<<endl;
    show(0);
    cout<<"gram,";core.stat.print(s);
}
