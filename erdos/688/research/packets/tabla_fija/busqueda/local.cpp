// B-307. Buscador de clases para intervalos cortos. No interviene en la prueba.
#include <algorithm>
#include <array>
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

using namespace std;
struct Table {
    int n, q, m;
    vector<int> p,base,res,count,who,loss,hole,place,gain,index;
    vector<vector<int>> hits,ids;
    mt19937 gen;
    int rnd(int b){return int((uint64_t(gen())*b)>>32);}
    Table(int nn,int qq,unsigned seed): n(nn),q(qq),gen(seed) {
        for(int i=q;i<=n;++i) {
            int f=2;
            while(f*f<=i && i%f) ++f;
            if(f*f>i) p.push_back(i);
        }
        m=p.size(); base.resize(m); loss.resize(m);res.resize(m,-1);
        int sz=0; for(int j=0;j<m;++j){base[j]=sz;sz+=p[j];}
        hits.resize(sz);gain.resize(sz);count.resize(n+1);who.resize(n+1);
        place.resize(n+1);ids.resize(n+1);
        for(int x=1;x<=n;++x){
            place[x]=hole.size();hole.push_back(x);
            for(int j=0;j<m;++j) {
                int id=base[j]+x%p[j];
                hits[id].push_back(x);ids[x].push_back(id);++gain[id];
            }
        }
        index.resize(m);iota(index.begin(),index.end(),0);
    }
    void change(int i,int r) {
        if(res[i]==r)return;
        if(res[i]>=0)for(int x:hits[res[i]]) {
            who[x]^=i;
            if(--count[x]==1)++loss[who[x]];
            else if(!count[x]){
                place[x]=hole.size();hole.push_back(x);
                for(int h:ids[x])++gain[h];
            }
        }
        res[i]=r;loss[i]=0;
        for(int x:hits[r]){
            if(count[x]==0){
                ++loss[i]; for(int h:ids[x])--gain[h];
                int y=hole.back();hole[place[x]]=y;place[y]=place[x];hole.pop_back();
            }else if(count[x]==1)--loss[who[x]];
            who[x]^=i;++count[x];
        }
    }
    int search(int center,int low,int prefix,int steps,int noise) {
        int f=0;while(f<m && p[f]<=low)++f;
        int g=f;while(g<m && p[g]<=prefix)++g;
        int best=n+1;
        for(int j=0;j<g;++j)change(j,base[j]+center%p[j]);
        shuffle(index.begin()+g,index.end(),gen);
        for(int kk=g;kk<m;++kk){
            int i=index[kk],r=-1,v=0,ties=0;
            for(int h=base[i];h<base[i]+p[i];++h) {
                if(gain[h]<v)continue;
                if(gain[h]>v)v=gain[h],ties=0;
                if(rnd(++ties)==0)r=h;
            }
            change(i,r);
        }
        vector<int> tabu(m), pool(m);
        for(int step=1;step<=steps && !hole.empty();++step){
            best=min(best,(int)hole.size());
            int x=hole[rnd(hole.size())];
            auto& opt=ids[x];
            bool walk=rnd(1000)<noise;
            int v=100000,z=0;
            for(int i=f;i<m;++i){
                int d=loss[i]-gain[opt[i]];
                if(tabu[i]>=step && d>=0)d+=3;
                if(walk && d<=1)d=0;
                if(d>v)continue;
                if(d<v)z=0,v=d;
                pool[z++]=i;
            }
            int u=pool[rnd(z)];tabu[u]=step+2+rnd(7);
            change(u,opt[u]);
        }
        return min(best,(int)hole.size());
    }
    void dump()const{
        cout<<n<<" "<<q;
        for(int j=0;j<m;++j)cout<<" "<<res[j]-base[j];
        cout<<endl;
    }
};
int main(int argc,char** argv){
    if(argc!=6 && argc!=8)return 2;
    int n=atoi(argv[1]),q=atoi(argv[2]),loops=atoi(argv[3]),steps=atoi(argv[4]);
    unsigned seed=strtoul(argv[5],nullptr,10);mt19937 gen(seed);
    if(q<2 || n<101 || n>10000 || q>11 || loops<1 || steps<1)return 2;
    int best=n;
    for(int t=0;t<loops;t++) {
        Table a(n,q,gen());
        int c=n/4+gen()%(1+n/2);
        int l[]={11,13,17,19,23,29,31,37,41,43};
        int prefix=l[gen()%10],low=l[gen()%6];
        int noise=10+gen()%240;
        low=min(low,prefix);
        if(argc==8){
            c=atoi(argv[6]);low=prefix=atoi(argv[7]);
            if(c<=0 || c>n || low<5 || low>=a.p.back())return 2;
        }
        int r=a.search(c,low,prefix,steps,noise);
        if(r<best){
            best=r;cerr<<"n "<<n<<" t "<<t<<" c "<<c<<" start "<<prefix<<" frozen "<<low<<" noise "<<noise<<" best "<<best<<endl;
        }
        if(!r){a.dump();return 0;}
    }
    return 1;
}
