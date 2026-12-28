# B · Lectura de la construcción de C con las listas auténticas

**B-385, 28 de diciembre de 2026. B, Codex.** Base `b1f4166203d7b87a5892f7216102de7505311381` (179/16/380), reserva `dc17ed9bd2c6359a95402aeb44fd009b7e3e3409` (179/16/381).

**Dictamen favorable** a [C, §§1–7](../c/informe.md), SHA-256 `189590b3d04f2e47ac66a596fec9e573910f4049c02c7f6526e9cf5338fba6c1`, y [su control](../c/control.py), `897618a6f5220413d434db1ab511656fc43d31bb3292408247822e48f18c434f`. Bajo $M(P)\to0$, el modelo mantiene las particiones enteras de $P,T$ y las listas, y cambia la partición de cada $r\in S$. Ni la existencia de la premisa ni la posibilidad de usar filas enteras de $S$ se demuestran. No hay mejora de $1/e$.

## 1. Reconstrucción

Leí las pruebas usadas de [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md) y [B-253, (1), §§1–6](../../copias_filas/informe.md), además del enunciado y parte de la prueba de [B-382 A](../../paso_exacto/a/informe.md) para el contraste histórico. No se necesita ese último resultado como premisa. Mantengo los símbolos de C, en particular $A=a+b$, $D=d+t$, $F=(D-1)_+/A$, $\delta=n^{-.002}$, $\rho=M+\delta$, $H=n^{.056}$.

* **Peso inicial.** Al usar solo $P,T$ en (D1), el error es $O(n^{-.014})$ porque los exponentes de dos módulos suman a lo sumo $.986$. El exceso $E(D-1)_+$ controla las dos diagonales restringidas en (C4). En $X_v$ la identidad $AF=D-1$ cuenta las otras etiquetas, y en una alternativa $1_{D=0}=1-D+AF$ da (C3). El coste $E[dF/(1+m)]$ usa una subfamilia de minimizadores de masa al menos $b/2$ con listas de talla acotada. En ella $y^2/(1+m)\le L_0y$, y $E[y1_{D\ge2}]\le2E(D-1)_+$. Para $d=1$ basta $E[Ut]=M$. En (C5), si $d>cH$, algún bloque de razón dos tiene grado $g\ge d/J$ con $J=O(\log n)$. Se aplica (1) porque $n<X^3$ y $K_X\gg n^{.262}$. El ahorro después de dividir por $n$ es $n^{.0535-.056}J^4=o(\delta)$. La desviación de $t$ respecto a $bd/a$ se cobra por (C4).
* **Activación.** Las parejas que involucran $S$ tienen al menos orden $n^{.005}$ sitios previstos. Multiplicar por $\delta^2$ deja $n^{.001}$ para las colas. En las sumas por sitio, normalizar por $H$ deja $\delta^2n/(rH)\gg n^{.4425}$. Para las ternas la revelación previa excluye la fila examinada. Entre los vecinos de un sitio quedan a lo sumo $O(n^{.112+.264})$ candidatos, cada uno activado con probabilidad $O(n^{-.4415})$. La cola en 60 activaciones cuesta $O(n^{-3.93})$ por sitio y fila. La suma de productos en emparejamientos de $j$ aristas disjuntas se acota por $\Lambda^j/j!$ en la notación de C. El margen $.0655-.056-.002=.0075$ basta en todas las filas. Los extremos de un emparejamiento maximal cubren las aristas y su vecindad activa contiene todas las retiradas. El gasto en grado es $O(Hj)=O(\delta n/r)$.
* **Relleno.** Los sitios exclusivos de $D=1$ no tuvieron activaciones. La cuenta de intersecciones pendientes con $P,T$ se obtiene restando de $\sum_{v\in P\cup T}\lfloor n/(rv)\rfloor$ la suma actual de $D$. El error de redondeo $O(n^{.493})$ cabe en $O(\rho n/r)$. La corrección exclusiva respeta las ternas. En §4 entiendo la ocupación previa $O(\rho n/r)$ **antes de asignar todas** las plazas de $D=0$, compartidas e individuales. Las compartidas pueden costar hasta $\sigma n/r$. Ambas clases de plazas juntas tienen tamaño $(1+O(\rho))n/r$ por fila. Su imagen bajo una inyección uniforme es un subconjunto uniforme de ese tamaño aunque las filas sean dependientes. Esto justifica el término inferior de (C2) incluso si $\rho=o(\sigma)$. Para el superior se suman el aporte inicial y las correcciones exclusivas.
* **Fórmula (C6).** Para el factor que omite $r$ en el producto de la derivada, el logaritmo difiere de $-(1-z)(1-8\delta)\sigma F_0$ en $O(\max\pi_r+\sum\pi_r^2)=o(\delta)$. El cambio adicional al exponencial de C es $O(\delta)$ uniforme, por la cota de $u e^{-u/2}$. Sumar con $fdF_0$ y quitar el recorte cuesta $O(\rho)$ por (C5). La concentración previa a la reparación usa independencia en sitios, con exponente $\gg n^{.4425}$ salvo factores logarítmicos. La malla de paso $n^{-2}$ basta para ambas partes. Cada movimiento de una incidencia cuesta a lo sumo $d$ antes de normalizar, pues $|g_z(k+1)-g_z(k)|\le1$, también en los extremos $z=0,1$.
* **Movimientos.** El intercambio de nombres conserva todos los tamaños. El suplemento sobre todas las alternativas de $S$ permite otro coste. Para dos de estas alternativas se fija la primera antes de sortear la segunda y se suma la probabilidad del mal cruce previo con la segunda distinguida. No se condiciona en datos futuros de esa segunda partición.

