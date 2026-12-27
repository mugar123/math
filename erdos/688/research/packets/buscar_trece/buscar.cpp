// B-320, Erdős 688. Regenera solo los testigos indicados.
// Plan, preparar_parejas y rematar adaptados de B-308, testigos_once.
// El ajuste de pesos y los votos del remate proceden del prototipo B-306.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using namespace std;

struct Azar {
    uint64_t estado;
    uint32_t operator()(uint32_t m) {
        estado ^= estado << 13;
        estado ^= estado >> 7;
        estado ^= estado << 17;
        return uint32_t((uint64_t(uint32_t(estado)) * m) >> 32);
    }
};

bool primo(int p) {
    for (int d = 2; d * d <= p; ++d)
        if (p % d == 0) return false;
    return p >= 2;
}

// Dentro del buscador los sitios son 0,...,n-1. -1 deja libre el primo.
struct Plan {
    int n;
    vector<int> p, r;
    Plan(int n, int prefijo, int centro, int corte = 13) : n(n) {
        for (int q = corte; q <= n; ++q) if (primo(q)) {
            p.push_back(q);
            r.push_back(q <= prefijo ? centro % q : -1);
        }
    }
    vector<int> ocupados() const {
        vector<int> h(n);
        for (size_t i = 0; i < p.size(); ++i)
            if (r[i] >= 0)
                for (int x = r[i]; x < n; x += p[i]) h[x] = 1;
        return h;
    }
    void emitir() const {
        for (size_t i = 0; i < r.size(); ++i)
            if (r[i] < 0 || r[i] >= p[i]) throw logic_error("residuo inválido");
        auto h = ocupados();
        if (count(h.begin(), h.end(), 0))
            throw logic_error("cobertura incompleta");
        cout << "{\"n\":" << n << ",\"q\":" << p.front() << ",\"residuos\":[";
        for (size_t i = 0; i < r.size(); ++i)
            cout << (i ? "," : "") << (r[i] + 1) % p[i];
        cout << "]}";
    }
};

// Primera fase opcional. Se reservan los primos altos para parejas y
// aciertos simples. En el resto se buscan clases de tres o más sitios.
struct Sitio {
    int x, mensaje;
};
struct Clase {
    int r = -1, valor = 0, ruido = 0, suma = 0;
    vector<Sitio> sitios;
};
struct Grupo {
    int i, coste, elegida = -1;
    vector<Clase> menu = {Clase{}};  // la primera opción devuelve el primo a la reserva
};

