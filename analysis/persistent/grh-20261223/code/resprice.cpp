// Here after rescurve.sh: bash code/resprice.sh 105 105 4 43 2 97 40 97 4 251
#define SIFT_LIBRARY
#define JGRID
#include "pairedsift.cpp"
#include <fstream>
bool prime(int p){
    for(int a=2;a<=p/a;a++)if(!(p%a))return false;
    return p>1;
}
int shift(Table& t,int p){
    Z z;mpz_ui_pow_ui(z.get_mpz_t(),p,t.u);
    for(int i=0;i<t.R;i++)t.next[i]=U(p)*i%t.R;
    return int(mpz_sizeinbase(z.get_mpz_t(),2));
}
void resize_table(Table& t,int N){
    t.N=N;t.len=N+1;
    t.W.resize(t.R*t.len);t.H.resize(t.W.size());t.T.resize(t.W.size());
}
int main(int argc,char** argv){
    check(argc==9&&steps==1);
    int R=stoi(argv[1]),u=stoi(argv[2]),c=stoi(argv[3]),P0=stoi(argv[4]),P1=stoi(argv[5]),width=stoi(argv[6])*u,P=stoi(argv[7]);
    int N=GCD_GRID*u;
    check(R==105&&P0<=P1&&P1<=P&&P>=137&&width>0&&!(N%width));
    Table base(R,P,u,c,false);resize_table(base,N);
    for(int p=3;p<=P1;p+=2)if(prime(p))base.masses(p,shift(base,p));
    int n,k,j;Z zz;
    check(bool(cin>>n>>j>>k>>zz)&&n==P&&j==u&&zz==S);
    vector<Range> ranges;
    for(int i=0;i<k;i++){
        int g,b;Z x,y,z;
        check(bool(cin>>g>>b>>x>>y>>z)&&g>=1&&g<=10&&y>=1&&x>=y&&x+y<S&&z>0);
        ranges.push_back({g,b,x,ceilz(x+y,2),z});
    }
    ifstream f(argv[8],ios::binary);uint32_t m=1;check(*(uint8_t*)&m==1);
    vector<vector<int>> classes(R+1);
    for(int i=0;i<R;i++)classes[gcd(i,R)].push_back(i);
    cout<<"curves,"<<R<<','<<u<<','<<c<<','<<P0<<','<<P1<<','<<N<<','<<width<<','<<P<<','<<S<<'\n';
    for(int group=0;group<=N/width;group++){
        Upper fee{};
        Table t(R,P,u,c,false);resize_table(t,N);
        f.read((char*)t.T.data(),8*t.T.size());check(bool(f));
        fill(t.W.begin(),t.W.end(),0);
        for(int i=0;i<=N;i++)if(i/width==group){
            copy(t.at(base.W,i),t.at(base.W,i)+R,t.at(t.W,i));
        }
        for(int p=P0+1;p<=P;p++)if(prime(p)){
            auto b=shift(t,p);t.threshold(p,b);
            if(p<=P1)continue;
            t.masses(p,b);if(p<=97)continue;
            B total=0;
            for(int i=0;i<=N;i++){
                auto x=t.at(t.T,max(0,N-b-i));
                for(int a=0;a<R;a++){
                    U y=x[t.next[a]];
                    U z=fit((B(y)*y+unit-1)>>44);
                    check(!__builtin_add_overflow(total,B(z)*t.W[i*R+a],&total));
                }
            }
            auto v=ceilz(wide(total)*S,Z(p)*p*unit*unit);
            if(GCD_GRID==12)cout<<"direct,"<<group<<','<<p<<','<<v<<'\n';
            else cerr<<"direct,"<<group<<','<<p<<','<<v<<'\n';
            fee[1+(p>997)][0]+=v;
        }
        for(int g=1;g<=R;g++)if(classes[g].size()){
            Norms a(t,classes[g]);
            for(auto& h:ranges)a.update(fee,h);
        }
        cout<<"fee,"<<group;for(auto& a:fee)cout<<','<<a[0];cout<<'\n';
        cerr<<"band "<<group<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    check(f.peek()==EOF);
}
