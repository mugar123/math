// Control externo al buscador. Las claves son tuplas de restos sin identificar los reflejos.
// Entrada por el flujo estándar. Compilar con g++ -std=c++17 -O3.
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
using Z=int64_t;
using Row=vector<Z>;
using Bits=bitset<384>;
using Dict=unordered_map<u16string,Bits>;
static void check(bool ok,const char* s){if(!ok)throw runtime_error(s);}
static int mod(int a,int p){int v=a%p;return v<0?v+p:v;}
static Z readprice(int wide){
    check(wide==1||wide==2||wide==4,"ancho");
    Z v=0;
    for(int k=0;k<wide;++k){int c=cin.get();check(c>=0,"EOF");v+=Z(c)<<(8*k);}
    return v;
}
static vector<int> prime;
static int rem(const string& a,int p){
    int u=0;
    check(!a.empty(),"ancla vacía");
    for(char c:a){check(c>='0'&&c<='9',"ancla");u=(u*10+c-'0')%p;}
    return u;
}
static Z numRows=0,numMax=0,numParents=0,numLinks=0;
static void block(int start,int end){
    int lo=-1,hi=0,steps=0,family=0,sparse=0;
    cin>>lo>>hi>>steps>>family>>sparse;
    check(lo==start&&hi==end&&steps>0&&steps<=71&&sparse==1&&family>=19,"bloque");
    vector<int> sizes;
    for(auto p:prime)if(p>=lo&&p<=hi)sizes.push_back(p);
    check(sizes.front()==lo,"extremo");
    vector<u16string> init(1);
    for(int p:prime)if(p<19){
        vector<u16string> old;
        for(auto& u:init)for(int r=0;r<p;++r)old.push_back(u+char16_t(r));
        init.swap(old);
    }
    check(init.size()==11*13*17,"inicio");
    vector<vector<u16string>> possible(sizes.size(),init);
    for(int level=0;level<steps;++level){
        int p=0,count=0;
        cin>>p>>count;
        check(count>0&&count<=100000&&p==prime.at(3+level)&&p<=379,"nivel");
        vector<Dict> front(sizes.size());
        Bits all;
        for(int i=0;i<p;++i)all.set(i);
        vector<int> active;
        for(int i=0;i<int(sizes.size());++i){
            if(possible[i].empty())continue;
            active.push_back(i);
            numParents+=possible[i].size();
            numLinks+=p*possible[i].size();
            front[i].reserve(possible[i].size());
            for(auto& u:possible[i])check(front[i].emplace(u,all).second,"tupla duplicada");
        }
        for(int id=0;id<count;++id){
            ++numRows;
            int m=0,dw=0,dc=0;
            string a;
            cin>>a>>m>>dw>>dc;
            check(cin.get()=='\n'&&find(sizes.begin(),sizes.end(),m)!=sizes.end(),"fila");
            vector<int> code;
            for(int q:prime)if(q<=p)code.push_back(rem(a,q));
            Row w(m+1,0),pref(m+1,0),fresh(p,0);
            for(int x=1;x<=m;++x){
                bool free=true;
                for(int j=0;j<int(code.size());++j){
                    if(prime[j]==p&&p>=family)continue;
                    if(x%prime[j]==code[j])free=false;
                }
                if(free)w[x]=readprice(dw);
                pref[x]=pref[x-1]+w[x];
                fresh[x%p]+=w[x];
            }
            Row costs(hi+1,0);
            for(int q:prime)if(q>p&&q<=hi){
                Z cap=q<m?readprice(dc):*max_element(w.begin(),w.end());
                Z exact=0;
                for(int b=1;b<=min(m,q);++b){
                    Z total=0;
                    for(int i=b;i<=m;i+=q)total+=w[i];
                    exact=max(exact,total);
                }
                check(cap==exact,"máximo");
                costs[q]=exact;++numMax;
            }
            partial_sum(costs.begin(),costs.end(),costs.begin());
            check(pref[m]>costs[m],"precio no estricto");
            // No se extrapola ninguna hoja sin comprobar exactamente el peso retenido.
            for(int i:active){
                int b=sizes[i];
                if(costs[b]>=pref[m])continue;
                for(int t=1-m;t<=b-1;++t){
                    int left=max(1,1-t),right=min(m,b-t);
                    if(right<left)continue;
                    Z allowance=pref[right]-pref[left-1]-costs[b];
                    if(allowance<=0)continue;
                    for(int sign:{1,-1}){
                        int offset=sign==1?t:b+1-t;
                        u16string u;
                        for(int j=0;j<int(code.size())-1;++j)
                            u+=char16_t(mod(offset+sign*code[j],prime[j]));
                        auto it=front[i].find(u);
                        if(it==front[i].end()||it->second.none())continue;
                        // La clase r del primo nuevo paga todos sus puntos, incluso fuera del recorte.
                        for(int r=0;r<p;++r){
                            if(p<family&&r!=code.back())continue;
                            if(fresh[r]<allowance)it->second.reset(mod(offset+sign*r,p));
                        }
                    }
                }
            }
        }
        size_t remain=0;
        for(int i:active){
            possible[i].clear();
            for(auto& row:front[i])for(int j=0;j<p;++j)
                if(row.second[j])possible[i].push_back(row.first+char16_t(j));
            remain+=possible[i].size();
        }
        if(lo==1559&&p==31) {
            for(int i=0;i<int(sizes.size());i++) {
                vector<u16string> wanted;
                if(sizes[i]==1583)for(int a=833;a<=839;a++)for(int x:{a,1584-a}) {
                    u16string t;
                    for(int q:prime)if(q<=31)t+=char16_t(x%q);
                    wanted.push_back(t);
                }
                auto v=possible[i];sort(v.begin(),v.end());sort(wanted.begin(),wanted.end());
                check(v==wanted,"frontera");
            }
        }
        cout<<"BLOQUE "<<lo<<" primo "<<p<<" listas "<<count<<" quedan "<<remain<<"\n"<<flush;
    }
    for(auto& v:possible)check(v.empty(),"rama sin cubrir");
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    try{
        vector<bool> ok(1871,true);
        for(int i=2;i<=1870;++i)if(ok[i]){
            if(i>=11)prime.push_back(i);
            for(int j=2*i;j<=1870;j+=i)ok[j]=false;
        }
        block(1291,1458);
        block(1459,1558);
        block(1559,1600);
        check(cin.peek()==-1,"datos sobrantes");
        cout<<"CONTROL_OK 1291..1600 "<<numRows<<" filas "<<numMax<<" máximos "<<numParents
            <<" padres "<<numLinks<<" extensiones\n";
    }catch(const exception& e){cerr<<"VIOLATION: "<<e.what()<<"\n";return 10;}
}
