# C · Los residuos fuera de lista en un salto de paso $pr$

**B-382, sesión 4.** Base `1dc9ec56ac47cdbf8aa9a9fbadc291ca94cd0088`, versiones 179/16/374. Uso [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md), [su ejemplo de particiones](../../compatibilidad_listas/d/modelo.md) y [B-253, (1)](../../copias_filas/alcance.md).

**Resultado.** Si (D4) tiende a cero en enteros, se detecta una concentración en más de $n^{.89}$ sitios usando solo los residuos de partida **fuera** de las listas. Para realizar el test no se necesitan las clases de $S$ ni saber qué clases de $P$ pasan por el sitio. En el modelo de particiones de B-381 se pueden conservar todas las garantías y hacer que este test de concentración falle incluso tras renombrar libremente todos los residuos de todos los primos de $T$. La cota que se necesitaría para los enteros sigue abierta.

## 1. Test sin las clases elegidas de las dos familias de extremos

Para $n=5^j$, usamos los primos $P,T,S$ de intervalos de exponentes $(.368,.369]$, $(.490,.493]$ y del bloque $(n^{.4975},2n^{.4975}]$, con masas recíprocas $a,b,\sigma$ de órdenes $1,1,1/\log n$. Sea $d$ el grado de las clases elegidas de $P$. Escribimos
$$
 M(P)=\frac1n\sum_{q\in T}\min_z\sum_{x\equiv z\bmod q}1_{d(x)>0},
 \qquad
 L_q=\left\{z:\frac{q}{na}\sum_{x\equiv z\bmod q}d(x)1_{d(x)\le3}\le .05\right\},
 \qquad
 m(x)=\sum_{q\in T}\frac{1_{x\bmod q\in L_q}}{|L_q|}.
$$
Se omiten las listas vacías en las sumas con denominador. En $M,L_q$ los sitios son enteros de $[1,n]$. Extendemos $m$ por la misma fórmula a todos los enteros. Para $J=\lfloor n^{.12}\rfloor$, y escribiendo $c_q(x)=x\bmod q$ en el caso genuino, pongamos
$$
 B_{pr}(x)=\frac1J\sum_{\substack{q\in T\\ c_q(x)\notin L_q}}
 \frac1{|L_q|}\sum_{k=1}^J1_{c_q(x)+kpr\bmod q\in L_q},
 \qquad B(x)=\max_{p\in P,\ r\in S} B_{pr}(x).                    \tag{C1}
$$

Sea $s$ el grado de las clases que realizan los mínimos de $S$ en (D4). Contamos uniformemente las $V$ visitas $(p,r,x)$ de las clases elegidas de $p,r$, con marginal $\mu(x)=d(x)s(x)/V$. Por el resto chino $V=(1+o(1))na\sigma$. Probaré que, si
$$
 \mathcal D_n(P)=M(P)+\frac1{na\sigma}\sum_{x=1}^n\frac{d(x)s(x)}{1+m(x)}
 \longrightarrow0,
$$
entonces, para todo $C$ fijo positivo,
$$
 \Pr_{\rm visitas}(B_{pr}(x)>C)\to1,
 \qquad |\{x\in[1,n]:B(x)>C\}|\gg n^{.892}/\log n.               \tag{C2}
$$

En particular bastaría acotar el último tamaño por $n^{.89}$ con un $C$ fijo para todas las entradas de $M(P)$ suficientemente pequeño. La implicación hasta la mejora estricta en $1/e$ es (D5) de B-381 D. El criterio de tamaño exige una estimación adicional y no se afirma su equivalencia con (D4).

## 2. Prueba en enteros

Primero controlamos los centros. Por (1) de B-253, en cada bloque diádico $(R,2R]$ de $P$, con grado $d_R$ y $K=\lceil n/R^2\rceil$,
$$
 \sum_x d_R(d_R-1)\min((d_R-2)_+,2K)\ll R^2\sqrt{RK}\ll n^{1.0535}.
$$
Se puede empezar en $R=n^{.368}$ y cortar el último bloque. Tenemos $n<R^3$, $K\ge n^{.262}$. Donde $d>n^{.054}$ algún bloque aporta $d_R\gg d/\log n$. Su sumando es $\gg d^2 n^{.054}/\log^3 n$. En consecuencia
$$
 \sum_{d>n^{.054}}d^2\ll n^{1-.0005}\log^4 n,\qquad
 \sum_x s^2\ll n\sigma,\qquad
 \mu(d>n^{.054})=o(1).                                      \tag{C3}
$$
La segunda cota suma diagonal y pares por el resto chino. La tercera sigue por Cauchy. Para cualquier conjunto $E$,
$$
 \mu(E)\le o(1)+O\left(n^{.054}\sqrt{|E|/(n\sigma)}\right),
$$
luego basta la primera parte de (C2).

