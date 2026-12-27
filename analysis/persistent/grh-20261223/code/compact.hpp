// Replay: bash code/compact_test.sh
// Must follow the definition of Worker in windows.cpp, with APPEND_WINDOW.
#pragma once
static_assert(N==2);
struct Compact: Worker {
    struct Node{Mass z;I g,next;};
    struct Aux{U c,e;};
    struct Filter{
        Rate rate;
        U m,n,w;
        int rep;
        Filter(const Row& x,const Row& y,const Aux& t,int z):
            rate(x,y),m(1),n(1),w(gcd(x.r,t.c*t.e)),rep(z){
            if(w!=1){
                m=t.c==1?1:gcd(x.m,t.c);
                n=t.e==1?1:gcd(x.n,t.e);
            }
        }
    };
    vector<Node> nodes;
    vector<Aux> aux;
    vector<Filter> f;
    vector<I> active;
    vector<Mass> cells;
    I off[2049];
    Compact(){
        vector<Mass>().swap(mass);
        nodes.emplace_back();
    }
    I index_groups(){
        I H=0,prior=0;
        aux.clear();
        for(auto& g:groups){
            if(g.n<I(cut))break;
            g.pos=prior;prior+=g.n;
            auto &y=v[g.pos];
            aux.push_back({y.m/y.x,y.n/y.x});
            ++H;
        }
        if(!H)return 0;
        insist(++id);used=0;tab.heavy+=H;
        I size=1;
        for(I h=H;h>0;--h){
            const I g=h-1,s=groups[g].pos,end=s+groups[g].n;
            for(I i=s;i<end;i++){
                auto&r=v[i];divs.of(r.x);
                for(I j=0;j<divs.n;j++){
                    DivKey d=divs.a[j].d;auto &l=slot(d);
                    if(l.id!=id){
                        insist(used++<(mask+1)*3/4);
                        l={d,id,0};
                    }
                    if(!l.idx||nodes[l.idx].g!=g){
                        if(size==nodes.size())nodes.emplace_back();
                        auto &t=nodes[size];
                        t.z.clear();t.g=g;t.next=l.idx;l.idx=size++;
                    }
                    nodes[l.idx].z.put(r.j,r.w);
                }
            }
        }
        return prior;
    }
    void scan(I i,I H,I end,int k){
        const Row& x=v[i];divs.of(x.r);
        size_t len=size_t(H)*divs.n;
        insist(len<(1u<<24));
        if(cells.size()<len)cells.resize(len);
        f.clear();
        for(I g=0;g<H;g++){
            auto [pos,n]=groups[g];
            f.emplace_back(x,v[pos],aux[g],i<pos+n?1:2);
        }
        active.clear();
        for(I j=0;j<divs.n;j++){
            off[j]=active.size();
            auto &l=slot(divs.a[j].d);
            if(l.id==id)for(I u=l.idx;u&&nodes[u].g<H;u=nodes[u].next){
                auto &t=nodes[u];
                active.push_back(t.g);
                cells[j*H+t.g]=t.z;
            }
        }
        off[divs.n]=active.size();
        tab.visits+=active.size();
        for(I j=0;j<divs.k;j++){
            I step=divs.first[j],span=divs.last[j];
            for(I a=0;a<divs.n;a+=span)
                for(I b=a+step;b<a+span;b++){
                    auto *s=cells.data()+b*H;
                    auto *t=cells.data()+(b-step)*H;
                    for(I h=off[b];h<off[b+1];h++){
                        I g=active[h];
                        if(s[g].mask)t[g].minus(s[g]);
                    }
                }
        }
        U count=0;
        for(I j=0;j<divs.n;j++){
            if(off[j]==off[j+1])continue;
            auto [d,inf]=divs.a[j];
            U a=x.m==x.r?d:gcd(x.m,d),b=x.n==x.r?d:gcd(x.n,d);
            Interval natural{};
            if(a==b)natural=coeff(x,f[0].rate,a,b,inf);
            auto *z=cells.data()+j*H;
            for(I h=off[j];h<off[j+1];h++){
                I g=active[h];
                auto &y=z[g];if(!y.mask)continue;
                auto &t=f[g];
                Interval r;
                if(t.w==1){
                    r=a==b?natural:coeff(x,t.rate,a,b,inf);
                } else {
                    auto cf=inflation(t.w*gcd(x.r/t.w,d));
                    U u=t.m==1?a:t.m*gcd(x.m/t.m,d),v0=t.n==1?b:t.n*gcd(x.n/t.n,d);
                    r=coeff(x,t.rate,u,v0,cf);
                }
                for(I bits=y.mask;bits;bits&=bits-1){
                    int b0=__builtin_ctz(bits);
                    count+=y.c[b0];
                    record(tab.cell[k][min(b0,x.j)][max(b0,x.j)][t.rate.cat],r,y.w[b0],y.c[b0],t.rep);
                }
            }
        }
        insist(count==end);
    }
    void round(const Label *a,const Label *b){
        int k=band(a->q);
        prepare(a,b,k);
        I first=index_groups();
        if(first){
            I H=0,end=0;
            for(I i=0;i<v.size();i++){
                if(i==end&&i<first)end+=groups[H++].n;
                scan(i,H,end,k);
            }
        }
        for(I i=first;i<v.size();i++){
            auto &x=v[i];tab.direct+=i-first+1;
            auto unit=coeff(x,Rate(x,x),1,1,Inf{});
            for(I j=first;j<=i;j++){
                auto &y=v[j];Rate r(x,y);
                U d=gcd(x.r,y.r);
                Interval z=unit;
                if(d!=1){
                    U u=x.m==x.r&&y.m==y.r?d:gcd(x.m,y.m);
                    U w=x.n==x.r&&y.n==y.r?d:gcd(x.n,y.n);
                    z=coeff(x,r,u,w,inflation(d));
                }
                record(tab.cell[k][min(x.j,y.j)][max(x.j,y.j)][r.cat],z,y.w,1,i==j?1:2);
            }
        }
    }
};