void preparar_parejas(Plan& plan, Azar& azar, bool variante) {
    const int n = plan.n;
    int a = n * ((variante ? 339 + int(azar(23)) : 351 + int(azar(31)))) / 1000;
    int b = n * ((variante ? 641 + int(azar(23)) : 624 + int(azar(30)))) / 1000;
    int L = n * ((variante ? 780 + int(azar(16)) : 782 + int(azar(28)))) / 1000;
    vector<int> h = plan.ocupados(), w(n);
    for (int x = 0; x < n; ++x)
        w[x] = L - b + a - max({0, a - x, x - b});
    vector<Grupo> grupos;
    for (int i = 0; i < int(plan.p.size()); ++i) {
        int p = plan.p[i];
        if (plan.r[i] >= 0 || p * 2 > n) continue;
        Grupo g{i, 2 * L - b + a - p};
        for (int r = 0; r < p; ++r) {
            Clase c;
            c.r = r;
            c.valor = -g.coste;
            for (int x = r; x < n; x += p) if (!h[x]) {
                c.sitios.push_back({x, 0});
                c.valor += w[x];
            }
            if (c.sitios.size() >= 3 && c.valor > 0) g.menu.push_back(move(c));
        }
        grupos.push_back(move(g));
    }

    // Subir el precio de los sitios disputados. Se retiene la iteración
    // con menor suma de precios y máximos por primo.
    vector<int> precio(n), mejor(n), uso(n);
    int minimo = numeric_limits<int>::max();
    auto saldo = [&](const Clase& c) {
        int v = c.valor;
        for (auto s : c.sitios) v -= precio[s.x];
        return v;
    };
    for (int t = 0; t < (variante ? 110 : 135); ++t) {
        int total = 0;
        fill(uso.begin(), uso.end(), 0);
        for (int v : precio) total += v;
        for (auto& g : grupos) {
            int k = 0, mayor = 0;
            for (int j = 1; j < int(g.menu.size()); ++j) {
                int v = saldo(g.menu[j]);
                if (v > mayor) mayor = v, k = j;
            }
            total += mayor;
            for (auto s : g.menu[k].sitios) ++uso[s.x];
        }
        if (total < minimo) minimo = total, mejor = precio;
        int paso = 128 / (1 + t / 6);
        for (int x = 0; x < n; ++x)
            precio[x] = clamp(precio[x] + paso * (uso[x] - 1), 0, w[x]);
    }
    precio = mejor;
    int espera = (variante ? 31 + int(azar(24)) : 31 + int(azar(38)));
    int lote = (variante ? 2 + int(azar(4)) : 1 + int(azar(6)));
    int ruido = (variante ? int(azar(32)) : int(azar(52)));
    for (auto& g : grupos) {
        int mayor = 0;
        for (auto& c : g.menu) mayor = max(mayor, saldo(c));
        g.menu.erase(remove_if(g.menu.begin() + 1, g.menu.end(),
                     [&](const Clase& c) { return saldo(c) < (variante ? mayor - 340 : mayor - 510); }), g.menu.end());
        for (auto& c : g.menu) {
            c.ruido = int(azar(ruido));
            for (auto& s : c.sitios) s.mensaje = w[s.x] - precio[s.x];
        }
    }

    // Mensajes de máximo y suma. Cada sitio estima cuánto se perdería
    // si se encargase a otro primo. Se fijan antes las decisiones con
    // más distancia entre la primera y la segunda opción.
    vector<int> primero(n), segundo(n), autor(n, -1);
    int libres = int(grupos.size());
    for (int t = 0; libres; ++t) {
        vector<pair<int, int>> orden;
        bool fijar = t >= espera && (t - espera) % 5 == 0;
        fill(primero.begin(), primero.end(), 999999);
        fill(segundo.begin(), segundo.end(), 999999);
        for (int j = 0; j < int(grupos.size()); ++j) {
            auto& g = grupos[j];
            if (plan.r[g.i] != -1) continue;
            int u = -1000000, v = -1000000;
            for (int k = 0; k < int(g.menu.size()); ++k) {
                auto& c = g.menu[k];
                c.suma = c.ruido - (k ? g.coste : 0);
                for (auto s : c.sitios) c.suma += s.mensaje;
                if (c.suma > u) v = u, u = c.suma, g.elegida = k;
                else v = max(v, c.suma);
            }
            if (fijar) orden.emplace_back(u - v + int(azar(30)), j);
            for (int k = 1; k < int(g.menu.size()); ++k) {
                auto& c = g.menu[k];
                for (auto s : c.sitios) {
                    int x = s.x, d = (k == g.elegida ? v : u) - c.suma + s.mensaje;
                    if (d < primero[x]) {
                        segundo[x] = primero[x];
                        primero[x] = d;
                        autor[x] = j;
                    } else segundo[x] = min(segundo[x], d);
                }
            }
        }
        if (fijar) {
            sort(orden.rbegin(), orden.rend());
            int cuantos = 0;
            for (auto par : orden) {
                auto& g = grupos[par.second];
                auto& c = g.menu[g.elegida];
                bool choque = false;
                for (auto s : c.sitios) choque |= h[s.x] == 2;
                if (choque) continue;
                plan.r[g.i] = c.r < 0 ? -2 : c.r;  // -2 reserva la pareja o el acierto simple
                for (auto s : c.sitios) h[s.x] = 2;
                --libres;
                if (++cuantos == lote) break;
            }
            replace(h.begin(), h.end(), 2, 1);
        }
        for (int j = 0; j < int(grupos.size()); ++j) {
            auto& g = grupos[j];
            if (plan.r[g.i] != -1) continue;
            for (auto& c : g.menu) for (auto& s : c.sitios) {
                int x = s.x, d = autor[x] == j ? segundo[x] : primero[x];
                s.mensaje = h[x] ? 0 : (3 * s.mensaje + 2 * clamp(d, 0, w[x]) + 2) / 5;
            }
        }
    }
    replace(plan.r.begin(), plan.r.end(), -2, -1);
}

