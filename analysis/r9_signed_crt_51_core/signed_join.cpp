#include <algorithm>
#include <cstdlib>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <unordered_map>
#include <vector>
struct Row {int p,a,b;std::vector<int> hit;};
struct Term {int d,r; int64_t w;};

int posmod(int value,int m) {int r=value%m;return r<0?r+m:r;}
int invert(int n,int m) {
    if(m==1)return 0;
    int a=n,b=m,u=1,v=0;
    while(b) {const int q=a/b;int c=a-q*b;a=b;b=c;c=u-q*v;u=v;v=c;}
    if(a!=1)throw std::runtime_error("inverse");
    return posmod(u,m);
}
struct Conversion {int g, step, inv, period, proj_g, coeff;};
struct Block {
    const std::vector<Row>& rows;
    std::vector<int> inds;
    std::unordered_map<int,std::vector<Conversion>> grid;
    int X=1,Y=1;
    Block(const std::vector<Row>& all,const std::vector<int>& idx):rows(all),inds(idx) {
        for(int i:inds){X=std::lcm(X,rows[i].a);Y=std::lcm(Y,rows[i].b);}
        std::stable_sort(inds.begin(),inds.end(),[&](int i,int j){return rows[i].b<rows[j].b;});
    }
    void prepare(int h) {
        for(int d=1;d<=Y;++d) if(Y%d==0) {
            auto &C=grid[d];C.reserve(inds.size());
            for(int i:inds) {
                const int e=rows[i].b,g=std::gcd(d,e),step=e/g;
                const int m=d*step;
                C.push_back({g,step,invert(d/g,step),m,std::gcd(m,h),Y/std::lcm(m,h)});
            }
        }
    }
    std::vector<Term> terms(int x0,int g,int h) const {
        std::unordered_map<int,int64_t> w;
        std::vector<std::pair<int,int>> active;
        active.reserve(inds.size());
        for(int x=x0;x<X;x+=g) {
            active.clear();
            bool empty=false;
            for(unsigned i=0;i<inds.size();++i) {
                const Row &r=rows[inds[i]];
                const int t=r.hit[x%r.a];
                if(t<0)continue;
                if(r.b==1){empty=true;break;}
                active.emplace_back(i,t);
            }
            if(empty)continue;
            w[h]+=Y/h;
            auto add=[&](auto &&self,unsigned i0,int d,int r,int sign)->void {
                const auto& conv=grid.at(d);
                for(unsigned i=i0;i<active.size();++i) {
                    const auto [j,t]=active[i];
                    const auto c=conv[j];
                    const int delta=t-r;
                    if(delta%c.g)continue;
                    const int z=r+d*posmod((delta/c.g)*c.inv,c.step);
                    w[c.proj_g*h+z%c.proj_g]+=sign*c.coeff;
                    self(self,i+1,c.period,z,-sign);
                }
            };
            add(add,0,1,0,-1);
        }
        std::vector<Term> out;
        for(auto [k,v]:w)if(v)out.push_back({k/h,k%h,v});
        return out;
    }
};
int main(int argc,char **argv) {
    int selected=argc>1?std::atoi(argv[1]):0;
    if(selected<0||selected>1)throw std::runtime_error("cut must be 0 or 1");
    std::ios_base::sync_with_stdio(false);
    int n;std::cin>>n;
    if(n!=51)throw std::runtime_error("expected native 51-row panel");
    std::vector<Row> rows(n);
    for(auto& r:rows) {
        std::cin>>r.p>>r.a>>r.b;r.hit.resize(r.a);
        for(int &v:r.hit){std::cin>>v;if(v < -1 || v>=r.b)throw std::runtime_error("bad hit");}
    }
    const int ax=selected?2149875:2027025,ay=selected?238875:225225;
    std::vector<int> aa,bb;
    for(int i=0;i<n;++i)(ax%rows[i].a==0&&ay%rows[i].b==0?aa:bb).push_back(i);
    Block A(rows,aa),B(rows,bb);
    const int g=std::gcd(A.X,B.X),h=std::gcd(A.Y,B.Y);
    if(g!=61425||h!=6825||A.X!=ax||A.Y!=ay)throw std::runtime_error("cut periods");
    A.prepare(h);B.prepare(h);
    const auto start=std::chrono::steady_clock::now();
    int64_t result=0,joins=0;
    size_t peak=0;
    for(int x=0;x<g;++x) {
        const auto a=A.terms(x,g,h),b=B.terms(x,g,h);
        peak=std::max(peak,a.size()+b.size());
        joins+=a.size()*b.size();
        for(Term p:a)for(Term q:b) {
            const int d=std::gcd(p.d,q.d);
            if((p.r-q.r)%d==0)result+=p.w*q.w*(h/(p.d/d*q.d));
        }
    }
    std::cout<<result<<" joins "<<joins<<" peak_nonzero_keys "<<peak<<" seconds "
             <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";
}
