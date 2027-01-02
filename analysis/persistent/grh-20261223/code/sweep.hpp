// Here: bash code/sweep_test.sh
// Ratio sweep, with the signed divisor transform applied to the price.
#pragma once
static_assert(N==2);
struct Sweep:Worker{
    using Z=__int128_t;
#ifdef WIDE_SWEEP
    static constexpr int B=20;
#else
    static constexpr int B=24;
#endif
    static constexpr U scale=U(1)<<B;
    struct Node{
        U m,n;
        Mass z;
        I next,tmp,dir;
        uint16_t fm,fn;
    };
    struct Key{
        U d,J;
        I head,off;
        uint16_t len,z,repeated;
    };
    struct Item{I key,node;Mass delta;};
    struct Box{Z lo=0,hi=0;U n=0;};
    vector<I> prime;
    vector<Node> nodes;
    vector<Key> keys;
    vector<Item> items;
    Box boxes[N][N][4];
    U product_count=0,unit_count=0;
    Sweep(){
        vector<Mass>().swap(mass);
        nodes.emplace_back();
    }
    static inline I orient(const Row& x){return x.a>x.b?1:x.a<x.b?2:0;}
    I index_of(U d){
        auto &l=slot(d);
        if(l.id!=id){
            insist(used<(mask+1)*3/4);
            l={d,id,used++};
            insist(prime.size()<=UINT32_MAX-11);
            Key t{d,d,0,I(prime.size()),0,0,0};
            factor(d,[&](I p,int e){
                I bits=(p<=31)+1,bc=1u<<bits;
                insist(p<=524288);
                t.z+=bits;
                t.J=(t.J/p)*(U(p)*(bc-1)-(e==1?bc:bc-1));
                if(e>1)t.repeated|=1u<<(prime.size()-t.off);
                prime.push_back((p<<1)+(e==1));
            });
            t.len=prime.size()-t.off;
            insist(t.z<=20&&t.len<=10);
            keys.push_back(t);
        }
        return l.idx;
    }
    uint16_t deficient(const Key &k,U a){
        if(a==k.d)return 0;
        U r=k.d/a;
        uint16_t z=0;
        for(I i=0;i<k.len;i++)
            if(!(r%(prime[k.off+i]>>1)))z|=1u<<i;
        return z;
    }
    void prepare_delta(const Row& x,I dir){
        divs.of(x.r);
        for(I i=0;i<divs.n;i++){
            U d=divs.a[i].d;
            I ix=index_of(d);
            Key &key=keys[ix];
            U a=x.m==x.r?d:gcd(d,x.m),b=x.n==x.r?d:gcd(d,x.n);
            I h=key.head;
            while(h&&(nodes[h].m!=a||nodes[h].n!=b||nodes[h].dir!=dir))h=nodes[h].next;
            if(!h){
                insist(nodes.size()<(1u<<26));
                h=nodes.size();nodes.emplace_back();
                Node &t=nodes[h];
                t.m=a;t.n=b;t.next=key.head;t.dir=dir;t.z.clear();t.tmp=0;
                t.fm=deficient(key,a);t.fn=deficient(key,b);
                key.head=h;
            }
            if(!nodes[h].tmp){
                items.emplace_back();auto &t=items.back();
                t.key=ix;t.node=h;t.delta.clear();
                nodes[h].tmp=items.size();
            }
            items[nodes[h].tmp-1].delta.put(x.j,x.w);
        }
    }
    struct Bounds{Z lo,hi;};
    // A mixed prime lowers exactly one of u,v when the modulus is divided by p.
    static Z local(Z u,Z v,const I* ps,int size){
        if(!size)return min(u,v);
        I code=*ps,p=code>>2,b=(p<=31?3:1),c=b+((code>>1)&1);
        Z x=local(u,v,ps+1,size-1);
        return b*x-c*((code&1)?local(u/p,v,ps+1,size-1):local(u,v/p,ps+1,size-1));
    }
    inline Bounds scalar(const Key& k,I missing){
        if(missing&k.repeated)return {0,0};
        U factor=1;
        for(I v=missing;v;v&=v-1){
            I p=prime[k.off+__builtin_ctz(v)]>>1;
            factor*=p<=31?3*p-4:p-2;
        }
        Z value=Z(k.J/factor)<<(B-k.z);
        if(__builtin_parity(missing))value=-value;
        return {value,value};
    }
    Bounds weight(const Key& key,const Node &x,const Node &y,U num,U den){
        U d=key.d;
        I fm=x.fm|y.fm,fn=x.fn|y.fn;
        int bits=B-key.z;
        if(!(fm|fn)){
            Z a=Z(key.J)<<bits;
            return {a,a};
        }
        // The less extreme ratio controls both minima for two equal directions.
        Z a=1,b=1;
        if(x.dir==y.dir&&x.dir){
            a=x.dir==1?den:num;
            b=x.dir==1?num:den;
        }else den=1;
        // If one full axis is never smaller, use the other one alone.
        if(!fm&&a>=b)return scalar(key,fn);
        if(!fn&&b>=a)return scalar(key,fm);
        if(fm&fn&key.repeated)return {0,0};
        U u=x.m==d?y.m:y.m==d?x.m:gcd(x.m,y.m);
        U v=x.n==d?y.n:y.n==d?x.n:gcd(x.n,y.n);
        if(a==den&&v%u==0)return scalar(key,fm);
        if(b==den&&u%v==0)return scalar(key,fn);
        I mixed[10];int len=0;
        Z mult=1;
        U both=1;
        for(I i=0;i<key.len;i++){
            I code=prime[key.off+i],p=code>>1,g=p<=31?3:1,h=g+(code&1);
            bool m=fm&(1u<<i),n=fn&(1u<<i);
            if(!m&&!n){mult*=U(p)*g-h;both*=p;}
            else if(m&&n){mult=-mult;}
            else mixed[len++]=(code<<1)+(!m);
        }
        Z z=mult*local(Z(u/both)*a,Z(v/both)*b,mixed,len)*(Z(1)<<bits);
        if(den==1)return {z,z};
        Z t=z/den;
        if(t*den==z)return {t,t};
        return {t-(z<0),t+(z>0)};
    }
    // floor or ceiling of signed w times unsigned t / 2^B, without forming w*t
    static inline Z times(Z w,T t,bool high){
        T u=w<0?T(-w):T(w);
        insist(u<(T(1)<<64));
        T r=T(U(u))*U(t),s=T(U(u))*U(t>>64)+(r>>64);
        insist(s<(T(1)<<(61+B)));
        T z=(s<<(64-B))+(U(r)>>B)+((high^(w<0))&&((U(r)&(scale-1))!=0));
        return w<0?-Z(z):Z(z);
    }
    static inline void invoice(Box& out,const Mass& a,int i,const Mass& b,int j,
                               Bounds w,int rep,bool count){
        if(count)add(out.n,U(a.c[i])*b.c[j]*rep);
        if(w.lo==0&&w.hi==0)return;
        insist(a.w[i]<=UINT64_MAX-a.c[i]&&b.w[j]<=UINT64_MAX-b.c[j]);
        T x=T(a.w[i])*b.w[j],y=T(a.w[i]+a.c[i])*(b.w[j]+b.c[j]);
        Z lo=times(w.lo,w.lo<0?y:x,false),hi=times(w.hi,w.hi<0?x:y,true);
        insist(!__builtin_add_overflow(out.lo,lo*rep,&out.lo));
        insist(!__builtin_add_overflow(out.hi,hi*rep,&out.hi));
    }
    void tally(const Mass& a,const Mass& b,Bounds w,I cat,int rep,bool count){
        if(!count&&!w.lo&&!w.hi)return;
        for(I v=a.mask;v;v&=v-1){
            I i=__builtin_ctz(v);
            for(I u=b.mask;u;u&=u-1){
                I j=__builtin_ctz(u);
                invoice(boxes[min(i,j)][max(i,j)][cat],a,i,b,j,w,rep,count);
            }
        }
    }
    void group(const Group& g){
        auto &p=v[g.pos];
        I dir=orient(p);
        U num=max(p.a,p.b),den=min(p.a,p.b);
        items.clear();
        for(I i=g.pos;i<g.pos+g.n;i++)prepare_delta(v[i],dir);
        tab.visits+=items.size();
        for(auto &t:items){
            const auto &x=nodes[t.node];const auto &key=keys[t.key];
            for(I u=key.head;u;u=nodes[u].next){
                const auto &y=nodes[u];
                ++product_count;
                auto w=weight(key,x,y,num,den);
                if(y.z.mask)tally(t.delta,y.z,w,dir?3:1,2,key.d==1);
                if(y.tmp)tally(t.delta,items[y.tmp-1].delta,w,dir?2:0,1,key.d==1);
            }
        }
        for(auto &t:items){
            auto &x=nodes[t.node];
            x.tmp=0;
            for(I bits=t.delta.mask;bits;bits&=bits-1){
                I i=__builtin_ctz(bits);
                x.z.put(i,t.delta.w[i]);
                x.z.c[i]+=t.delta.c[i]-1;
            }
        }
    }
    void round(const Label *a,const Label *b){
#ifndef SWEEP_ALL
        if(b-a<256){Worker::round(a,b);return;}
#endif
        int k=band(a->q);
        prepare(a,b,k);
        if(groups.empty()){
            sort(v.begin(),v.end(),[](const Row &x,const Row &y){return tie(x.a,x.b)<tie(y.a,y.b);});
            for(I i=0,j;i<v.size();i=j){
                for(j=i+1;j<v.size()&&v[i].a==v[j].a&&v[i].b==v[j].b;j++){}
                groups.push_back({i,j-i});
            }
        }
        I pos=0;
        for(auto &g:groups){g.pos=pos;pos+=g.n;}
        insist(pos==v.size());
        sort(groups.begin(),groups.end(),[&](Group l,Group r){
            auto &x=v[l.pos],&y=v[r.pos];
            return T(max(x.a,x.b))*min(y.a,y.b)>T(max(y.a,y.b))*min(x.a,x.b);
        });
        insist(++id);used=0;prime.clear();nodes.resize(1);keys.clear();
        for(auto& z:boxes)for(auto& t:z)for(auto& h:t)h={};
        for(auto g:groups)group(g);
        U total=0;tab.heavy+=groups.size();
        for(I i=0;i<N;i++)for(I j=i;j<N;j++)for(I c=0;c<4;c++){
            auto &y=boxes[i][j][c];
            insist(y.hi>=0&&y.lo<=y.hi&&(y.n||(!y.hi&&!y.lo)));
            tab.cell[k][i][j][c].merge({T(max(Z(0),y.lo)),T(y.hi),y.n});
            total+=y.n;
        }
        insist(total==U(b-a)*(b-a));
    }
};