// Fase final. Las clases activas se agrupan por primo. Sus sitios se
// concatenan en una lista por primo para recorrerlos en cada iteración.
struct Fila {
    int a, inicio, fin, votos = 0;
};
struct Opciones {
    vector<int> xs;
    vector<Fila> filas;
    int elegida;
};

int rematar(Plan& plan, Azar& azar, int pasos, int lote) {
    const int n = plan.n, np = int(plan.p.size()), unidad = 10000;
    auto h = plan.ocupados();
    int faltan = int(count(h.begin(), h.end(), 0));
    int libres = int(count(plan.r.begin(), plan.r.end(), -1));
    vector<int> peso(n, unidad), usos(n);
    vector<Opciones> opciones(np);
    for (int ronda = 0; faltan > libres; ++ronda) {
        vector<int> activos;
        for (int i = 0; i < np; ++i) {
            if (plan.r[i] >= 0) continue;
            auto& g = opciones[i];
            g.xs.clear();
            g.filas.clear();
            int p = plan.p[i];
            for (int a = 0; a < p && a + p < n; ++a) {
                int ini = int(g.xs.size());
                for (int x = a; x < n; x += p) if (!h[x]) g.xs.push_back(x);
                int fin = int(g.xs.size());
                if (fin - ini >= 2) g.filas.push_back({a, ini, fin});
                else g.xs.resize(ini);
            }
            if (!g.filas.empty()) activos.push_back(i);
        }
        if (activos.empty()) break;
        int vueltas = ronda ? pasos : 3 * pasos;
        for (int t = 0; t < vueltas; ++t) {
            fill(usos.begin(), usos.end(), 0);
            for (int i : activos) {
                auto& g = opciones[i];
                int mejor = unidad;
                Fila* voto = nullptr;
                for (auto& f : g.filas) {
                    int s = 0;
                    for (int j = f.inicio; j < f.fin; ++j) s += peso[g.xs[j]];
                    if (s > mejor) mejor = s, voto = &f;
                }
                if (!voto) continue;
                if (t >= vueltas / 3) ++voto->votos;
                for (int j = voto->inicio; j < voto->fin; ++j) ++usos[g.xs[j]];
            }
            int paso = (ronda ? 600 : 1900) * vueltas / (vueltas + 17 * t);
            for (int x = 0; x < n; ++x)
                peso[x] = clamp(peso[x] + paso * (1 - usos[x]), 0, unidad);
        }
        vector<pair<int, int>> orden;
        for (int i : activos) {
            auto& g = opciones[i];
            int mejor = 0;
            for (auto& f : g.filas) if (f.votos > mejor) {
                mejor = f.votos;
                g.elegida = f.a;
            }
            if (mejor) orden.emplace_back(1024 * mejor + int(azar(120 * vueltas)), i);
        }
        sort(orden.rbegin(), orden.rend());
        int cuantos = 0;
        for (auto par : orden) {
            int i = par.second, p = plan.p[i], a = opciones[i].elegida;
            int nuevos = 0;
            for (int x = a; x < n; x += p) nuevos += !h[x];
            if (nuevos < 2) continue;
            plan.r[i] = a;
            --libres;
            faltan -= nuevos;
            for (int x = a; x < n; x += p) h[x] = 1;
            if (++cuantos == lote || faltan <= libres) break;
        }
        if (!cuantos) break;
    }
    if (faltan > libres) return faltan - libres;
    // Queda a lo sumo un sitio pendiente por cada primo aún disponible.
    int x = 0;
    for (int i = 0; i < np; ++i) if (plan.r[i] < 0) {
        while (x < n && h[x]) ++x;
        plan.r[i] = x < n ? x++ % plan.p[i] : 0;
    }
    return 0;
}

