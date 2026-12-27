// From here: bash code/pairweight.sh 52 4 475 4
Z equalprice[4];
struct Source{
    B cost[M+1];
};
struct Piece{
    B key;
    int id;
    bool operator<(const Piece& b)const{
        if(key!=b.key)return key<b.key;
        return id>b.id;
    }
};
void pairinit(const vector<pair<int,int>>& records,int c,int m,int a,int b,const Z& den,U prod){
    int n=records.size(),l=max(0,m-3),r=m+4;
    check(r<M&&n<=1<<13);
    // Reverse pairs appear twice; cache the symmetric prices only once.
    vector<Source> src((n+1)/2);
    vector<int> mass(n,r);
    vector<Piece> heap;
    heap.reserve(n);
    B base=0,sum=0;
    U left=U(1)<<r;
    auto saving=[&](int i)->B{
        int h=mass[i];auto&z=src[min(i,n-1-i)];
        return z.cost[h]>z.cost[h-1]?z.cost[h]-z.cost[h-1]:0;
    };
    for(int i=0;i<n;i++){
        auto&z=src[min(i,n-1-i)];
        if(i<=n-1-i){
            auto [x,p]=records[i];auto [y,q]=records[n-1-i];
            for(int h=l;h<=r;h++)z.cost[h]=color(h,x,y,p,q);
        }
        base+=z.cost[m]*a+z.cost[m+1]*b;
        sum+=z.cost[r];
        heap.push_back({saving(i)<<r,i});left--;
    }
    make_heap(heap.begin(),heap.end());
    while(!heap.empty()&&left){
        pop_heap(heap.begin(),heap.end());auto top=heap.back();heap.pop_back();
        if(top.key==0)break;
        int i=top.id,h=mass[i];U size=U(1)<<(r-h);
        sum-=(saving(i)*min(size,left))>>(r-h);
        left-=min(size,left);auxsteps++;
        if(--mass[i]>l){
            heap.push_back({saving(i)<<(h-1),i});
            push_heap(heap.begin(),heap.end());
        }
    }
    Z f=den*n*cap*S;
    equalprice[c]+=ceilz(Y*wide(base)*prod,f);
    paid[c]+=ceilz(Y*wide(min(sum*n,base))*prod,f);
}
