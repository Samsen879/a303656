// Here: bash code/radialextra.sh 2 (also 1, 3 and 4).
// Lower one-residue and upper two-residue masses of the short factor.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <ctime>
#include <fstream>
#include <vector>
#include <numeric>
#include <stdexcept>
#include <cstdlib>
using namespace std;
using U=uint32_t;using V=vector<U>;using Wide=uint64_t;
constexpr U D=1u<<28;
void ck(bool x){if(!x)throw logic_error("extra");}
U fit(Wide x){ck(x<=UINT32_MAX);return U(x);}
bool prime(int p){for(int k=2;k<=p/k;k++)if(p%k==0)return false;return p>1;}
int bits(int p,int u){
    Wide n=1;for(int j=0;j<u;j++){ck(n<=UINT64_MAX/p);n*=p;}
    return 64-__builtin_clzll(n);
}
struct Extra{
    int R,R0,N,u,P,s;bool trial;
    vector<int> ps;
    V loss,covered;
    vector<Wide> singles,pairs;
    Extra(int s_,bool t):R(t?105:15015),R0(t?15:105),N(t?48:320),u(t?4:8),P(t?23:97),s(s_),trial(t),
        ps(t?vector<int>{11,13,17}:vector<int>{17,19,23,29,31}),
        loss((N+1)*R),covered(loss.size()),singles(loss.size()),pairs((N+1)*R0){}
    bool pass(int a,int r){
        int y=2*a+1,x=2*(y%3==1)+(y%5==2||y%5==3);
        return gcd(y,r)==1&&(s==4||__builtin_parity(unsigned(x&s)));
    }
    template<bool upper> V transform(int d){
        int r=upper?R0:R,K=r*d;ck(gcd(r,d)==1&&R%r==0&&Wide(N+1)*K<INT32_MAX);
        V T((N+1)*K),nx(K),h(K),v(K);
        for(int a=0;a<K;a++)if(a%d==1&&pass(a,r))T[a]=D;
        for(int p=3;p<=P;p+=2)if(prime(p)&&d%p){
            int b=bits(p,u);ck(b>0&&b<=N);
            U bias=upper?p-1:0;
            for(int j=0;j<K;j++)nx[j]=Wide(j)*p%K;
            U top=*max_element(T.begin(),T.begin()+K);
            fill(h.begin(),h.end(),upper?(Wide(top)+p-2)/(p-1):0);
            for(int it=0;it<25;it++){
                for(int j=0;j<K;j++){
                    int a=nx[j];v[j]=(Wide(T[a])+h[a]+bias)/p;
                }
                h.swap(v);
            }
            V ring((b+1)*K);
            U num=p<=31?4:2,den=p<=31?3:1;
            vector<uint8_t> ratio(K);
            for(int j=0;j<K;j++)ratio[j]=(r%p==0&&j%p==0)?den:num;
            for(int i=0;i<=N;i++){
                U* row=T.data()+i*K,*dest=ring.data()+i%(b+1)*K;
                const U* src=ring.data()+(max(0,i-b)%(b+1))*K;
                for(int j=0;j<K;j++){
                    U z=i?(Wide(src[nx[j]])+bias)/p:h[j];
                    dest[j]=fit(Wide(row[j])+z);
                    row[j]=fit(Wide(row[j])+(Wide(z)*ratio[j]+(upper?den-1:0))/den);
                }
            }
        }
        V out((N+1)*r,upper?0:UINT32_MAX);
        vector<uint8_t> ok(K);for(int j=0;j<K;j++)ok[j]=gcd(j,d)==1;
        for(int i=0;i<=N;i++)for(int k=0;k<K;k+=r)for(int a=0;a<r;a++)if(ok[k+a]){
            U& y=out[i*r+a];U v=T[i*K+k+a];
            y=upper?max(y,v):min(y,v);
        }
        for(auto x:out)ck(x<UINT32_MAX);
        if(trial)for(int i=0;i<=N;i++)for(int a=0;a<r;a++)
            cout<<(upper?"pair":"one")<<','<<d<<','<<i<<','<<a<<','<<out[i*r+a]<<'\n';
        cerr<<d<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
        return out;
    }
    void run(const char* name){
        cout<<"extra,"<<s<<','<<R<<','<<R0<<','<<P<<','<<u<<','<<N<<','<<D<<'\n';
        for(int l:ps){
            V one=transform<false>(l);
            for(size_t i=0;i<loss.size();i++){
                singles[i]+=one[i];loss[i]=max(loss[i],one[i]);
            }
            for(int r:ps)if(r<l){
                auto two=transform<true>(r*l);
                for(size_t i=0;i<two.size();i++)pairs[i]+=two[i];
            }
            for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
                int j=i*R+a;Wide x=singles[j],y=pairs[i*R0+(a%R0)];
                if(x>y)loss[j]=max(loss[j],fit(x-y));
            }
        }
        for(int i=N;i>=0;i--){
            Wide total=0,raw=0,hi=0;int n=0;
            for(int a=0;a<R;a++){
                int j=i*R+a;
                U x=loss[j];
                covered[j]=i==N?x:max(x,covered[j+R]);
                if(trial)cout<<"delta,"<<i<<','<<a<<','<<x<<','<<covered[j]<<'\n';
                total+=covered[j];raw+=x;hi=max<Wide>(hi,covered[j]);n+=!!covered[j];
            }
            cout<<"saved,"<<i<<','<<n<<','<<raw<<','<<total<<','<<hi<<'\n';
        }
        uint32_t endian=1;ck(*(uint8_t*)&endian==1);
        ofstream f(name,ios::binary);
        f.write((char*)covered.data(),sizeof(U)*covered.size());f.close();ck(bool(f));
    }
};
int main(int argc,char**argv){
    ck(argc==4);int s=stoi(argv[1]),test=stoi(argv[2]);
    ck(s>=1&&s<=4&&(test==0||test==1));
    Extra x(s,test);x.run(argv[3]);
}