// Con el prefijo corto fijo se intenta mejorar el saldo de parejas.
// U y F son listas crecientes. us y fs son sus sumas parciales.
// La evaluación descuenta los sitios nuevos y corrige los dos extremos.
struct Pulir {
    int n,m,s;
    Plan& pl;
    using V=vector<int>;
    struct Fila {int r,i,j;};
    struct Grupo {int i;vector<Fila> cls;};
    vector<Grupo> grupos;
    V x,h,F,U,fs,us,A;
    Pulir(Plan& pl,int pre):n(pl.n),pl(pl),h(n) {
        for(int i=0;i<int(pl.p.size());++i) if(pl.p[i]<=pre){
            for(int j=pl.r[i];j<n;j+=pl.p[i])h[j]=1;
        }
        for(int i=0;i<int(pl.p.size());++i)if(pl.p[i]>pre&&pl.p[i]*2<=n){
            int p=pl.p[i];
            Grupo g{i,{}};
            for(int r=0;r<p;++r){
                int ini=int(x.size());
                for(int j=r;j<n;j+=p)if(!h[j])x.push_back(j);
                if(int(x.size())-ini>=3 || r==pl.r[i]){
                    g.cls.push_back({r,ini,int(x.size())});
                }else x.resize(ini);
            }
            if(!g.cls.empty())grupos.push_back(move(g));
        }
        for(auto& g:grupos)touch(g,pl.r[g.i],1);
        U.reserve(n);us.reserve(n);F.reserve(n);fs.reserve(n);A.reserve(n);
        update();
    }
    void touch(Grupo& g,int r,int d) {
        if(r>=0)for(int j=r;j<n;j+=pl.p[g.i])h[j]+=d;
    }
    int slope(int k){
        if(k<0 || k>int(F.size()))throw logic_error("saldo sin definir");
        return us.back()-us[U.size()-k]-us[k]-fs[k];
    }
    void update() {
        U.clear();F.clear();us.clear();fs.clear();
        us.push_back(0); fs.push_back(0);
        for(int i=0;i<int(pl.p.size());++i)if(pl.r[i]<0)F.push_back(pl.p[i]),fs.push_back(fs.back()+pl.p[i]);
        for(int j=0;j<n;++j)if(!h[j])U.push_back(j),us.push_back(us.back()+j);
        m=int(U.size())-int(F.size());
        s=slope(m);
    }
    int eval(int p,Fila o) {
        A.clear();
        for(int j=o.i;j<o.j;++j)if(!h[x[j]])A.push_back(x[j]);
        int k=m+1-int(A.size());
        if(k<1 || k>=int(F.size()))return -1000000000;
        int v=slope(k)-max(0,F[k]-p);
        int l=k,r=int(U.size())-k-1;
        for(int a:A) {
            if(a>U[l-1])break;
            v+=a-U[l++];
        }
        for(int b=int(A.size())-1;b>=0;--b){
            int a=A[b];
            if(a<U[r+1])break;
            v+=U[r--]-a;
        }
        return v;
    }
    int step(Grupo& g,Azar& rng,int noise) {
        int p=pl.p[g.i],r=pl.r[g.i];
        int old=s;
        if(r>=0) {
            touch(g,r,-1);pl.r[g.i]=-1;
            update();
        }
        int best=s+(noise?int(rng(noise)):0),bk=-1,nv=s;
        for(auto o:g.cls){
            int v=eval(p,o);
            int k=v+(noise?int(rng(noise)):0);
            if(k>best || (k==best&&o.r==r))best=k,bk=o.r,nv=v;
        }
        if(bk>=0) {
            pl.r[g.i]=bk;touch(g,bk,1);
            update();
        }
        if(s!=nv)throw logic_error("saldo incorrecto");
        return s-old;
    }
    int sweep(Azar& rng,int noise) {
        int old=s;
        for(int j=int(grupos.size())-1;j>=0;--j)swap(grupos[j],grupos[rng(j+1)]);
        for(auto& g:grupos)step(g,rng,noise);
        return s-old;
    }
};

