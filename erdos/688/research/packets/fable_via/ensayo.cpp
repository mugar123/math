// Unión de una sola clase por primo en 1..n. Solo búsqueda de testigos.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using V = std::vector<int>;
using Small = std::uint16_t;
using Buffer = std::vector<Small>;

// Los extremos enteros se contrastan con potencias enteras en comprobar_ensayo.py.
constexpr std::array<std::array<int,3>,5> casos ={{
    {1000,63,354},{10000,251,2511},{30000,485,6390},
    {100000,1000,17782},{300000,1933,45243}
}};

static bool primo(int q) {
    for(int j=2; j*j<=q; ++j) if(q%j==0) return false;
    return q>1;
}
static void contar(const Small* __restrict__ a, Small* __restrict__ sal, int n) {
    for(int j=0;j<n;++j) sal[j]+=(a[j]==0);
}
static int inicio(int s, int q, int i, int n, std::mt19937& rng) {
    if(s<3) return (n*(i%(s+1)+1)/(s+2))%q;
    if(s==3) return (618033LL*q)/1000000;
    if(s==4) {
        if(q%3==2) for(std::int64_t j=1;j<q;++j)
            if(((j*j)%q)*j%q==2) return int(j);
        return (n/2)%q;
    }
    return int(rng()%q);
}
static int nuevo_coste(const Buffer& mult, int q, int r) {
    int c=0;
    for(int x=r;x<int(mult.size());x+=q) c+=mult[x]==0;
    return c;
}
static void ensayo(int n, int lo, int hi, int s) {
    V ps, a;
    Buffer mult(n), coste(hi+1);
    std::mt19937 rng(17381u+31u*s+101u*n);
    for(int q=lo+1;q<=hi;++q) {
        if(!primo(q)) continue;
        int b=inicio(s,q,int(ps.size()),n,rng);
        // x es el índice de base cero del entero x+1.
        int r=(q+b-1)%q;
        for(int x=r;x<n;x+=q) ++mult[x];
        ps.push_back(q);
        a.push_back(r);
    }
    V orden(ps.size());
    std::iota(orden.begin(),orden.end(),0);
    int un=n-int(std::count(mult.begin(),mult.end(),0));
    int antes=un, pasadas=0;
    for(;;) {
        int prev=un;
        for(int i=int(orden.size())-1;i>0;--i) std::swap(orden[i],orden[rng()%(i+1)]);
        for(int i:orden) {
            int p=ps[i];
            for(int x=a[i];x<n;x+=p) --mult[x];
            std::fill_n(coste.begin(),p,Small(0));
            for(int x=0;x<n;x+=p)
                contar(mult.data()+x,coste.data(),std::min(n-x,p));
            int r=a[i];
            for(int j=0;j<p;++j) if(coste[j]<coste[r]) r=j;
            if(n<=1000) for(int j=0;j<p;++j)
                if(coste[j]!=nuevo_coste(mult,p,j)) throw std::runtime_error("coste");
            un+=int(coste[r])-int(coste[a[i]]);
            a[i]=r;
            for(int x=a[i];x<n;x+=p) ++mult[x];
        }
        ++pasadas;
        if(un!=n-int(std::count(mult.begin(),mult.end(),0))||prev<un)
            throw std::runtime_error("balance");
        if(un==prev) break;
    }
    std::int64_t I=0,P=0;
    V hist(1+*std::max_element(mult.begin(),mult.end()));
    for(auto d:mult) { ++hist[d]; I+=d; P+=std::int64_t(d)*(d-1)/2; }
    std::cout<<n<<'\t'<<s<<'\t'<<ps.size()<<'\t'<<antes<<'\t'<<un<<'\t'
             <<pasadas<<'\t'<<I<<'\t'<<P<<'\t';
    for(int j=0;j<int(hist.size());++j) std::cout<<(j?",":"")<<hist[j];
    std::cout<<'\t';
    for(int i=0;i<int(ps.size());++i) std::cout<<(i?",":"")<<((a[i]+1)%ps[i]);
    std::cout<<std::endl;
}
int main(int argc, char **argv) {
    for(auto [n,lo,hi]:casos) {
        if(argc>1 && std::stoi(argv[1])!=n) continue;
        for(int s=0;s<9;++s) ensayo(n,lo,hi,s);
    }
}