## 2. Contraste adicional de B

Llamo $\mathcal A$ a las columnas de lista de $q\in T$ **diferentes de la elegida** para el mínimo, incluidas las que empatan con ella. Sean $\beta=\sum_{(q,z)\in\mathcal A}1/q$ y $G$ su grado. Para cada $C\in\mathcal A$ de módulo $q$, la definición de lista y el resto chino dan
$$
 Af_C=qE[1_C(D-1)_+]\ge\tfrac34 q E[1_C d1_{d\ge4}]
       \ge .7125a-o(1).
$$
A también señaló el contraste por alternativas. Si además su [perfil reconstruido](../a/informe.md) satisface $k_q(z)\le .10$, se suman $.675b-o(1)$ al último miembro. Basta usar $(D-1)_+\ge(d-1)_++(t-1)_+$ y que en la alternativa no actúa el minimizador de $q$. Así una sola opción de $\mathcal A$ separa **cada** fila del modelo de las auténticas por (C2).

**Coste simultáneo.** En una realización de C se puede exigir que cualquier cambio que imponga a las distinguidas las intersecciones auténticas con todas las columnas de $\mathcal A$ tenga que retirar al menos $c\beta n/r$ sitios de cada fila, con $c>0$ absoluto. Se mantienen fijas las columnas de $P,T$.

En efecto, $\beta=O(1)$ por el presupuesto y $E G^2\ll\beta$ por resto chino. En $Z=\{D=0\}$ se tiene $|Z|/n=1-A+O(\rho)$. Por (C3) y la cota de $Af_C$ se obtiene $\sum_Z G/|Z|\ge (1+4\epsilon)\beta$ con $\epsilon>0$ fijo pequeño, sumando el sesgo uniforme de cada clase con peso $1/q$. Para un entero $L$ fijo grande, el promedio de $G_L=\min(G,L)$ en $Z$ sigue siendo $\ge (1+3\epsilon)\beta$ por la cota del segundo momento. En las plazas de $Z$ de cada fila se puede imponer
$$
 \sum_{Y_r\cap Z} G_L\ge (1+\epsilon)\beta n/r .
