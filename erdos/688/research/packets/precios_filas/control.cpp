// Excluye el 17 en n fijo recorriendo las filas enteras de todos los primos.
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
using Z=long long;
using Row=vector<Z>;
long long calls=0;
void explore(Row& W,Z total,const Row& P,int k,int d,Z& best){
    ++calls;
    if(total<=best)return;
    if(k>=d||P[k]>(int)W.size()){best=total;return;}
    int p=P[k];Row costs(p);
    for(int j=0;j<(int)W.size();++j)costs[j%p]+=W[j];
    Z minimum=*min_element(costs.begin(),costs.end());
    if(total-minimum<=best)return;
    if(k+1==d){best=total-minimum;return;}
    if(minimum==0){explore(W,total,P,k+1,d,best);return;}
    for(int r=0;r<p;++r){
        if(total-costs[r]<=best)continue;
        Row tmp=W;
        for(int j=r;j<(int)tmp.size();j+=p)tmp[j]=0;
        explore(tmp,total-costs[r],P,k+1,d,best);
    }
}
int main(){
    constexpr int q=17;
    int n,r,a,previous=16,ct=0;
    bool filled[17]={};
    Z claimed;
    for(int count=0;count<36;++count){
        if(!(cin>>n>>r>>a>>claimed) || n<17 || n>3931 || r<n || r>3942) return 3;
        if(count>=26){
            const int expected[10]={-1,0,1,2,3,4,5,6,14,15};
            if(n!=r || n!=(count==26?3727:3769) || a!=expected[count-26])return 12;
        }else if(a==-1){
            if(previous+1!=n || r>=3931) return 6;
            previous=r;
        }else{
            if(n!=3931 || previous!=3930 || r!=3942 || a<0 || a>=17 || filled[a])return 7;
            int c=(3932-a)%17;
            if(filled[c])return 8;
            filled[a]=filled[c]=true;
        }
        Row P,W(n+1);Z margin=0;
        for(int i=1;i<=n;++i){
            if(!(cin>>W[i]))return 4;
            if(a>=0&&i%q==a && W[i]!=0)return 5;
            if(W[i]<0||W[i]>(1LL<<40))return 2;
            margin+=W[i];
        }
        calls=0;
        for(int p=q+(a>=0);p<=n;++p){
            bool prime=true;
            for(int u=2;u*u<=p;u++)if(p%u==0)prime=false;
            if(!prime)continue;
            Z best=0;
            for(int i=1;i<=p;++i){
                Row R;
                for(int x=i;x<=n;x+=p)R.push_back(W[x]);
                explore(R,accumulate(R.begin(),R.end(),0LL),P,0,int(P.size()),best);
            }
            margin-=best;
            P.push_back(p);
        }
        Z mx=*max_element(W.begin(),W.end());
        if(margin!=claimed)return 9;
        for(int p=n+1;p<=r;++p){
            bool prime=true;
            for(int u=2;u*u<=p;u++)if(p%u==0)prime=false;
            if(prime)margin-=mx;
        }
        if(margin<=0)return 10;
        if(count>=26 && margin<=(count==26?12:10)*mx)return 13;
        ct+=int(P.size());
        cout<<n<<" "<<r<<" "<<a<<" "<<claimed<<" "<<mx<<" "<<margin<<" "<<calls<<endl;
    }
    cin>>ws;
    if(!cin.eof() || previous!=3930 || !all_of(begin(filled),end(filled),[](bool x){return x;}))return 11;
    cout<<"CONTROL_OK 17..3942 "<<ct<<" maximos"<<endl;
}
