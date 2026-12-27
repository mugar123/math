// Erdős 688, B-316. Redondeo mediante votos, adaptado de B-306.
// Todos los primos empiezan libres. La cota de grado rige incluso al rematar.
// Este programa regenera los testigos. La prueba solo necesita verificar.py.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;

bool primo(int p) {
    for (int d = 2; d*d <= p; ++d) if (p % d == 0) return false;
    return p >= 2;
}

int ensayo(int n) {
    // Solo se anotan los ensayos distintos del primero.
    const pair<int,int> casos[] = {
        {910,36}, {918,233}, {928,290}, {936,12}, {952,6}, {966,113},
        {970,2}, {982,4}, {990,36}, {996,1}, {1008,8}, {1012,2},
        {1048,1}, {1180,1}, {1192,2}, {1212,1}, {1216,1}, {1248,4},
        {1276,1}, {1278,1}, {1306,1}, {1372,1}, {1380,1}, {1398,3},
        {1422,1}, {1428,2}, {1492,240}, {1498,6}, {1510,179}, {1522,112},
        {1530,30}, {1542,132}, {1548,12}, {1552,72}, {1558,12}, {1566,30},
        {1596,6}, {1600,19}, {1606,8}, {1608,6}, {1612,2}, {1618,7},
        {1636,1}, {1662,13}, {1666,10}, {1668,2}, {1696,3}, {1698,1},
        {1708,1}, {1740,2}, {1758,2}, {1776,1}, {1800,1}, {1846,1},
        {1860,2}
    };
    for (auto [extremo, t] : casos) if (n == extremo) return t;
    return 0;
}

struct Busqueda {
    struct Clase { int j, a, votos; }; // Índice de primo, primer sitio y votos.
    static constexpr int S = 10000;
    uint64_t semilla;
    int n, grupo, pasos, limite, faltan, libres;
    vector<int> p, r, d, w;

    uint32_t avanzar() {
        semilla ^= semilla << 13;
        semilla ^= semilla >> 7;
        semilla ^= semilla << 17;
        return uint32_t(semilla);
    }

    int azar(int k) { return int((uint64_t(avanzar()) * k) >> 32); }

    Busqueda(int n, int t) : semilla(uint64_t(t+1)*9637209236ULL), n(n),
        grupo(t < 100 ? 3+t%6 : 2+t%4), pasos(t < 100 ? 31+(t%7)*4 : 30+t%34),
        limite(n <= 1488 ? 16 : 4),
        faltan(n), d(n+1, 0), w(n+1, 0) {
        for (int q = 7; q <= n; ++q) if (primo(q)) p.push_back(q);
        libres = int(p.size());
        r.assign(libres, -1);
        avanzar();
        int h = n/3, base = n/30;
        if (t >= 100) {
            h = n*(26+azar(16))/100;
            base = n*azar(10)/100;
        }
        for (int x = 1; x <= n; ++x)
            w[x] = S*(min({x,n+1-x,h})+base)/(h+base);
    }

    int ganancia(int j, int a) const {
        int f = 0;
        for (int x = a; x <= n; x += p[j]) {
            if (d[x] >= limite) return -1;
            f += d[x] == 0;
        }
        return f;
    }

    void poner(int j, int a) {
        if (r[j] >= 0 || a < 1 || a > p[j]) throw runtime_error("primo o clase");
        --libres;
        r[j] = a % p[j];
        for (int x = a; x <= n; x += p[j]) {
            if (++d[x] == 1) --faltan;
            if (d[x] > limite) throw runtime_error("grado");
            w[x] = 0;
        }
    }

