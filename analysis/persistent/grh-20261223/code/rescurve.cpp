// Here: bash code/rescurve.sh 105 105 4 43 2 97 40 97 4
#define SIFT_LIBRARY
#include "pairedsift.cpp"
#include <fstream>
constexpr U grid=1ull<<28;
bool isprime(int p){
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
// A fresh lower bound. Transfer the geometric tails by positive mass,
// with the saturated bin initialized from zero.
void down(Table& t,int p,int b){
    int N=t.N,R=t.R;auto& W=t.W;auto& H=t.H;auto& next=t.next;
    fill(H.begin(),H.end(),0);
    for(int i=0;i<N;i++){
        U* d=t.at(H,min(i+b,N)),*h=t.at(H,i),*w=t.at(W,i);
        for(int a=0;a<R;a++){
            h[a]/=p;
            int r=next[a];d[r]=add(d[r],add(h[a],w[a]));
        }
    }
    V v(R),z(R);
    U* h=t.at(H,N),*w=t.at(W,N);
    for(int k=0;k<52;k++){
        copy(h,h+R,v.begin());
        for(int a=0;a<R;a++){
            int r=next[a];v[r]=add(v[r],add(z[a],w[a]));
        }
        for(int a=0;a<R;a++)z[a]=v[a]/p;
    }
    copy(z.begin(),z.end(),h);
    U n=p<=31?4:2,d=p<=31?3:1;
    U den=d*d*p*p,left=n*(p*d-n),right=n*d*(p-1);
    copy(w,w+R,v.begin());
    for(int i=N;i>=0;i--){
        U* out=t.at(W,min(N,i+b)),*in=i==N?v.data():t.at(W,i),*u=t.at(H,i);
        for(int a=0;a<R;a++){
            int r=next[a];out[r]=add(out[r],fit((B(left)*in[a]+B(right)*u[a])/den));
        }
    }
}
int main(int argc,char** argv){
    check(argc==11);
    int R=stoi(argv[1]),u=stoi(argv[2]),z=stoi(argv[3]),c=stoi(argv[4]);
    int P0=stoi(argv[5]),N=stoi(argv[6])*u,P1=stoi(argv[7]),width=stoi(argv[8])*u;
    check(R==105&&1<=u&&u<=16&&15<=z&&z<=P0&&P0<=97&&P0<=P1&&P1<=501);
    check(N>=8*u&&N<=40*u&&width>=u&&N%width==0);
    int bins=1+N/width,rows=(N+1)*R;
    auto band=[&](int i){return i/width;};
    ifstream fin(argv[9],ios::binary);
    ofstream fout(argv[10],ios::binary);
    uint32_t one=1;check(*(uint8_t*)&one==1);
    Table t(R,P1,u,c,true);resize_table(t,N);
    for(int p=3;p<=P1;p+=2)if(isprime(p)){
        auto b=shift(t,p);t.masses(p,b);
        if(p<=P0)t.threshold(p,b);
    }
    V m(rows),M(rows);vector<V> loss(bins,V(rows));
    cout<<"curve,"<<R<<','<<u<<','<<z<<','<<c<<','<<P0<<','<<N<<','<<P1<<','<<width<<','<<unit<<'\n';
    for(int l=5;l<=z;l+=2)if(isprime(l)&&R%l){
        int h=R*l;
        Table low(h,P1,u,c,true);resize_table(low,N);
        for(int p=3;p<=P1;p+=2)if(isprime(p))down(low,p,shift(low,p));
        // Profile holds lower bounds for the least mass of j nonzero
        // classes, uniformly within this band and base gcd class.
        vector<vector<V>> profile(bins,vector<V>(R+1,V(l,grid)));
        V list(l-1);
        for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
            U total=t.W[i*R+a],sum=0;int j=0;
            auto& r=profile[band(i)][gcd(a,R)];
            for(int x=a;x<h;x+=R){
                U w=low.W[i*h+x];sum=add(sum,w);
                if(x%l)list[j++]=w;
            }
            check(sum<=total&&j==l-1);
            if(!total)continue;
            sort(list.begin(),list.end());sum=0;
            for(int k=1;k<l;k++){
                sum=add(sum,list[k-1]);r[k]=min(r[k],fit((B(sum)*grid)/total));
            }
        }
        for(int k=0;k<bins;k++)for(int g=1;g<=R;g++)if(R%g==0){
            const auto& r=profile[k][g];
            cout<<"profile,"<<l<<','<<k<<','<<g;
            for(int j=1;j<l;j++)cout<<','<<r[j];
            cout<<'\n';
        }
        vector<uint32_t> raw(h);
        for(int i=N;i>=0;i--){
            fin.read((char*)raw.data(),4*h);check(bool(fin));
            for(int a=0;a<R;a++){
                int j=0;
                for(int x=a;x<h;x+=R){
                    if(x%l)list[j++]=raw[x];else check(!raw[x]);
                }
                check(j==l-1);sort(list.rbegin(),list.rend());
                int e=i*R+a;
                m[e]=add(m[e],list.back()<<16);
                M[e]=add(M[e],list.front()<<16);
                int g=gcd(a,R);
                for(int k=0;k<bins;k++){
                    const auto& r=profile[k][g];B val=0;
                    for(int j=1;j<l-1;j++)val+=B(r[j])*(list[j-1]-list[j]);
                    loss[k][e]=add(loss[k][e],fit((val<<16)/grid));
                }
            }
        }
        cerr<<"l "<<l<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    check(fin.peek()==EOF);
    for(int k=0;k<bins;k++){
        int pos=0,used=0;
        Z old=0,y=0;
        for(int j=0;j<rows;j++){
            U a=t.T[j];check(m[j]<=M[j]&&M[j]<=a);
            U C=a-m[j],D=a-M[j],d=loss[k][j];
            check(d<=C-D);
            B val=B(C)*C-B(C+D)*d;
            U top=root(wide(val),2).get_ui();
            check(top<=C&&B(top)*top>=val);
            if(j/R<=N-k*width){
                pos+=top<C;used++;old+=C;y+=top;
            }
            fout.write((const char*)&top,8);
        }
        cout<<"sum,"<<k<<','<<used<<','<<pos<<','<<old<<','<<y<<'\n';
    }
    fout.close();check(bool(fout));
}
