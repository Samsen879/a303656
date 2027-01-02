// Here: bash code/sharedpart.sh 15015 251 8
#define SIFT_LIBRARY
#define GCD_GRID 40
#include "pairedsift.cpp"

static int largest(int n){
    int m=1;
    for(int p=3;p*p<=n;p+=2)
        if(n%p==0){m=p;while(n%p==0)n/=p;}
    return max(n,m);
}
int main(int argc,char**argv){
    check(argc==4);
    int R=stoi(argv[1]),P=stoi(argv[2]),u=stoi(argv[3]);
    check(15<=R&&R%15==0&&255255%R==0&&31<=P&&P<=5000&&
          1<=u&&u<=32&&R*u<=580000);
    Table t(R,P,u,4,false);
    int n=t.N+1;check(t.N==40*u);
    vector<int> g,id(R,-1);
    for(int j=1;j<=R;j++)if(R%j==0){
        id[j]=g.size();g.push_back(j);
    }
    vector<int> cls;
    for(int a=0;a<R;a++)cls.push_back(id[gcd(a,R)]);
    vector<vector<B>> fee(g.size(),vector<B>(n));
    V m(g.size());
    auto maxima=[&](const V& y,int i){
        fill(m.begin(),m.end(),0);
        for(int a=0;a<R;a++)m[cls[a]]=max(m[cls[a]],y[i*R+a]);
    };
    cout<<"table "<<R<<' '<<P<<' '<<u<<' '<<n<<' '<<g.size()<<'\n';
    for(int p=3;p<=P;p+=2){
        if(largest(p)!=p)continue;
        Z v;mpz_ui_pow_ui(v.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(v.get_mpz_t(),2);
        for(int a=0;a<R;a++)t.next[a]=int(1LL*p*a%R);
        t.threshold(p,b);
        vector<unsigned> yes;
        for(auto h:g)yes.push_back(largest(h)<p?(p<=31?4:3):0);
        for(int i=0;i<n;i++){
            maxima(t.H,i);
            for(size_t j=0;j<g.size();j++){
                check(m[j]<(U(1)<<57));
                fee[j][i]+=B(m[j])*m[j]*yes[j];
                check(fee[j][i]<(B(1)<<123));
            }
        }
    }
    vector<V> tails(g.size(),V(n));
    for(int i=0;i<n;i++){
        maxima(t.T,i);
        for(size_t j=0;j<g.size();j++)tails[j][i]=m[j];
    }
    for(size_t j=0;j<g.size();j++){
        cout<<g[j];
        for(auto y:fee[j])cout<<' '<<wide(y);
        cout<<'\n'<<g[j];
        for(auto y:tails[j])cout<<' '<<y;
        cout<<'\n';
    }
    cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
