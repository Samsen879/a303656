// Replay here after FOLD: bash code/joinscan.sh 2048
#define BRIDGE_LINE_ONLY
#include "anglepairs.cpp"
#include <cmath>
using Triple=array<U,3>;
constexpr U S=1<<28;
static U cube(U D,U k){
    chk(k&&D%k==0);
    if(B(k)*k>D)return S+1;
    B a=(B(k)*k)<<84;
    auto val=[&](U i){return B(i)*i*i*D;};
    U x=1+U(cbrt(double(a)/D));
    chk(x<=S+2);
    while(val(x)<a)x++;
    while(x&&val(x-1)>=a)x--;
    chk(x&&x<=S&&val(x)>=a&&val(x-1)<a);
    return x;
}
struct Row{
    U labels=0,orders=0,repeated=0,small=0,repN=0,pass=0,passN=0,hit=0,hitpa=0,hitN=0;
    U pairs=0,probes=0,tying=0,maxn=0,pmax=0,okgain=0,logwt=0,tight=0;
    vector<U> primes;
    Row(){
        for(U p=257;p<3001;p+=2){
            bool ok=true;
            for(U l=3;l*l<=p;l+=2)if(p%l==0){ok=false;break;}
            if(ok)primes.push_back(p);
        }
    }
    void load(int s,U q,vector<Triple>& R){
        chk(R.size()<16000000);
        sort(R.begin(),R.end());labels+=R.size();
        for(size_t i=0,j;i<R.size();i=j){
            U D=R[i][0];
            chk(D%q==0 && D<(U(1)<<41));
            j=i+1;
            while(j<R.size()&&R[j][0]==D){chk(R[j][1]>R[j-1][1]);++j;}
            ++orders;
            U n=j-i;
            if(n<=1)continue;
            ++repeated;repN+=n;
            if(D<=300001)++small;
            pairs+=n*(n-1)/2;
            chk(n<=128);maxn=max(n,maxn);
            U T=0,K=0;
            for(U a=i;a<j;a++){
                U k=R[a][2];K=max(K,k);
                T+=cube(D,k);
            }
            U best=0;
            array<U,128> val;
            for(U l:primes){
                if(l>=q||l>D)break;
                if(D%l)continue;
                probes+=n*(n-1)/2;
                U cnt=0;
                for(U a=0;a<n;a++){
                    val[a]=line(R[i+a][1],D,l);
                    for(U b=0;b<a;b++)cnt+=val[a]==val[b];
                }
                tying+=cnt;
                best=max(best,cnt*2);
            }
            if(best)hit++;
            bool ok=D>300001&&16*n*T<=S;
            if(ok){
                ++pass;passN+=n;
                if(best){++hitpa;hitN+=n;}
                if(n+best<n*n)++okgain;
                if(B(n*n)*n*n*n*n*K*K*4096<=D)++tight;
                pmax=max(pmax,n);
                logwt+=n+best;
            }
            if(repeated<=2||!(repeated%10007)||n>=5||(best&&!(hit%301))){
                cout<<"example,"<<s<<','<<q<<','<<D<<','<<n<<','<<T<<','<<best<<','<<ok;
                for(U a=i;a<j;a++)cout<<','<<R[a][1]<<','<<R[a][2];
                cout<<'\n';
            }
        }
        R.clear();
    }
    void show(int s){
        cout<<"row,"<<s<<','<<labels<<','<<orders<<','<<repeated<<','<<pairs<<','<<repN
            <<','<<small<<','<<probes<<','<<tying<<','<<hit<<','<<maxn<<','<<pass<<','<<passN
            <<','<<hitpa<<','<<hitN<<','<<okgain<<','<<logwt<<','<<pmax<<','<<tight<<endl;
    }
};
int main(int argc,char** argv){
    chk(argc==2);
    int n=stoi(argv[1]);
    chk(n==1||n==2048);
    Blocks b(n,".work/lo");
    vector<Triple> R;
    cout<<"joinscan,"<<n<<','<<S<<endl;
    for(int s=0;s<11;s++){
        Row r;U q=0;
        U count=b.range(s,s+1,[&](int t,const Entry&e){
            chk(s==t&&e.p>10000000&&e.p<=b.limit&&e.p/2%e.a==0&&e.p/2%e.b==0);
            if(q!=e.q&&!R.empty())r.load(s,q,R);
            q=e.q;
            U C=gcd(e.a,e.b);
            U D=e.p/2/C;
            B k=B(e.a/C)*(e.b/C);
            chk(k<=D&&D%k==0);
            R.push_back({D,e.p,U(k)});
        });
        if(!R.empty())r.load(s,q,R);
        chk(count==r.labels);
        r.show(s);
        rusage ru{};chk(getrusage(RUSAGE_SELF,&ru)==0);
        cerr<<"slice "<<s<<" cpu "<<clock()/1.e6<<" KiB "<<ru.ru_maxrss<<endl;
    }
}
