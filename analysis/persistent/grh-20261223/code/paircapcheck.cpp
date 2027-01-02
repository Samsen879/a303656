// Here: bash code/paircapcheck.sh 4
// Integer check: push binned masses, as opposed to pulling threshold queries.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <string>
#include <ctime>
#include <vector>
#include <sstream>
using namespace std;
using U=uint64_t;
using Z=__uint128_t;
using V=vector<U>;
constexpr U S=U(1)<<60,D=U(1)<<44;
constexpr int M=96;
int log2i(Z x){int r=0;while(x>>1){x>>=1;r++;}return r;}
int mark(int x){Z h=Z(x)*x*x*x;return h==1?0:log2i(h-1)+1;}
int ibound(int m){
    int a=1,b=(1<<24);
    while(a<b){
        int d=(a+b)/2;
        if(Z(d)*d*d*d<(Z(1)<<m))a=d+1;else b=d;
    }
    return a;
}
void add(U& a,U b){assert(a<=UINT64_MAX-b);a+=b;}
U rat(U x,U y){assert(y>0&&x<=y);return Z(x)*S/y;}
U mul(U x,U y){return Z(x)*y>>60;}
int main(int argc,char** argv){
    assert(argc==2);
    int u=atoi(argv[1]);assert(u==4||u==8);
    int N=40*u,L=N+1,F=L*L;
    V A(F*(M+1)),B(A.size());
    A[0]=D;
    vector<int> ps;
    for(int p=3;p<(1<<19);p+=2){
        bool ok=true;
        for(int t:ps){
            if(t*t>p)break;
            if(p%t==0){ok=false;break;}
        }
        if(ok)ps.push_back(p);
    }
    string l;assert(getline(cin,l)&&l.find("cap,4,4,pairmove,40,"+to_string(u)+",20,5,9,14,")==0);
    int count=0;Z weighted=0;
    vector<int> cap;
    for(int m=0;m<=M;m++)cap.push_back(ibound(m));
    int n=int(ps.size());assert(n==43389);
    for(int at=0;at<n;){
        int p=ps[at],b=p,t=0,ix=at;
        if(p>=101){
            assert(getline(cin,l));
            replace(l.begin(),l.end(),',',' ');
            stringstream in(l);int a;
            in>>a>>b>>t;assert(a==p&&b>=p);
        }
        U W=0;
        while(ix<n&&ps[ix]<=b){
            U q=ps[ix];Z z=1;
            if(q<=65535||u==4)for(int j=0;j<u;j++)z*=q;
            int real;
            if(q>65535&&u==8){
                // Avoid q^8 in a 128-bit word. Shift by an even number
                // after q^4, with lower and upper integer endpoints.
                Z h=Z(q)*q*q*q;
                Z c=h>>16,e=c+1;
                real=log2i(c*c)+32;
                assert(log2i(e*e)+32==real);
            }else real=log2i(z);
            if(p<101)t=real;
            assert(t==real);
            W+=S/(q*q);
            ix++;
        }
        assert(ps[ix-1]==b&&log2i(p)==log2i(b)&&(p>251||ix==at+1));
        if(p>=101){
            int y=304;
            for(auto h:vector<pair<int,int>>{{151,353},{401,424},{751,450},{1471,470},{3001,480},{16384,500}})
                if(p>=h.first)y=h.second;
            U v=0;
            for(int m=0;m<=M;m++){
                U h=cap[m],q=p;
                U z=(h*y<=1000*q?rat(y*y,1000000):rat(q*(2*h*y-1000*q),1000*h*h));
                U cnt=0;
                for(int i=N-t;i<=N;i++)for(int j=N-t;j<=N;j++)
                    add(cnt,A[m*F+i*L+j]);
                add(v,mul(z,cnt));
            }
            weighted+=Z(W)*v;
            count++;
            cout<<p<<','<<b<<','<<W<<','<<v<<'\n';
        }
        if(ix==n)break;
        fill(B.begin(),B.end(),0);
        int K=p==3?16:p<11?8:p<=31?4:p<=251?2:1;
        int lo=(p==3);
        int threshold=24+4*((9*(log2i(p)-5))/12);
        for(int m=0;m<=M;m++){
            const U* a=A.data()+m*F;
            if(none_of(a,a+F,[](U v){return v!=0;}))continue;
            U r=(p>31&&p<16384&&m>=threshold)?2:1;
            U w[17]{};
            if(K==1){
                U low=S,high=S;
                for(int j=at;j<ix;j++){
                    U q=ps[j];
                    low=Z(low)*(q-r)/q;
                    high=(Z(high)*(q-r)+q-1)/q;
                }
                w[0]=low;w[1]=S-high;
            }else{
                U x=p<=31?4:r,y=p<=31?3:1;
                w[0]=rat(y*p-x,y*p);
                for(int k=1;k<=K;k++){
                    y*=p;
                    if(k<K)w[k]=rat(x*(p-1),y*p);
                    else w[k]=rat(x,y);
                }
            }
            int step[17];
            for(int k=lo;k<=K;k++)step[k]=m+mark(k+1-lo);
            for(int j=0;j<L;j++)for(int i=0;i<L;i++)if(U mass=a[i*L+j]){
                for(int k=lo;k<=K&&step[k]<=M;k++)if(U inc=mul(w[k],mass)){
                    U* d=B.data()+step[k]*F;
                    for(int s=lo;s<=k;s++)for(int v=lo;v<=k;v++)
                        add(d[min(N,i+t*s)*L+min(N,j+t*v)],inc);
                }
            }
        }
        A.swap(B);at=ix;
    }
    assert(getline(cin,l)&&l.find("end,")==0);
    assert(weighted<Z(S)*D);
    cout<<"end,"<<count<<','<<U(weighted>>64)<<','<<U(weighted)<<'\n';
    cerr<<"CPU "<<double(clock())/CLOCKS_PER_SEC<<" floor "<<double(weighted)/(double(S)*D)<<'\n';
}