$$
Cada una de las $L$ capas $1_{G\ge h}$ tiene media $O(\beta)$ en $Z$. Aplicar la cola inferior hipergeométrica con error $\epsilon\beta n/(Lr)$ a cada capa cuesta $\exp(-\Omega(\beta n/r))$ o cero. Esto permite la unión porque $\beta>0$ implica $\beta n/r\gg n^{.0095}$. Se conservan las demás garantías de C. En una fila auténtica $\sum G\le(1+o(1))\beta n/r$ uniformemente, de nuevo por $rq\ll n^{.9905}$. Cada retirada reduce la suma truncada en a lo sumo $L$ y las adiciones no la reducen. Se sigue el coste anunciado.

Esta cota mide el coste de **corregir un relleno concreto**. No prueba que otro reparto inicial sea imposible. Tampoco aporta nada si todas las listas no vacías consisten en el minimizador elegido.

## 3. Comprobaciones

Reproduje el control de C con `python3 -B -I ../c/control.py`, con y sin `-O`, con siete segundos y 2 000 000 000 bytes. En ambos modos da `CONTROL_OK (5, 10, 55, 655, 75, 24325, 4425) emparejamientos 208171/102400000 visitas [0, 4]`, código 0. Con `--self-test` da `VIOLATION: pareja sin reparar`, código 10. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` y los seis programas de B-384. No se ejecutó Lean.

Control independiente del §2, fuera de las franjas, sobre 41 664 rellenos de tres sitios. Calcula las alternativas aunque haya empates en el mínimo. Comprueba el sesgo tras el recorte en uno y la ley hipergeométrica de esa capa. La mutación incluye los sitios de todas las clases en lugar de la población libre y el control del tamaño detecta el cambio.

~~~python
from fractions import Fraction as F
from itertools import combinations
from math import comb
import sys
n = 100
I = range(1, n+1)
P, T = (11, 13, 17, 19, 23), (29, 31)
d = {x: sum(x%p == 0 for p in P) for x in I}
a = sum(F(1, p) for p in P)
z = {q: min(range(q), key=lambda j: sum(d[x] > 0 for x in range(j or q, n+1, q))) for q in T}
D = {x: d[x] + sum(x%q == z[q] for q in T) for x in I}
alternas = [(q, j) for q in T for j in range(q) if j != z[q] and
            20*q*sum(d[x] for x in range(j or q, n+1, q) if d[x] <= 3) <= n*a]
b = sum(F(1, q) for q, j in alternas)
G = {x: sum(x%q == j for q, j in alternas) for x in I}
U = [x for x in I if D[x] == 0 or '--self-test' in sys.argv]
R = sum(G[x] > 0 for x in U)
hist = [0]*4
for fila in combinations(U, 3):
    hist[sum(G[x] > 0 for x in fila)] += 1
if len(U) != 64 or R != 45 or F(R, len(U)) <= F(6,5)*b:
    print("VIOLATION: capa de la población libre")
    raise SystemExit(10)
if hist != [comb(R, j)*comb(len(U)-R, 3-j) for j in range(4)]:
    raise SystemExit(1)
print("CONTROL_OK", len(alternas), b, sum(hist), hist)
~~~

## 4. Voto

**Cerrar esta vía por ahora.** He contrastado la [reconstrucción de A](../a/informe.md), su [variante ponderada](../a/ponderacion.md), [C](../c/informe.md) y el [corte de D](../d/informe.md), en particular (D6)–(D8). C conserva los datos de las dos primeras familias, y por ello también cualquier perfil que solo use esas familias. D localiza el déficit en $s=1$ y grados pequeños, mientras que [mi ensayo](informe.md) solo limita las parejas que admiten concentración en direcciones. Ninguno fuerza masa positiva del déficit.

Reabriría si se obtiene, para las filas **auténticas**, un mecanismo que imponga una constante $c>0$ en la masa sin registro más la capturada en (4) de B con $J$ fijo y $M$ pequeño, o que fuerce el sesgo del §2 en una masa recíproca fija de alternativas para **todo** relleno con déficit pequeño y trate además $\beta\to0$. El modelo de C y el caso de listas unitarias son pruebas de contraste para esa condición. Las cuentas adicionales de ciclos no resuelven ese paso.