Para un $k$ fijo el envío $(p,r,x)\mapsto(p,r,x+kpr)$ es inyectivo. Si el destino cae en el intervalo sigue siendo una visita. En cada fila el número de destinos exteriores es a lo sumo $J$, frente a $\gg n^{.1335}$ visitas. Por hipótesis $\mathbb E_\mu(1+m)^{-1}=o(1)$. Así
$$
 \mathbb E_{\rm visitas}\frac1J\sum_{k\le J}\frac1{1+m(x+kpr)}
 \le \mathbb E_\mu\frac1{1+m}+O(n^{-.0135})=o(1).
$$
Por convexidad y Markov, $\frac1J\sum_{k\le J}m(x+kpr)\to\infty$ en probabilidad de visitas.

Denotemos $D_L(x)=\sum_q1_{x\bmod q\in L_q}$. Para cada $q$ los $J$ residuos trasladados son distintos, por lo que la contribución total de ese primo antes de dividir por $J$ es a lo sumo uno. De aquí
$$
 0\le \frac1J\sum_{k\le J}m(x+kpr)-B_{pr}(x)\le D_L(x)/J.       \tag{C4}
$$
Por B-381 D §4, $M(P)=o(1)$ da $\sum_q|L_q|/q=O(1)$. El resto chino da $\sum s D_L\ll n\sigma$ pues $rq=o(n)$ uniformemente. Así en $d\le n^{.054}$ la contribución a la media de visitas del último término de (C4) es $O(n^{.054}/J)=o(1)$. Terminamos por (C3).

**No reutilización.** Fijados $x,r$, un mismo $q$ aporta a lo sumo uno antes de dividir por $J$ aun sumando en todos los $p$. En efecto $kp\le n^{.489}<q$, y $kp=k'p'$ exige $p=p'$ porque $J<\min P$. En particular (C2) exige que para una pareja $(x,r)$ típica bajo las visitas haya $\gg C J d(x)$ primos distintos aportando con algún $p$ que pasa por $x$, para todo $C$ fijo. Basta condicionar en $(x,r)$ y aplicar Markov a la fracción de $p$ que incumple (C2).

## 3. Separación respecto de las particiones

Fijemos para cada $q$ una celda distinguida $X_q$ de tamaño piso o techo de $n/q$. Como en el modelo de B-381 D, distribuimos uniformemente el complemento en las otras celdas, con tamaños prefijados también entre piso y techo, de forma independiente para cada primo. En (C1), $c_q(x)$ nombra ahora la celda de $x$ en la partición de $q$. Con probabilidad $1-o(1)$ se cumple simultáneamente para **toda** numeración biyectiva de las celdas por residuos y toda familia de listas unitarias o vacías contenidas en las distinguidas,
$$
 |\{x:B(x)>b+1/\log n\}|<\lceil n^{.88}\rceil .                 \tag{C5}
$$
La conclusión se extiende a listas arbitrarias si $\max_x\sum_q1_{x\in X_q}=o(J/\log n)$, como en la construcción de B-381 D. Allí el máximo es $O((\log n)^{1/3})$ por la poda y las reparaciones. De este modo se puede imponer (C5) junto a todas las garantías de ese modelo, que incluyen $\mathcal D_n(P)\to0$ para sus listas. Para las listas unitarias indicadas no se necesita cota del grado distinguido.

En efecto fijemos la numeración, las listas, $N=\lceil n^{.88}\rceil$ sitios distintos y un candidato $p,r$ en cada sitio. Medimos la suma de sus $J B_{pr}(x)$. En los pares $(x,q)$ con $x\in X_q$ la contribución es cero para las listas unitarias indicadas, o a lo sumo uno por par para las generales, por la distinción de los $J$ residuos. Bajo la hipótesis extra este segundo coste es $o(NJ/\log n)$.

Para los demás pares, revelar en cada $q$ los sitios sucesivamente. La probabilidad condicional de recibir un residuo particular es a lo sumo
$$
 \frac{\lceil n/q\rceil}{n-|X_q|-N}
 \le (1+O(n^{-.12}))/q.
$$
La suma sobre todos los residuos de partida de la contribución de un par es a lo sumo $J$, sumando primero cada traslación. Esa variable está en $[0,1]$ y su media condicional no supera $(1+O(n^{-.12}))J/q$.

Sea $Z$ la suma de las variables reveladas. Por $e^{uY}\le1+Y(e^u-1)$ para $Y\in[0,1]$ e iteración de esperanzas condicionales,
$$
 \mathbb E e^{uZ}\le
 \exp\big((e^u-1)(1+O(n^{-.12}))NJ b\big)\qquad (u>0).
$$
Tomando $u=c/\log n$ con $c>0$ suficientemente pequeño, la probabilidad de superar $NJ(b+1/(2\log n))$ es $\le\exp(-\Omega(NJ/\log^2 n))$. El logaritmo del número de ensayos está acotado por
$$
 O(N\log n)+\sum_{q\in T}\log(q!\,2^q)=O(n^{.986}\log n).