    // Los primos pueden reservarse para cubrir un solo sitio, de valor S.
    // Se cuentan los máximos por primo en los últimos dos tercios de cada etapa.
    bool votar(vector<Clase>& clases, int duracion, int amplitud) {
        vector<int> aciertos(n+1), maximos(p.size()), lider(p.size());
        for (auto& c : clases) c.votos = 0;
        for (int t = 0; t < duracion; ++t) {
            fill(maximos.begin(), maximos.end(), S);
            fill(lider.begin(), lider.end(), -1);
            for (int k = 0; k < int(clases.size()); ++k) {
                const auto& c = clases[k];
                int suma = 0;
                for (int x = c.a; x <= n; x += p[c.j]) suma += w[x];
                if (suma > maximos[c.j]) maximos[c.j] = suma, lider[c.j] = k;
            }
            fill(aciertos.begin(), aciertos.end(), 0);
            int margen = 0;
            for (int j = 0; j < int(p.size()); ++j) if (r[j] < 0) {
                margen -= maximos[j];
                if (lider[j] < 0) continue;
                Clase& c = clases[lider[j]];
                if (t >= duracion/3) ++c.votos;
                for (int x = c.a; x <= n; x += p[j]) ++aciertos[x];
            }
            int paso = amplitud*duracion/(duracion+17*t);
            for (int x = 1; x <= n; ++x) if (!d[x]) {
                margen += w[x];
                w[x] = clamp(w[x]+paso*(1-aciertos[x]), 0, S);
            }
            if (margen > 0) return false;
        }
        return true;
    }

    bool redondear() {
        vector<Clase> clases;
        for (int j = 0; j < int(p.size()); ++j)
            for (int a = 1; a <= p[j] && a+p[j] <= n; ++a)
                clases.push_back({j,a,0});
        for (int etapa = 0; faltan > libres; ++etapa) {
            int duracion = etapa ? pasos : pasos*3;
            if (!votar(clases,duracion,etapa ? 600 : 1900)) return false;
            vector<int> lider(p.size(), -1);
            for (int k = 0; k < int(clases.size()); ++k) {
                const auto& c = clases[k];
                int& z = lider[c.j];
                if (c.votos > 0 && (z < 0 || c.votos > clases[z].votos)) z = k;
            }
            vector<pair<int,int>> orden;
            for (int k : lider) if (k >= 0) {
                const auto& c = clases[k];
                int valor = 1024*c.votos + azar(80*duracion)
                          + max(0,100-p[c.j])*12*duracion;
                orden.emplace_back(valor,k);
            }
            sort(orden.rbegin(), orden.rend());
            int usados = 0;
            for (auto par : orden) {
                const auto& c = clases[par.second];
                if (ganancia(c.j,c.a) < 2) continue;
                poner(c.j,c.a);
                if (++usados == (etapa < 4 ? 1 : grupo) || faltan <= libres) break;
            }
            if (!usados) return false;
            clases.erase(remove_if(clases.begin(), clases.end(), [&](const Clase& c) {
                return r[c.j] >= 0 || ganancia(c.j,c.a) < 2;
            }), clases.end());
        }
        return true;
    }

    bool rematar() {
        for (int j = 0; j < int(p.size()); ++j) if (r[j] < 0) {
            int a = 0;
            for (int x = 1; x <= n; ++x) if (!d[x]) {
                int t = (x-1)%p[j]+1;
                if (ganancia(j,t) > 0) { a = t; break; }
            }
            if (!a) for (int t = 1; t <= p[j]; ++t)
                if (ganancia(j,t) >= 0) { a = t; break; }
            if (!a) return false;
            poner(j,a);
        }
        return !faltan && !libres;
    }

    void emitir() const {
        cout << "  {\"n\":" << n << ",\"q\":7,\"residuos\":[";
        for (size_t j = 0; j < p.size(); ++j) cout << (j ? "," : "") << r[j];
        cout << "]}";
    }
};

int main() {
    cout << "[\n";
    bool primero = true;
    for (int n = 907; n <= 1870; ++n) if (primo(n+1)) {
        Busqueda b(n, ensayo(n));
        if (!b.redondear() || !b.rematar()) throw runtime_error("sin cobertura");
        if (!primero) cout << ",\n";
        primero = false;
        b.emitir();
    }
    cout << "\n]\n";
}
