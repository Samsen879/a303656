// Here: python3 -I -B -S code/linecheck.py
#define main grid_main
#include "linegrid.cpp"
#undef main
int main(){
    int a;
    while(scanf("%d",&a)==1){
        if(a==0){
            double x=num(),y=num(); Ceil u(x),v(y);
            printf("%a %a\n",(u+v).show(),(u*v).show());
        }else{
            int k,t,d;
            assert(scanf("%d%d%d%d%d",&N,&T,&k,&t,&d)==5);
            R=T+1;
            Step f=readstep();
            Vec v((N+1)*(d?R:1)),w;
            for(auto& z:v)z=num();
            if(a==1)transfer(v,w,k,f,t,d);
            else {assert(a==2&&!d); w=geom(v,k,f.x,f.end);}
            for(auto z:w)printf(" %a",asdouble(z));
            printf("\n");
        }
    }
}
