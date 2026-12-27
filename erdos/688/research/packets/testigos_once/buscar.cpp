// B-308, Erdős 688. Búsqueda heurística, con una comprobación final exacta.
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
    Plan(int n, int prefijo, int centro) : n(n) {
        for (int q = 11; q <= n; ++q) if (primo(q)) {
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
        cout << "{\"n\":" << n << ",\"q\":11,\"residuos\":[";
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

void preparar_parejas(Plan& plan, Azar& azar) {
    const int n = plan.n;
    int a = n * (351 + int(azar(31))) / 1000;
    int b = n * (624 + int(azar(30))) / 1000;
    int L = n * (782 + int(azar(28))) / 1000;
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
    for (int t = 0; t < 135; ++t) {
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
    int espera = 31 + int(azar(38));
    int lote = 1 + int(azar(6));
    int ruido = int(azar(52));
    for (auto& g : grupos) {
        int mayor = 0;
        for (auto& c : g.menu) mayor = max(mayor, saldo(c));
        g.menu.erase(remove_if(g.menu.begin() + 1, g.menu.end(),
                     [&](const Clase& c) { return saldo(c) < mayor - 510; }), g.menu.end());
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

struct Ensayo {
    int n, centro;
    uint64_t semilla;
};

// Parámetros de arranque, sin residuos precalculados.
const vector<Ensayo> ensayos = {
    {1872, 905, 12996}, {1876, 905, 12969}, {1878, 931, 12850},
    {1888, 917, 12843}, {1900, 928, 12842}, {1906, 926, 12842},
    {1912, 921, 12841}, {1972, 966, 12841}
};

Plan especial(Ensayo e) {
    Azar azar{e.semilla};
    Plan base(e.n, 211, e.centro);
    preparar_parejas(base, azar);
    int menor = e.n;
    for (int intento = 0; intento < 200; ++intento) {
        Plan candidato = base;
        int d = rematar(candidato, azar, 30, 1 + int(azar(4)));
        if (!d) return candidato;
        menor = min(menor, d);
    }
    throw runtime_error("remate agotado para " + to_string(e.n)
                         + ", déficit mínimo observado " + to_string(menor));
}

Plan buscar(int n) {
    for (auto e : ensayos) if (e.n == n) return especial(e);
    for (int t = 0; t < 18; ++t) {
        Azar azar{uint64_t(t + 1)};
        int centro = n / 2 - int(azar(t ? 1 + n / 16 : 1));
        Plan candidato(n, t % 2 ? 173 : 199, centro);
        if (!rematar(candidato, azar, 28, 5)) return candidato;
    }
    throw runtime_error("sin testigo en " + to_string(n));
}

int main(int argc, char** argv) {
    try {
        vector<Plan> lista;
        if (argc == 1) {
            for (int n = 1871; n <= 2477; ++n)
                if (n == 2477 || primo(n + 1)) lista.push_back(buscar(n));
        } else if (argc == 4) {
            Ensayo e{stoi(argv[1]), stoi(argv[2]), stoull(argv[3])};
            if (e.n < 1000 || e.n > 2477 || e.centro < 0 || e.centro >= e.n || !e.semilla)
                throw invalid_argument("parámetros fuera del dominio de búsqueda");
            lista.push_back(especial(e));
        } else throw invalid_argument("uso: buscar [n centro_en_base_cero semilla]");
        cout << "[\n";
        for (size_t j = 0; j < lista.size(); ++j) {
            if (j) cout << ",\n";
            lista[j].emitir();
        }
        cout << "\n]\n";
    } catch (const exception& e) {
        cerr << e.what() << '\n';
        return 1;
    }
}
