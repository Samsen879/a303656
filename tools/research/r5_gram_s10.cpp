#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using P=vector<int>;
constexpr int q=11;
int mod(int a){a%=q;return a<0?a+q:a;}
int inv(int a){static const int v[]={0,1,6,4,3,9,2,8,7,5,10};return v[mod(a)];}
void norm(P &a){while(!a.empty()&&!a.back())a.pop_back();}
P cn(int a){a=mod(a);return a?P{a}:P{};}
int de(const P&a){return int(a.size())-1;}
int co(const P&a,int i){return i<int(a.size())?a[i]:0;}
P plusp(P a,const P&b,int c=1){a.resize(max(a.size(),b.size()));for(size_t i=0;i<b.size();++i)a[i]=mod(a[i]+c*b[i]);norm(a);return a;}
P scale(P a,int c){for(int &x:a)x=mod(x*c);norm(a);return a;}
P prod(const P&a,const P&b){if(a.empty()||b.empty())return {};P c(a.size()+b.size()-1);for(size_t i=0;i<a.size();++i)for(size_t j=0;j<b.size();++j)c[i+j]+=a[i]*b[j];for(int&x:c)x%=q;norm(c);return c;}
pair<P,P> qr(P a,const P&b){assert(!b.empty());P c(max(0,de(a)-de(b)+1));int iv=inv(b.back());while(de(a)>=de(b)){int d=de(a)-de(b),s=a.back()*iv%q;c[d]=s;for(size_t i=0;i<b.size();++i)a[d+i]=mod(a[d+i]-s*b[i]);norm(a);}norm(c);return {c,a};}
P rem(const P&a,const P&b){return qr(a,b).second;}
P quo(const P&a,const P&b){auto z=qr(a,b);assert(z.second.empty());return z.first;}
P monic(P a){return a.empty()?a:scale(a,inv(a.back()));}
P gcdp(P a,P b){while(!b.empty()){P r=rem(a,b);a=b;b=r;}return monic(a);}
P ppow(P a,uint64_t e,const P&f){P b{1};while(e){if(e&1)b=rem(prod(b,a),f);e>>=1;if(e)a=rem(prod(a,a),f);}return b;}
mt19937 rng(20261129);
bool certify=false;
vector<P> equal_degree(const P&f,int d){
 if(de(f)==d)return {f};
 uint64_t power=1;for(int j=0;j<d;++j)power*=q;
 for(;;){P a(de(f));for(int&z:a)z=rng()%q;norm(a);P h=gcdp(f,plusp(ppow(a,(power-1)/2,f),{1},-1));if(de(h)>0&&de(h)<de(f)){auto x=equal_degree(h,d),y=equal_degree(quo(f,h),d);x.insert(x.end(),y.begin(),y.end());return x;}}
}
vector<P> factor_rec(P f){
 f=monic(f);if(de(f)<=0)return {};if(de(f)==1)return {f};
 P der(de(f));for(int j=1;j<=de(f);++j)der[j-1]=j*f[j]%q;norm(der);
 if(der.empty()){P root;for(int j=0;j<=de(f);j+=q)root.push_back(f[j]);auto z=factor_rec(root);vector<P> out;for(auto&a:z)for(int j=0;j<q;++j)out.push_back(a);return out;}
 P g=gcdp(f,der);if(de(g)>0){auto a=factor_rec(g),b=factor_rec(quo(f,g));a.insert(a.end(),b.begin(),b.end());return a;}
 vector<P> out;P h{0,1};
 for(int d=1;2*d<=de(f);++d){h=ppow(h,q,f);P g=gcdp(f,plusp(h,{0,1},-1));if(de(g)>0){auto z=equal_degree(g,d);out.insert(out.end(),z.begin(),z.end());f=quo(f,g);if(de(f)<=0)break;h=rem(h,f);}}
 if(de(f)>0)out.push_back(f);return out;
}
bool irreducible(const P&f){int n=de(f);if(n<=0)return false;P x=rem({0,1},f),h=x;vector<P> iter(n+1);iter[0]=x;for(int j=1;j<=n;++j)iter[j]=h=ppow(h,q,f);if(h!=x)return false;int v=n;for(int p=2;p<=v;++p)if(v%p==0){if(gcdp(f,plusp(iter[n/p],x,-1))!=P{1})return false;while(v%p==0)v/=p;}return true;}
vector<pair<P,int>> factor(const P&f,bool verify=false){assert(!f.empty());verify=verify||certify;auto raw=factor_rec(f);sort(raw.begin(),raw.end());vector<pair<P,int>> z;P pr{1};for(auto&g:raw){if(z.empty()||z.back().first!=g)z.push_back({g,1});else ++z.back().second;if(verify){assert(irreducible(g));pr=prod(pr,g);}}if(verify)assert(pr==monic(f));return z;}
vector<P> divisors(const P&f,int c,int mind,int maxd){auto fs=factor(f);vector<P> ds{P{1}};for(auto [g,e]:fs){vector<P> nd;for(auto a:ds){for(int j=0;j<=e;++j){if(de(a)<=maxd)nd.push_back(a);a=prod(a,g);}}ds=move(nd);}vector<P> out;for(auto a:ds)if(de(a)>=mind&&de(a)<=maxd){assert(a[0]);out.push_back(scale(a,c*inv(a[0])));}return out;}
P square(const P&a){return prod(a,a);}
P root(const P&f,int c,int maxd){if(f.empty()||f[0]!=c*c%q||de(f)%2||de(f)>2*maxd)return {};int d=de(f)/2;P s{c};for(int j=1;j<=d;++j){int z=f[j];for(int i=1;i<j;++i)z-=s[i]*s[j-i];s.push_back(mod(z*inv(2*c)));}norm(s);return square(s)==f?s:P{};}
bool can(const array<int,6>&w){for(int u=2;u<q;++u){int power=u;for(int j=0;j<6;++j){int v=w[j]*power%q;if(v<w[j])return false;if(v>w[j])break;power=power*u%q;}}return true;}
bool isnorm(const P&f){if(f.empty())return true;for(auto [g,e]:factor(f))if(de(g)%2&&e%2)return false;return true;}
void outp(ostream&o,const P&p){o<<'[';for(size_t i=0;i<p.size();++i){if(i)o<<',';o<<p[i];}o<<']';}