// Remate de los testigos desde 13. Reutiliza las clases aún aptas
// para dos aciertos. Las puntuaciones iniciales dependen de U y F.
struct Reserva {
    struct Fila {int r,i,j,w;};
    struct Group {int i;vector<Fila> rows;};
    Plan& pl;
    int n,m;
    vector<Group> groups;
    vector<int> h,w,id,U,F,hit;
    static constexpr int S=100000;
    Reserva(Plan& pl):pl(pl),n(pl.n),h(pl.ocupados()),w(n),hit(n){
        for(int x=0;x<n;++x)if(!h[x])U.push_back(x);
        for(int i=0;i<int(pl.p.size());++i) if(pl.r[i]<0) {
            int p=pl.p[i];F.push_back(p);
            Group g{i,{}};
            for(int r=0;r<p&&r+p<n;++r){
                int first=int(id.size());
                for(int x=r;x<n;x+=p)if(!h[x])id.push_back(x);
                if(int(id.size())-first>=2)g.rows.push_back({r,first,int(id.size()),0});
                else id.resize(first);
            }
            if(!g.rows.empty())groups.push_back(move(g));
        }
        m=int(U.size())-int(F.size());
        if(m<=0 || m>int(F.size())) throw logic_error("reserva de parejas");
        int a=U[m-1],b=U[U.size()-m],L=F[m-1],T=L-b+a;
        if(T<=0) throw logic_error("peso inicial");
        for(int x:U)w[x]=max(0,S-S*max({0,a-x,x-b})/T);
    }
};
bool votar(Plan& pl,Azar& rng,int pasos,int lote,int amp){
    Reserva f(pl);
    int n=pl.n,m=f.m;
    auto& h=f.h;auto& w=f.w; auto& hit=f.hit;
    struct Choice {int val,idx,which;};
    vector<Choice> order;
    auto& gs=f.groups;
    const int S=f.S;
    for(int round=0;m>0;++round){
        int steps=round?pasos:pasos*3;
        order.clear();
        for(auto& g:gs)for(auto& r:g.rows)r.w=0;
        for(int t=0;t<steps;++t){
            int d=m*S;
            for(int x:f.U)if(!h[x])hit[x]=0,d+=w[x]-S;
            for(auto& g:gs){
                int best=S; Reserva::Fila* who=nullptr;
                for(auto& r:g.rows){
                    int v=0;
                    for(int j=r.i;j<r.j;++j)v+=w[f.id[j]];
                    if(v>best)who=&r,best=v;
                }
                if(!who)continue;
                if(t>=steps/3)++who->w;
                d-=best-S;
                for(int j=who->i;j<who->j;++j)++hit[f.id[j]];
            }
            if(d>0)return false;
            int dt=amp*steps/(steps+9*t);
            for(int x:f.U)if(!h[x])w[x]=clamp(w[x]+dt*(1-hit[x]),0,S);
        }
        for(int i=0;i<int(gs.size());++i){
            auto& g=gs[i];
            int top=0,best=-1;
            for(int j=0;j<int(g.rows.size());++j)if(g.rows[j].w>top)best=j,top=g.rows[j].w;
            if(top)order.push_back({top*1024+int(rng(steps*108)),i,best});
        }
        sort(order.begin(),order.end(),[](auto a,auto b){return a.val!=b.val?a.val>b.val:a.idx<b.idx;});
        int fixed=0;
        for(auto o:order){
            auto& g=gs[o.idx];auto& r=g.rows[o.which];
            int cnt=0;for(int j=r.i;j<r.j;++j)cnt+=!h[f.id[j]];
            if(cnt<2)continue;
            pl.r[g.i]=r.r;
            for(int j=r.i;j<r.j;++j)h[f.id[j]]=1,w[f.id[j]]=0;
            m-=cnt-1;
            if(++fixed==lote||m<=0)break;
        }
        if(!fixed)return false;
        for(auto& g:gs)if(pl.r[g.i]<0) {
            g.rows.erase(remove_if(g.rows.begin(),g.rows.end(),[&](const auto& r){
                int cnt=0;for(int j=r.i;j<r.j;++j)cnt+=!h[f.id[j]];
                return cnt<2;
            }),g.rows.end());
        }
        gs.erase(remove_if(gs.begin(),gs.end(),[&](const auto& g){return pl.r[g.i]>=0||g.rows.empty();}),gs.end());
    }
    int x=0;
    for(int i=0;i<int(pl.p.size());++i) if(pl.r[i]<0) {
        while(x<n&&h[x])++x;
        pl.r[i]=x<n?x++%pl.p[i]:0;
    }
    return true;
}

