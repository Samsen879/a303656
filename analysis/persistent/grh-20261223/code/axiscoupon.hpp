// Here: bash code/axiscoupon.sh 3072 1 0 1
#pragma once
#include <unordered_map>
#include <fstream>
struct AxisCoupon {
    struct Item {
        U r,h,g,D,w,w1,G;
        U cap(U d)const{
            U m=max(h/gcd(h,d),g/gcd(g,d));
            chk(r%d==0 && D%d==0 && D/d%m==0);
            return 16*(D/d/m);
        }
        // Integer endpoints for w * max(0,1-16t(d)/G).
        pair<U,U> saving(U d)const{
            U t=cap(d);
            if(t>=G)return {0,0};
            B v=B(w)*(G-t);
            return {U(v/G),U((v+G-1)/G)};
        }
    };
    vector<Item> rare;
    struct Out {
        Big lo,hi,increment,weight;
        U groups=0,positive=0;
        void pay(U factor,U w,U w1,U v,U v1,pair<U,U> x,pair<U,U> y){
            if(!v)return;
            chk(w>=w1&&v>=v1);
            ++groups;
            weight.term(factor,w,v);
            increment.term(factor,w-w1,v);
            increment.term(factor,w1,v-v1);
            auto greater=[&](Big &z,U a,U b){
                if(B(a)*v>=B(b)*w)z.term(factor,a,v);
                else z.term(factor,b,w);
            };
            greater(lo,x.first,y.first);
            greater(hi,x.second,y.second);
            positive+=x.second||y.second;
        }
        void show(ostream&o)const{
            o<<' '<<groups<<' '<<positive<<' '<<weight.str()<<' '<<increment.str()
              <<' '<<lo.str()<<' '<<hi.str();
        }
    };
    Out diagonal,other,normal;
    U count=0,visits=0,peak=0;
    void push(U r,U h,U g,U D,U w,U w1,U G){
        chk(w>w1&&G>16);
        rare.push_back({r,h,g,D,w,w1,G});
        ++count;
    }
    template<class M>void finish(M&m){
        peak=max<U>(peak,rare.size());
        for(auto &v:rare){
            auto &c=m.core;
            c.divisors(v.r,1);visits+=c.n;
            auto orig=m.values.size();
            vector<U> g(c.n),weight(c.n);
            unordered_map<U,int> index;index.reserve(2*c.n+1);
            for(int i=0;i<c.n;i++){
                auto d=c.ds[i];
                auto &t=m.values[m.get(d)];
                chk(m.values.size()==orig&&t.d==d.d&&t.j==d.j);
                for(int b=0;b<m.n;b++)add(g[i],t.w[b]);
                weight[i]=d.j;
                chk(index.emplace(d.d,i).second);
            }
            // Möbius inversion of the partner sums, and prefix sums of J(d).
            int step=1;U rem=v.r;
            while(step<c.n){
                U p=c.ds[step].d;chk(p>1&&rem%p==0);
                int mult=1;
                do{mult++;rem/=p;}while(rem%p==0);
                int len=mult*step;chk(c.n%len==0);
                for(int l=0;l<c.n;l+=len)for(int i=l;i<l+len-step;i++){
                    chk(c.ds[i].d*p==c.ds[i+step].d&&g[i]>=g[i+step]);
                    g[i]-=g[i+step];add(weight[i+step],weight[i]);
                }
                step=len;
            }
            chk(step==c.n&&rem==1&&weight.back()==(J>>c.num)*v.r*c.den);
            chk(v.cap(v.r)==16&&v.cap(1)>=v.G);
            for(auto &z:rare){
                U d=gcd(v.r,z.r);
                int i=index.at(d);
                chk(g[i]>=z.w);g[i]-=z.w;
                auto &o= &z==&v ? diagonal:other;
                o.pay(weight[i],v.w,v.w1,z.w,z.w1,v.saving(d),z.saving(d));
            }
            for(int i=0;i<c.n;i++)if(g[i]){
                normal.pay(weight[i],v.w,v.w1,g[i],g[i],v.saving(c.ds[i].d),{0,0});
            }
        }
        rare.clear();
    }
    void report(const char *name)const{
        ofstream out(name);chk(out.good());
        out<<"caps "<<count<<" "<<visits<<" "<<peak<<"\n";
        out<<"diag";diagonal.show(out);out<<"\n";
        out<<"both";other.show(out);out<<"\n";
        out<<"one";normal.show(out);out<<"\n";
        out.flush();chk(out.good());
    }
};
