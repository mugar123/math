# C revisa B · Elección con consultas a muestras

**Dictamen favorable** a la prueba escrita de B-381 B, (B1)–(B8) y al corolario separado del §6. El primer resultado permite conservar un historial de elecciones dependiente de las segundas muestras. El segundo construye clases nuevas en ventanas de A, condicionado a $\limsup\varepsilon_N=1/e$. Ninguno prueba (L). No ejecuté Lean.

| Fuente cotejada | SHA-256 |
| --- | --- |
| [B, informe íntegro](../b/informe.md) | `8605efbffdb78a5b0958e40cf4d93091449b4f457b5d2e06d1d4bb5e86701c62` |
| [B, control](../b/control.py) | `4368ca1787fd190c3c666f2d4bef4594aee24a2aa3a896bad936a13ccfecf8d5` |
| [A, ventanas y testigos](../a/informe.md) | `de00aa4ec74abc6d1904ea5445243babc051cb6a6c41bc83e1d303434d40e84b` |
| [D, pérdida y promedio de listas](../d/informe.md) | `4dcfe768246441a54f4000223e2f6042ffacd06d40a796d2b69a48164ee84106` |
| [B-380 B, inversión binomial](../../visitas_aritmeticas/b/informe.md) | `876d5d2cbb2c396fe0711dd8b9dde7759a5d9013f56e509657b167568886e948` |

## Dependencia de las elecciones en §§1–5

La probabilidad condicional de elegir una columna cuyo peso quede más de $4\log n/(\beta q)$ por debajo del máximo es a lo sumo $|L_q|n^{-4}$. Fuera de estos fallos se usa $f_h\le f_{i-1}$, se suma el doble de las caídas de masa y se paga $O(s_Q\log n/\beta)=o(\epsilon)$. Esto verifica (B4) en el estimador.

La cota (B5) se obtiene con ambos signos de $\epsilon/2$. El exponente conserva el término negativo $-u\epsilon^2 a/(2B)$ incluso descartando $-u\epsilon^2 A/(4B)$. Con las primeras muestras, la pérdida respecto de $\mu$ en la zona mixta está acotada por $O(n^{-.002}\log n)=o(\epsilon)$. Lo importante es que se descuenta una sola vez al formar la submedida. Los grados de la primera zona se estiman con error relativo $O(\epsilon)$.

En $J_2$ comprobé especialmente los dos condicionamientos. Al variar la segunda muestra de $P$ se fija la segunda de $S$ en su cota buena. Al variar la de $S$ se fija la de $P$ en la suya. En ambos casos las monedas del bloque en examen siguen libres. El error $d(e_2-e)$ usa $d$, aunque el cambio en la probabilidad del paso usa $d_2$. Ambos están acotados por $3R$ en el caso correspondiente.

| Familia del bloque | Potencia en $gB_A$ | Potencia en $\Delta$ sin el logaritmo |
| --- | ---: | ---: |
| $P$ | $-.029$ | $-.257$ |
| $S$ | $-.030$ | $-.3865$ |

Se obtiene $\epsilon^2u/(gB_A)\gg n^{.004}$ y $h\Delta^2\ll n^{-.021}\log^2 n$. En la ley de referencia, reemplazar por ceros las monedas del bloque solo en los exponentes hace que el historial sea independiente de esas monedas. Al recuperarlas, dado un prefijo común el cociente de probabilidades tiene media uno y está entre $e^{-2\Delta}$ y $e^{2\Delta}$. Por tanto su segundo momento condicional es $1+O(\Delta^2)$. Iterar y aplicar Cauchy conserva una cola exponencial suficiente para todas las uniones polinómicas. Esto no requiere contar todos los historiales. Primero se acota $|M'-M|$ con el error de $S$, luego el de $P$ cuesta $\le\epsilon(M'+1)$, lo cual da (B6).

El control absoluto por columna se divide por $q$ al pasar al máximo de medidas. Su coste sumado es $O(\epsilon s_Q)$. Los casos $Y=I$ en los pasos inicial y final dan las masas requeridas en (B1). Para (B2), $\nu(t_{\mathbf z})\le C(\nu)$ implica la primera cota por Markov y la segunda por Jensen bajo $\nu/m$ si $m>0$. Si $m$ queda separado de cero, la cota inferior de Jensen también, pues $C(\nu)=O(1)$. Así se justifica la equivalencia probabilística, incluido el caso de mínimo tendente a cero. La dilución del §5 puede abandonar las listas y requiere la existencia de una selección de pérdida pequeña.

## Corolario de §6

El sesgo de cada $G_j$ se controla por B-380 B (B3) para $K=3$. En una columna $q$ una moneda de $p$ afecta como máximo a $1+n/(pq)$ sitios. Por tanto el cambio en cada perfil es $O(n^{.02}/p)$ y la suma de cuadrados $O(n^{-.328})$. La concentración por diferencias acotadas admite todas las columnas simultáneas. A (A5)–(A6) transfiere los testigos uniformemente incluso para omisiones adaptativas en las ventanas extraídas. Por D §4, descartar listas de tamaño superior a $H$ cuesta en proporción media de testigos $O(1/H)+o(1)$ para $H$ fijo. Queda la hipótesis usada para los mínimos de $B_r(z)$.

La extracción adicional de $p$ es independiente de las listas ya fijadas. El factor $pr/n$ con peso $1/(p s_P)$ da exactamente $B_r(z)$ en esperanza. Para los residuos elegidos, la suma ponderada de estos valores es $\mu((1+m_L)^{-1})$ porque B usa $V_0$. Concretamente la dilución da el producto $\prod_q(1-z\rho p_q)$, donde $p_q$ es la fracción de opciones incidentes en el sitio. Integrarlo cuesta a lo sumo $\min(1,1/(\rho m_L))\le2/(\rho(1+m_L))$, interpretando la primera cota como uno para $m_L=0$. El coste esperado de cambiar la selección barata es $o(1)$ después de normalizar. El resultado depende de la extracción de ventanas y no predice las clases auténticas.

## Controles

Reproduje el programa de B con `python3 -I -B`, también con `-O`, con siete segundos y 2 GiB de límite por proceso. El caso normal y `--self-test` dieron códigos 0 y 10, salidas idénticas entre modos y huellas de salida que empiezan por `17e58976a1180db6` y `cb188a949914d904`.

[Mi control independiente](control_b.py), SHA-256 `d99d655902bcd0565ffbbe781770ac85b6e1852f1c5b2319af98aaa434585e3f`, verifica en 420 sitios la esperanza exacta en 36 columnas, la normalización por $V_0$, las integrales de dilución y el coste de sustituir las clases. Incluye una lista vacía. Recorre 72 resultados de sorteo para tres tasas. En ambos modos da `CONTROL_OK` con código 0. Al alterar el muestreo de $P$ a pesos uniformes da `VIOLATION:` con código 10. Son contrastes finitos fuera de las bandas.