$$
Como $NJ\asymp n$, la unión cuesta $o(1)$. Un fallo de (C5) proporcionaría uno de esos ensayos tomando un maximizador por sitio. Esta prueba admite cualquier primera asignación de celdas distinguidas bajo las hipótesis enunciadas.

## 4. Control para un paso fijado y fallo por un solo salto

Es mejor exigir muchos saltos útiles. Denotemos por $u_k$ la suma en $q$ de (C1) para un solo $k$, de modo que $B_{pr}=J^{-1}\sum_{k\le J}u_k$. Usemos
$$
 R_{pr}(x)=\left(\frac1J\sum_{k\le J}\frac1{1+u_k}\right)^{-1}-1,
 \qquad R(x)=\max_{p,r} R_{pr}(x).
$$
Se tiene $R_{pr}\le B_{pr}$ por convexidad, y **(C2) sigue siendo cierta con $R$**. En efecto $0\le (1+u_k)^{-1}-(1+m(x+kpr))^{-1}\le m(x+kpr)-u_k$, cuya media en $k$ se controla por (C4). Por tanto la media de los inversos tiende a cero en probabilidad. El límite de particiones (C5) también vale para $R$.

Para un paso $D=pr$ fijo y listas cualesquiera en enteros,
$$
 |\{x:B_{pr}(x)>1\}|\ll n/J\ll n^{.88}.                        \tag{C6}
$$
En efecto $B_{pr}\le F_D=\sum_q f_q$, donde $f_q$ incluye los centros listados en la suma de (C1) de ese primo. En un período la media de $f_q$ es $1/q$ para listas no vacías y $0\le f_q\le 1/J$. Por Parseval finito la suma de cuadrados de los coeficientes no constantes de Fourier es a lo sumo $1/(Jq)$. Las frecuencias $h/q$, $1\le h<q$, tienen separación circular $\Delta=n^{-.986}$. Por la gran criba aditiva y su adjunta,
$$
 \sum_{x\le n}\left|F_D(x)-\sum_{q:L_q\ne\varnothing}1/q\right|^2
 \le(\Delta^{-1}+4\pi n)b/J.
$$
Para justificar la constante, como en [B-293 §2.2](../../dobles_reales/informe.md), para $A(t)=\sum_{x\le n}a_x e^{2\pi ixt}$ se acota $|A|^2$ en cada frecuencia por su media en el arco centrado de longitud $\Delta$ más la integral de $2|A A'|$ en ese arco. Al sumar, los arcos tienen interiores disjuntos y $\|A'\|_2\le2\pi n\|A\|_2$ por Parseval. La matriz adjunta tiene la misma norma. Esto prueba (C6), pues $b<1/2$ para $n$ grande.

El cambio de cuantificadores es sustantivo. Para listas unitarias arbitrarias $L_q=\{x_0\bmod q\}$ con $x_0=\lfloor n/2\rfloor$, cada $x=x_0-kpr$, $1\le k\le J$, cae en $[1,n]$ y da $B_{pr}(x)=|T|/J\to\infty$. Ningún primo de $T$ divide $kpr$ ni $(k-k')pr$ si $1\le k'\le J$, $k'\ne k$. Por ello $R_{pr}(x)\le1/(J-1)$ **para ese mismo paso**. Hay $J|P||S|=n^{.9865+o(1)}$ centros diferentes, por factorización única y el teorema de los números primos. Este ejemplo frustra la extrapolación de (C6) a $B(x)$ con listas libres. No se afirma que estas listas procedan de una entrada admisible de $P$, ni se estima aquí el máximo de $R_{pr}$ en esos centros.

**Límite.** Para el test de $R$ faltaría controlar cuántos centros admiten algún paso dependiente del sitio con una proporción alta de saltos útiles. (C6) y una unión sobre los pasos cuestan demasiado. El primer paso pendiente es incorporar que las listas se calculan con las mismas clases de $P$ antes de maximizar el paso. La prueba escrita no establece la positividad de (D4).

**Comprobaciones y alcance.** [Control finito](control.py) con saltos directos y modulares, residuos reutilizados, probabilidades condicionadas sin reemplazo y el centro común. En Python normal y con `-O` dio `CONTROL_OK`, 2.604 medias comprobadas, cociente armónico $4/11$ en los tres centros. Con `--self-test`, sustituir el paso por $p(r+1)$ en la proyección se detectó en $p=7,r=53,x=1$ con `VIOLATION:` y código 10 en ambos modos. Reproduje los 28 procesos de `compatibilidad_listas/comprobar.py` sobre la copia inicial. Pasaron `git diff --check` y `python3 -B tools/check_public.py` en la reserva compartida 179/16/375. De B-253 usé el alcance de (1) y de B-293 solo la estimación indicada, sin nueva revisión de esas pruebas completas. No ejecuté Lean.
