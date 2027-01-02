// From here: bash code/halfgrid.sh 45 3 38
// Two interleaved families of total weights, one assignment per initial state.
namespace halfgrid {
array<V,4> other;
U moves=0,improved=0,midpolicy=0;
Z paidmix[7][4][2];
B color_mid(int m,int i,int j,int h,int k){
    int a=m*A+L*i+j,b=m*A+L*j+i;
    int l=coeffs[h&k];h=coeffs[h];k=coeffs[k];
    int r=min(h,k);
    return B(cap-l)*other[0][a]+B(l-max(h,k))*other[3][a]+
           B(h-r)*other[1][b]+B(k-r)*other[1][a]+B(r)*other[2][a];
}
struct Costs{B cost[2*M+1];};
Z improved_cost(const vector<pair<int,int>>& rec,int m,const Z& den,U factor,const Z& orig){
    int n=int(rec.size()),l=max(0,m-3),r=m+4;
    check(r<M&&n<=8192);
    vector<Costs> src((n+1)/2);
    vector<int> level(n,2*r);
    vector<Piece> heap;heap.reserve(n);
    B sum=0;
    U left=3*((U(1)<<r)-n);
    auto delta=[&](int i)->B{
        auto& x=src[min(i,n-1-i)];
        int h=level[i];
        return x.cost[h]>x.cost[h-1]?x.cost[h]-x.cost[h-1]:0;
    };
    for(int i=0;i<n;i++){
        auto& z=src[min(i,n-1-i)];
        if(i<=n-1-i){
            auto [x,p]=rec[i];auto [y,q]=rec[n-1-i];
            for(int h=l;h<=r;h++){
                z.cost[2*h]=color(h,x,y,p,q);
                if(h<r)z.cost[2*h+1]=color_mid(h,x,y,p,q);
            }
        }
        sum+=z.cost[2*r];
        heap.push_back({delta(i)<<r,i});
    }
    make_heap(heap.begin(),heap.end());
    while(left&&!heap.empty()){
        pop_heap(heap.begin(),heap.end());
        auto top=heap.back();heap.pop_back();
        if(!top.key)break;
        int i=top.id,k=level[i]/2;
        U width=U(1)<<(r-k),use=min(width,left);
        sum-=(delta(i)*use)>>(r-k);
        ++moves;left-=use;
        if(--level[i]>2*l){
            heap.push_back({delta(i)<<(level[i]/2),i});
            push_heap(heap.begin(),heap.end());
        }
    }
    Z v=ceilz(Y*wide(sum)*factor,den*cap*S);
    if(v<orig){++improved;return v;}
    return orig;
}
#if defined(SAVE_PRELIMINARY) || defined(LOAD_PRELIMINARY)
#include "halfstage.hpp"
#endif
void preliminary(const vector<Group>& ps){
    half_phase=true;
#ifdef LOAD_PRELIMINARY
    reload_stage();
    half_phase=false;
    return;
#endif
    run(ps,0);
    for(int h=0;h<vertices;h++){
        check(answer[h]==answer[h+vertices]);
        other[h]=answer[h];
        for(int m:{0,3,8,16,21,23})for(auto [i,j]:{pair{0,N},pair{0,0},pair{N/2,N/4},pair{N,N}})
            cout<<"half root "<<h<<" "<<m<<" "<<i<<" "<<j<<" "<<other[h][m*A+i*L+j]<<"\n";
    }
    midpolicy=changes;changes=0;
#ifdef SAVE_PRELIMINARY
    checkpoint(true);
#endif
    half_phase=false;
    cerr<<"second phase cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
void results(){
    cout<<"midinfo "<<midpolicy<<" "<<moves<<" "<<improved<<"\n";
    for(int t=0;t<=6;t++)for(int v=0;v<=3;v++)for(int w=0;w<=1;w++)
        cout<<"midcell "<<t<<" "<<v<<" "<<w<<" "<<paidmix[t][v][w]<<"\n";
}
}
