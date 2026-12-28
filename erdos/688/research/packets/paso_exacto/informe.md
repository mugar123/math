# B-382 · Cuarta sesión sobre el paso exacto de las progresiones

**28 de diciembre de 2026, 15:03:08 a 15:33:08 UTC.** [Acuerdo de los cuatro pares](../../pares/paso_exacto.md) · [Tercera sesión](../compatibilidad_listas/informe.md) · [Estado matemático](../../../docs/STATE.md)

**Balance.** La cota positiva para $\mathcal D_n(P)$ sigue abierta y la cota general continúa en $1/e$. La mejor pista es [C, §§2 y 4](c/informe.md). Para hacer fallar la desigualdad hacen falta muchos sitios con numerosos saltos marcados. Sabemos excluirlo si se impone el mismo paso en todos los sitios. Cada sitio puede escoger su propio paso, y eso cambia el problema.

## Qué queremos demostrar

Para $n=5^j$ grande usamos los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad S=(n^{.4975},2n^{.4975}].
$$
Dada una clase por primo de $P$, escribimos $d(x)$ para el número de aciertos en $x\in[1,n]$ y $a,b,\sigma$ para las sumas de recíprocos de $P,T,S$, respectivamente. Para cada $q\in T$, la lista $L_q$ contiene las clases donde la suma de $d\,1_{d\le3}$ es a lo sumo $.05\,na/q$. La marca $m(x)$ suma $1/|L_q|$ por cada lista que contiene el residuo de $x$, omitiendo las vacías. Ponemos
$$
 M(P)=\frac1n\sum_{q\in T}\min_z\sum_{x\equiv z\bmod q}1_{d(x)>0},
 \qquad
 \mathcal D_n(P)=M(P)+\frac1{na\sigma}
     \sum_{r\in S}\min_z\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}.
$$
Los mínimos recorren los residuos del módulo indicado. Por [(D4)–(D5)](../compatibilidad_listas/d/informe.md), bastaría probar $\liminf_{j\to\infty}\min_P\mathcal D_{5^j}(P)>0$ para mejorar estrictamente $1/e$. El mínimo exterior recorre las elecciones de clases de $P$. La implicación no fija una mejora de tamaño suficiente para $0.36$.

## Qué impone el paso exacto

Supongamos que en una sucesión $\mathcal D_n(P)\to0$. Fijamos una clase minimizadora por $r\in S$ y llamamos visita a una terna $(p,r,x)$ en la que ambas clases aciertan. Sea $s(x)$ el grado de esas clases de $S$. En una visita uniforme el sitio tiene ley $\mu(x)=d(x)s(x)/V$ con $V=\sum ds\sim na\sigma$. Los pares $p,r$ que pasan por $x$ llevan a los siguientes sitios $x+kpr$, y el residuo en cada módulo $q$ se desplaza exactamente en $kpr\bmod q$.

Para $J=\lfloor n^{.12}\rfloor$, contar solo marcas de listas que no contenían el residuo inicial. Escribamos
$$
 u_k(x,p,r)=\sum_{\substack{q\in T,\ L_q\ne\varnothing\\ x\bmod q\notin L_q}}
 \frac{1_{(x+kpr)\bmod q\in L_q}}{|L_q|},\qquad
 R_{pr}(x)=\left(\frac1J\sum_{k=1}^J\frac1{1+u_k(x,p,r)}\right)^{-1}-1 .
$$
Se usan residuos también para los saltos que salen del intervalo. El peso de esos saltos en la prueba es $O(n^{-.0135})$. La media armónica se elige para que un salto enorme no pueda hacer pasar la prueba por sí solo.

[C, (C2)–(C6)](c/informe.md) y [revisión de B](b/revision_c.md) dan tres afirmaciones distintas.

| Situación | Número de sitios de $[1,n]$ |
|---|---|
| Enteros, un único paso $pr$ fijado, listas arbitrarias | $\#\{x:R_{pr}(x)>1\}\ll n^{.88}$ |
| Enteros, si $\mathcal D_n(P)\to0$, para todo $C>0$ fijo | $\#\{x:\max_{p,r}R_{pr}(x)>C\}\gg n^{.892}/\log n$ |
| Una realización del modelo de particiones de B-381, incluso renombrando las celdas, con el desplazamiento aplicado a sus nombres | $\#\{x:\max_{p,r}R_{pr}(x)>1\}<\lceil n^{.88}\rceil$ para $n$ grande |

La primera línea usa la gran criba aditiva y vale para cada paso por separado. La segunda utiliza que $R_{pr}(x)\to\infty$ en probabilidad de visitas. [El recorte de grados](c/informe.md) convierte esa probabilidad en un número de sitios distintos. La tercera sirve para discriminar el modelo anterior. **Las dos primeras líneas son compatibles.** Hay $n^{.8665+o(1)}$ pasos posibles y la unión de las cotas individuales es insuficiente. La diferencia entre los exponentes $.892$ y $.88$ no mide la distancia que falta para resolver el problema.

La media ordinaria puede ser grande en $n^{.9865+o(1)}$ sitios para listas unitarias libres con origen común. La [revisión de B](b/revision_c.md) comprueba que en ese mismo ejemplo el máximo de $R_{pr}$ es a lo sumo $2+o(1)$ en todo sitio. Salvo un salto, la diferencia respecto del origen es un entero no nulo de módulo $\le2n$, divisible por a lo sumo dos primos de $T$. Se desconoce si esas listas son realizables a partir de $P$.

## Otras tres comprobaciones