P invmod(P a,const P&m){
 P b=m,x{1},y;
 while(!b.empty()){auto [c,r]=qr(a,b);a=b;b=r;P z=plusp(x,prod(c,y),-1);x=y;y=z;}
 assert(de(a)==0);return rem(scale(x,inv(a[0])),m);
}
P field_sqrt6(const P&g){
 assert(de(g)%2==0&&irreducible(g));uint64_t N=1;for(int j=0;j<de(g);++j)N*=q;
 uint64_t odd=N-1;int s=0;while(odd%2==0){odd/=2;++s;}
 P z;
 for(;;){z=P(de(g));for(int&v:z)v=rng()%q;norm(z);if(ppow(z,(N-1)/2,g)==P{10})break;}
 P c=ppow(z,odd,g),x=ppow({6},(odd+1)/2,g),b=ppow({6},odd,g);int m=s;
 while(b!=P{1}){
  int i=0;P bb=b;while(bb!=P{1}){bb=rem(square(bb),g);++i;assert(i<m);}
  P d=ppow(c,uint64_t(1)<<(m-i-1),g);x=rem(prod(x,d),g);c=rem(square(d),g);b=rem(prod(b,c),g);m=i;
 }
 assert(rem(square(x),g)==P{6});return x;
}
vector<P> roots_mod6(const P&Y){
 auto ff=factor(Y);for(auto [g,e]:ff)if(de(g)%2)return {};
 vector<P> roots{P{}};P accumulated{1};
 for(auto [g,e]:ff){
  P r=field_sqrt6(g),power=g;
  for(int j=1;j<e;++j){P diff=quo(plusp({6},square(r),-1),power);P correction=rem(prod(diff,scale(r,inv(12))),g);r=plusp(r,prod(power,correction));power=prod(power,g);assert(rem(square(r),power)==P{6});}
  vector<P> newer;P iv=invmod(accumulated,power),nextmod=prod(accumulated,power);
  for(P old:roots)for(int sign:{1,-1}){
   P corrected=plusp(old,prod(accumulated,rem(prod(plusp(scale(r,sign),old,-1),iv),power)));corrected=rem(corrected,nextmod);assert(rem(square(corrected),nextmod)==P{6});newer.push_back(corrected);
  }
  roots=move(newer);accumulated=move(nextmod);
 }
 return roots;
}
bool canonical_xyz(const P&X,const P&Y,const P&Z){
 for(int u=2;u<q;++u){bool decided=false;
  for(const P* f:{&X,&Y,&Z}){int power=u;for(int j=1;j<=de(*f);++j){int v=(*f)[j]*power%q;if(v<(*f)[j])return false;if(v>(*f)[j]){decided=true;break;}power=power*u%q;}if(decided)break;}
 }return true;
}
int main(int argc,char**argv){
 certify=argc>1;auto start=chrono::steady_clock::now();uint64_t all=0,orbits=0,hits=0,nonconst=0,degree10hits=0;map<int,uint64_t> ydegree,hist;ofstream out("hits10.jsonl");
 auto consume=[&](const P&X,const P&Y,const P&Z){
  ++all;++ydegree[de(Y)];assert(de(X)<=10&&de(Y)<=2&&de(Z)<=6&&plusp(prod(X,Y),square(Z))==P{6});
  if(!canonical_xyz(X,Y,Z))return;++orbits;
  array<P,4> y;array<int,3> ff={3,1,7},hh={10,8,9};for(int i=0;i<3;++i)y[i]=plusp(plusp(X,scale(Y,ff[i])),scale(Z,hh[i]));
  assert(co(y[0],0)==2&&co(y[1],0)==6&&co(y[2],0)==5);
  P T=plusp(y[1],y[2],-1),S=plusp(y[1],y[2]);P F=prod(plusp(square(S),{5}),plusp(square(T),{5}));
  P PP=plusp(scale(plusp(square(y[1]),square(y[2]),-1),inv(20)),cn(-19));
  P J=plusp(scale(plusp(scale(square(y[1]),5),square(y[2]),-1),inv(4)),cn(-500));
  for(P vm:divisors(F,2,max(0,de(F)-16),16)){
   P vp=quo(F,vm),C=scale(plusp(vp,vm,-1),inv(160)),U=scale(plusp(vm,vp),inv(160));
   P A=scale(plusp(U,scale(plusp(PP,cn(-101)),inv(4)),-1),inv(2)),B=plusp(PP,scale(A,4)),K=plusp(J,scale(A,101));
   P f=plusp(plusp(plusp(K,scale(A,-729)),scale(B,-125)),cn(125*729));y[3]=root(f,9,10);if(y[3].empty())continue;
   vector<int> signs;for(int sign:{1,-1}){bool ok=true;for(int j=7;j<=10;++j)if(mod(sign*co(y[3],j))!=co(y[0],j))ok=false;if(ok)signs.push_back(sign);}if(signs.empty())continue;
   assert(de(A)<=16&&de(B)<=16&&de(C)<=16&&plusp(prod(A,B),square(C),-1)==K);
   array<int,4> aa={1,5,3,4},bb={9,4,1,3};for(int i=0;i<4;++i)assert(plusp(plusp(plusp(K,scale(A,-bb[i])),scale(B,-aa[i])),cn(aa[i]*bb[i]))==square(y[i]));
   int d=max({de(A),de(B),de(C)}),e=0;for(const P&v:y)e=max(e,de(v));++hits;++hist[d];if(d)++nonconst;if(e==10)++degree10hits;
   out<<"{\"roots\":[";for(int i=0;i<4;++i){if(i)out<<',';outp(out,y[i]);}out<<"],\"A\":";outp(out,A);out<<",\"B\":";outp(out,B);out<<",\"C\":";outp(out,C);out<<",\"allowed_signs\":";outp(out,signs);out<<",\"X\":";outp(out,X);out<<",\"Y\":";outp(out,Y);out<<",\"Z\":";outp(out,Z);out<<"}\n";out.flush();
  }
  if(orbits%1000==0){double sec=chrono::duration<double>(chrono::steady_clock::now()-start).count();cerr<<"progress all="<<all<<" orbits="<<orbits<<" hits="<<hits<<" e10="<<degree10hits<<" seconds="<<sec<<'\n';}
 };
 for(int code=0;code<161051;++code){int c=code;P Z{0};for(int j=0;j<5;++j){Z.push_back(c%11);c/=11;}norm(Z);P Y{9},X=scale(plusp({6},square(Z),-1),inv(9));consume(X,Y,Z);}
 for(int code=1;code<121;++code){int c=code;P Y{9};for(int j=0;j<2;++j){Y.push_back(c%11);c/=11;}norm(Y);if(de(Y)%2)continue;auto rs=roots_mod6(Y);if(rs.empty())continue;assert(de(Y)==2);int hdeg=4;int N=1;for(int j=0;j<hdeg;++j)N*=11;
  for(P r:rs)for(int hcode=0;hcode<N;++hcode){int cc=hcode;P H{mod(-co(r,0)*inv(9))};for(int j=1;j<=hdeg;++j){H.push_back(cc%11);cc/=11;}norm(H);P Z=plusp(r,prod(Y,H)),X=quo(plusp({6},square(Z),-1),Y);assert(co(Z,0)==0);consume(X,Y,Z);}
 }
 double sec=chrono::duration<double>(chrono::steady_clock::now()-start).count();cout<<"DONE all="<<all<<" orbits="<<orbits<<" hits="<<hits<<" nonconst="<<nonconst<<" e10="<<degree10hits<<" seconds="<<sec<<'\n';for(auto [d,n]:ydegree)cout<<"Ydegree "<<d<<" count "<<n<<'\n';for(auto [d,n]:hist)cout<<"gramdegree "<<d<<" count "<<n<<'\n';assert(all==1771561&&orbits==177173);
}
