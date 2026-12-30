// Here: bash code/firstsieve.sh 105 105 4 43 2 97 40
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <ctime>
#include <fstream>
#include <vector>
#include <numeric>
#include <stdexcept>
#include <gmpxx.h>
using namespace std;
using U=uint32_t;using V=vector<U>;using W=uint64_t;
constexpr U D=1u<<28;
void ck(bool ok){if(!ok)throw logic_error("firstsieve");}
U fit(W x){ck(x<=UINT32_MAX);return U(x);}
bool prime(int p){for(int k=2;k<=p/k;k++)if(p%k==0)return false;return p>1;}
int step(int p,int u){
    mpz_class z;mpz_ui_pow_ui(z.get_mpz_t(),p,u);
    return int(mpz_sizeinbase(z.get_mpz_t(),2));
}
struct Sieve{
    int R,R0,u,last,c,P,J,N;
    Sieve(int r,int r0,int v,int s,int a,int p,int j)
      :R(r),R0(r0),u(v),last(s),c(a),P(p),J(j),N(j*v){
        ck(R%R0==0&&15015%R==0&&R0%15==0&&u>=1&&u<=16&&last<=P&&P<=251&&J>0&&J<=40&&c>=1&&c<=4);
    }
    bool allowed(int a,int r){
        int y=2*a+1,x=2*(y%3==1)+(y%5==2||y%5==3);
        return gcd(y,r)==1&&(c==4||__builtin_parity(unsigned(x&c)));
    }
    // Auxiliary variable y is 1/v in each selected unit class. Its
    // projection to any factor of d stays fixed through the comparison.
    template<bool upper> V mass(int d){
        int r=upper?R0:R,K=r*d;
        ck(gcd(r,d)==1&&W(N+1)*K<300000000);
        V t((N+1)*K),nx(K),h(K),w(K);
        for(int j=0;j<K;j++)if(j%d==1&&allowed(j,r))t[j]=D;
        for(int p=3;p<=P;p+=2)if(prime(p)&&d%p){
            int b=step(p,u);U bias=upper?p-1:0;
            for(int j=0;j<K;j++)nx[j]=W(j)*p%K;
            U top=*max_element(t.begin(),t.begin()+K);
            fill(h.begin(),h.end(),upper?(W(top)+p-2)/(p-1):0);
            for(int it=0;it<30;it++){
                for(int j=0;j<K;j++){
                    auto a=nx[j];w[j]=fit((W(t[a])+h[a]+bias)/p);
                }
                h.swap(w);
            }
            V ring((b+1)*K);
            U num=p<=31?4:2,den=p<=31?3:1;
            vector<uint8_t> ratio(K);
            for(int j=0;j<K;j++)ratio[j]=(r%p==0&&j%p==0)?den:num;
            for(int i=0;i<=N;i++){
                U* row=t.data()+i*K,*dest=ring.data()+i%(b+1)*K;
                const U* src=ring.data()+(max(0,i-b)%(b+1))*K;
                for(int j=0;j<K;j++){
                    U z=i?(W(src[nx[j]])+bias)/p:h[j];
                    dest[j]=fit(W(row[j])+z);
                    row[j]=fit(W(row[j])+(W(z)*ratio[j]+(upper?den-1:0))/den);
                }
            }
        }
        return t;
    }
    void run(const char* file){
#ifdef FIRST_EXPOSE
        ofstream extra(string(file)+".units",ios::binary);
#endif
        ofstream f(file,ios::binary);
        uint32_t end=1;ck(*(uint8_t*)&end==1);
        int n=(N+1)*R;
        V total(n),old(n);vector<W> loose(n),inter(n);
        cout<<"star,"<<R<<','<<R0<<','<<u<<','<<last<<','<<c<<','<<P<<','<<J<<','<<D<<'\n';
        vector<int> ps;
        for(int l=5;l<=last;l+=2)if(prime(l)&&R%l){
            auto one=mass<false>(l);
            int sz=(N+1)*R0*l;
            vector<W> overlap(sz);
            // Take the maximum only over the other unit class.
            for(auto p:ps){
                auto two=mass<true>(p*l);
                V mx(sz);
                int stride=l*R0;
                for(int i=0;i<=N;i++)for(int j=0;j<p*stride;j++)
                    if(j%l&&j%p){
                        U& a=mx[i*stride+j%stride];
                        a=max(a,two[i*stride*p+j]);
                    }
                for(int j=0;j<sz;j++)overlap[j]+=mx[j];
                for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
                    U v=0;
                    for(int h=a%R0;h<stride;h+=R0)v=max(v,mx[i*stride+h]);
                    inter[i*R+a]+=v;
                }
            }
            V disc(n),best(l*R);
            W gain=0,improved=0,base=0,raw=0;
            for(int i=N;i>=0;i--){
                for(int a=0;a<R;a++){
                    U v=UINT32_MAX,m=UINT32_MAX,y=UINT32_MAX;
                    for(int h=a;h<l*R;h+=R)if(h%l){
                        U x=one[i*l*R+h];
                        W z=overlap[i*l*R0+h%(l*R0)];
                        U s=x>z?U(x-z):0;
                        m=min(m,x);
                        y=min(y,s);
                        best[h]=max(best[h],s);
                        v=min(v,best[h]);
                    }
                    int j=i*R+a;
                    loose[j]+=m;
                    W t=loose[j]>inter[j]?loose[j]-inter[j]:0;
                    old[j]=max({fit(t),old[j],i<N?old[j+R]:0});
                    disc[j]=v;
                    total[j]=fit(W(total[j])+v);
                    ck(total[j]>=old[j]);
                    if(J<=12)cout<<"delta,"<<l<<','<<i<<','<<a<<','<<v<<','<<y<<','<<old[j]<<'\n';
                    improved+=total[j]>old[j];gain+=v;base+=old[j];raw+=y;
                }
#ifdef FIRST_EXPOSE
                extra.write((const char*)best.data(),4*l*R);ck(bool(extra));
#endif
            }
            f.write((const char*)disc.data(),4*n);ck(bool(f));
            ps.push_back(l);
            W cumulative=accumulate(total.begin(),total.end(),W(0));
            cout<<"added,"<<l<<','<<gain<<','<<raw<<','<<cumulative<<','<<base<<','<<improved<<'\n'<<flush;
            cerr<<"p "<<l<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
        f.close();ck(bool(f));
    }
};
int main(int argc,char** argv){
    ck(argc==9);
    Sieve s(stoi(argv[1]),stoi(argv[2]),stoi(argv[3]),stoi(argv[4]),stoi(argv[5]),stoi(argv[6]),stoi(argv[7]));
    s.run(argv[8]);
}