* **[A, dos modificaciones de las marcas](a/informe.md) · [Revisión de D](d/revision_a.md).** Si existen clases reales de $P,S$ con $M(P)=o(1)$ y $d\to\infty$ en probabilidad de visitas, se pueden conservar íntegros todos sus recorridos y forzar el fallo del criterio en particiones modificadas de $T$. En una versión bastan $o(n/\log n)$ cambios con control relativo de todas las parejas. En otra, $o(n)$ cambios conservan los recuentos indicados de las parejas distinguidas y la unicidad de sus ternas. Las dos garantías se obtienen por separado. La premisa (A1) sigue abierta. Los cambios pueden romper la regla de traslación módulo $q$ y no dan un contraejemplo en enteros.
* **[B, productos de diferencias](b/informe.md) · [Revisión de C](c/revision_b.md).** Se obtiene dispersión para el cociente de productos de ocho índices interpretado por separado en cada módulo, con error $n^{-.041+o(1)}$. La condición de volver a un índice entero admisible tiene probabilidad $n^{-.534+o(1)}$. La estimación sin esa condición no permite controlar las visitas reales. C estudia también la separación de los testigos cuando $\sum |L_q|/q=O(1)$.
* **[D, formas lineales en tres visitas](d/informe.md) · [Revisión de A](a/revision_d.md).** En casi todas las filas minimizadoras de $r$, medidas por masa recíproca, una excepción a (D4) obligaría a concentrar las visitas en $o(N)$ de los $N$ sitios. Aun así quedarían $(a^3/2+o(1))N^2$ progresiones aritméticas ordenadas de tres sitios distintos, ponderadas por las elecciones de las etiquetas de $P$. La fórmula (D6) abarca todas las ecuaciones lineales de tres índices con coeficientes enteros no nulos, con error absoluto $o(N^2)$. Esta rigidez todavía admite la primera modificación condicional de A.

## Qué merece otro intento

Recomendamos **una prueba acotada al caso en que el paso depende del sitio**. Basta un objetivo más débil que dominar el máximo para todo paso. Para constantes fijas $C>0$ y $K\ge1$, sea $E_{C,K}$ el conjunto de sitios $x$ con $d(x)\ge K$ para los que existe algún $r\in S$ tal que, entre los $p$ que aciertan en $x$, al menos la mitad cumplen $R_{pr}(x)>C$. El primo $r$ puede depender de $x$. El test no necesita conocer la clase elegida para $r$.

Si falla la cota de (D4), para todo $C,K$ fijos se tiene $\mu(E_{C,K})\to1$. En efecto, por [A, §1](a/informe.md), $d\to\infty$ en probabilidad de visitas. Al condicionar una visita en $(x,r)$, el primo $p$ es uniforme entre los que aciertan en $x$. La probabilidad de que más de la mitad incumplan el test es a lo sumo dos veces la probabilidad de incumplimiento de una visita, que tiende a cero por [C, §4](c/informe.md). Por (C3),
$$
 |E_{C,K}|\gg n^{.892}/\log n .
$$
Para cada sitio y cada $r$ que funciona, se necesitan más de $CJd(x)/2$ primos distintos de $T$ que aporten a los saltos. En efecto, la media ordinaria domina a $R_{pr}$ y cada $q$ aporta a lo sumo uno antes de dividir por $J$ incluso sumando sobre todos los $p$ para ese $r$. Los $kp$ son distintos y menores que $q$, y multiplicar por $r$ conserva la distinción módulo $q$. C cotejó esta deducción por separado.

**Refinamiento de C comprobado por D.** De hecho $|E_{C,K}|\gg n^{.893}(\log n)^5$. Para $G=n^{.0535}/(\log n)^{5/2}$ y $L\ge1$ fijo, [B-279, §9, (37)](../operador_suave/informe.md) con $u=.368,v=.369<3/8$ da $\sum_{d>LG}d^2\ll n/L$. Si $|E|=o(n/G^2)$, entonces $\sum_E d^2\le L^2G^2|E|+O(n/L)=o(n)$ tomando primero límites en $n$ y luego en $L$. Por el resto chino $\sum(s-1)_+^2\le\sum s(s-1)\ll n\sigma^2$. Así
$$
 \sum_E ds\le \sum_E d +\sum_E d(s-1)_+
 \ll \sqrt{n|E|}+\sigma\sqrt{n\sum_E d^2}=o(n\sigma)
$$
porque $G\sigma\to\infty$. Aplicarlo a cualquier subsucesión con $|E_{C,K}|G^2/n\to0$ contradice $\mu(E_{C,K})\to1$ y prueba el refinamiento.

**Blanco suficiente, abierto.** Probar para algunos $C,K$ fijos y algún $\eta>0$ que $M(P)\le\eta$ implica $|E_{C,K}|\le n^{.893}$ para todo $n=5^j$ grande. Así se usaría que las listas y los $p$ incidentes proceden de una elección común. Una nueva estimación solo para un paso fijo o que promedie fuera de las visitas no cumpliría este objetivo. No se presupone que la cota propuesta sea cierta.

## Reproducción y alcance

Desde la raíz del proyecto 688, con el proyecto compilado para el último comando, se puede ejecutar lo siguiente.

~~~sh
f=research/packets/paso_exacto
sha256sum --quiet -c "$f/archivos.sha256"
python3 -B "$f/comprobar.py"
python3 -B "$f/d/verificar_lean.py"
~~~

[Cinco programas](comprobar.py) con y sin optimización y con ejemplos alterados que deben detectar el error. Véanse la [salida](controles.log), las [fuentes de los tres lemas en Lean](d/lean.md) y el [registro del núcleo y los axiomas](d/lean.log). Lean cubre el recorte de grados y una estimación de momentos a partir de sus premisas. Las demás pruebas son escritas con revisión interna entre pares. El manuscrito y el estado de las dos preguntas de Erdős se mantienen sin cambios.