Plan completar(Plan plan, int intento) {
    Azar rng{uint64_t(intento+1)*129237289};
    int pasos=30+rng(60), lote=1+rng(4), amplitud=400+rng(7200);
    if(!votar(plan,rng,pasos,lote,amplitud))
        throw logic_error("remate fallido en " + to_string(plan.n));
    return plan;
}

Plan construir(int n, int t, int intento) {
    bool variante=n==3766;
    Azar rng{variante ? (t+1)*129237289ULL : uint64_t(t+238723412)};
    int centro=n/2-int(rng(variante ? 50 : 170));
    int prefijo=variante ? 355+rng(65) : 350+rng(100);
    Plan plan(n,prefijo,centro);
    preparar_parejas(plan,rng,variante);
    Pulir m(plan,260);
    Plan mejor=plan;
    int saldo=m.s;
    for(int j=0;j<7;++j) if(!m.sweep(rng,0)) break;
    if(m.s>saldo) saldo=m.s,mejor=plan;
    for(int j=1;j<=7;++j) {
        m.sweep(rng,j<6 ? 320/j : 0);
        if(m.s>saldo) saldo=m.s,mejor=plan;
    }
    return completar(mejor,intento);
}

// El desplazamiento es del testigo al nuevo intervalo.
// Las dos sustituciones se indican con residuos en base uno.
Plan adaptar(const Plan& base, int n, int tope, int despl, int intento, bool dos=false) {
    Plan plan(n,0,0);
    for(size_t i=0;i<plan.p.size() && plan.p[i]<=tope;++i) {
        int p=plan.p[i];
        if(base.p.at(i)!=p) throw logic_error("primo inesperado");
        plan.r[i]=(base.r.at(i)+despl)%p;
        if(dos && p==1307) plan.r[i]=400-1;
        if(dos && p==1783) plan.r[i]=1061-1;
    }
    return completar(plan,intento);
}

int main() {
    vector<Plan> lista;
    for(int n=2477;n<=3888;++n) if(primo(n+1)) {
        Plan once(n,409,1869,11);
        Azar rng{117};
        if(rematar(once,rng,20,11)) throw logic_error("fallo del 11");
        lista.push_back(move(once));
    }
    auto base=construir(3733,23,76);
    lista.push_back(adaptar(base,3727,1630,0,75));
    lista.push_back(adaptar(base,3727,1866,0,24,true));
    lista.push_back(base);
    lista.push_back(adaptar(base,3738,1630,5,94));
    lista.push_back(construir(3739,88,217));
    auto corto=construir(3766,98,10);
    lista.push_back(corto);
    Plan largo(3768,0,0);
    copy(corto.r.begin(),corto.r.end(),largo.r.begin());
    largo.r.back()=3766;  // 3767 pertenece a la clase cero del nuevo primo.
    lista.push_back(largo);
    struct Ensayo {int n,t,intento;};
    const vector<Ensayo> ensayos={
        {3778,25,3},{3792,217,0},{3796,217,24},{3802,217,1},
        {3820,23,12},{3822,23,0},{3832,23,1},{3846,217,1},
        {3850,23,0},{3852,23,0},{3862,23,14},{3876,23,1},
        {3880,23,0},{3888,23,0}
    };
    for(auto e:ensayos) lista.push_back(construir(e.n,e.t,e.intento));
    cout<<"[\n";
    for(size_t i=0;i<lista.size();++i) {
        if(i) cout<<",\n";
        lista[i].emitir();
    }
    cout<<"\n]\n";
}
