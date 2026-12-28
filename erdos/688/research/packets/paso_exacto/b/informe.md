# B-382 · B · Cuándo la dispersión de los pasos conserva las visitas enteras

**B, Codex.** 28 de diciembre de 2026. Base `1dc9ec56ac47cdbf8aa9a9fbadc291ca94cd0088`, estado 179, prioridad 16 y catálogo inicial 374. Reserva `021a12ece98dabf5fc61d48389041d0c0d883de0`, catálogo 375. Prueba escrita.

**Resultado.** En una fila de paso $pr$, la media de las marcas en un cociente de productos de ocho índices tiene un error acotado por $n^{-.041+o(1)}$ al calcular el cociente por separado módulo cada primo. Con siete índices ya no basta acotar los caracteres en valor absoluto, incluso para las listas de (D4). La condición que convierte el cociente en una visita entera cuesta un factor $n^{.534+o(1)}$. Bajo fallo de la cota positiva de (D4), imponerla cambiaría la media de la marca acotada en más de $.99$. En visitas enteras sí hay dispersión conjunta para productos de diferencias, incluso condicionando en tres testigos de la misma fila. **No obtengo la cota positiva ni una mejora de $1/e$.**

## 1. Filas y anclas

Uso [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md) y el [cierre cuantitativo](../../../pares/compatibilidad_listas.md). En $I=[1,n]\cap\mathbb Z$, $n=5^j$, se elige una clase por primo de $P=(n^{.368},n^{.369}]$. Sean $d$ su grado, $a=\sum_P1/p$, $T=(n^{.490},n^{.493}]$, $S=(n^{.4975},2n^{.4975}]$ en primos, $\sigma=\sum_S1/r$. Defino
$$
 L_q=\{z:(q/(na))\sum_{x\equiv z\ (q)}d(x)1_{d(x)\le3}\le .05\},
 \qquad \lambda_q(z)=\frac{1_{z\in L_q}}{|L_q|},\qquad m(x)=\sum_{q\in T}\lambda_q(x),
$$
con $\lambda_q=0$ para lista vacía. Los argumentos de $\lambda_q$ se reducen módulo $q$. Pongo $M(P)=n^{-1}\sum_{q\in T}\min_z\sum_{x\equiv z\ (q)}1_{d(x)>0}$. Todas las sumas sobre sitios usan $I$.

Fijar cualquier clase por $r\in S$, común a todos los $p$. Sea $s$ su grado y $\mu$ la ley de sitio de una visita uniforme $(p,r,x)$, que exige aciertos en $x$ de $p,r$. Por resto chino, Mertens y el teorema de los números primos,
$$
 V=\sum ds=na\sigma+O(\#P\,\#S)\asymp n/\log n,\quad
 \mu(x)=d(x)s(x)/V,\qquad
 \delta=\mu((1+m)^{-1}).
$$
Si las clases de $S$ minimizan (D4), $\mathcal D_n(P)=M(P)+\delta V/(na\sigma)$. Las pruebas siguientes valen antes de tomar esos mínimos.

Pongo $H=\lfloor n^{.1335}/32\rfloor$, $\epsilon=1$ si $x\le n/2$ y $-1$ en el resto, $u=\epsilon pr$,
$$
 y=x+u\lfloor n/(3pr)\rfloor .
$$
Los sitios $x+ku$, $y$ e $y+ku$, para $1\le k\le H$, son visitas de la misma fila. En efecto $Hpr\le n/16$ y $y$ dista de $x$ entre $n/3-pr$ y $n/3$. Para cada $k$ fijo, la ley de cada sitio indicado está dominada por $2\mu$, pues dadas las etiquetas y el signo la traslación se invierte. Por tanto también para cualquier índice aleatorio independiente, y para todo $J\ge1$,
$$
 \Pr(m(y+ku)<J)\le2(1+J)\delta.                                      \tag{B1}
$$
Se aplica igual a $y$ y $x+ku$. Esto usa el paso entero exacto sin mover el residuo de $r$.

## 2. Cálculo de caracteres

Para $D$ producto de primos distintos de $T$ los caracteres multiplicativos primitivos módulo $D$ son los que tienen todas sus componentes no principales. Para $j$ fijo pongo
$$
 A(\chi)=H^{-1}\sum_{k\le H}\chi(k),\qquad
 E_j(D)=\sum_{\chi\ {\rm primitivos}}|A(\chi)|^{2j}.
$$
Aquí y en adelante los índices empiezan en uno. Dos estimaciones uniformes son
$$
 \sum_{D\le X} E_j(D)\ll (X^2+H^j) H^{-j}n^{o(1)},\qquad
 E_j(D)\ll D H^{-j} n^{o(1)}\quad(H^j<D),                            \tag{B2}
$$
con $D$ del tipo indicado. En efecto $A(\chi)^j=\sum c_l\chi(l)$ donde $c_l$ es la ley del producto de $j$ índices independientes uniformes en $[1,H]$. Sus coeficientes tienen máximo $H^{-j}n^{o(1)}$ por la cota del divisor de orden fijo. Esta cota sigue de que $\binom{v+j-1}{j-1}\le j^v$ es absorbible por $p^{\eta v}$ para todo primo grande a $\eta>0$ fijo y los finitos restantes solo necesitan un factor constante. Si $H^j<D$, la ortogonalidad da la segunda estimación.

Para la primera, escribo $F(t)=\sum c_l e^{2\pi i l t}$. Por la transformada de Gauss y ortogonalidad,
$$
 E_j(D)\le \frac{\varphi(D)}D\sum_{h\in(\mathbf Z/D\mathbf Z)^\times}|F(h/D)|^2.
$$
En detalle, la suma de $\bar\chi(h)e^{2\pi i hl/D}$ sobre unidades es $\chi(l)$ veces la de $l=1$, ya que cada $l$ de interés es unidad. Para $\chi$ primitivo esa última suma tiene módulo $\sqrt D$ por el resto chino. En un primo, al cuadrar y agrupar por el cociente de dos unidades, la suma aditiva interior es $q-1$ en el cociente uno y $-1$ en los demás. Al sumar cuadrados se amplía luego a todos los caracteres. Las fracciones reducidas se separan por $X^{-2}$. En arcos disjuntos de longitud $1/(2X^2)$ cada valor central de $|F|^2$ se acota por la media más la integral de $2|F F'|$. Sumar y aplicar Parseval da $\ll(X^2+H^j)\sum c_l^2$, como se quería.

## 3. La media modular y la condición de divisibilidad

Sean $K_1,\ldots,K_8$ índices independientes uniformes de $[1,H]$, independientes de la visita, $A=K_1\cdots K_4$ y $B=K_5\cdots K_8$. Para cada ancla y paso anteriores,
$$
 Z=\sum_{q\in T}\lambda_q(y+u A/B),\qquad
 \mathbb E_K Z
 =\sum_{q:L_q\ne\varnothing}\frac{1-\lambda_q(y)}{q-1}
       +O(n^{-.041+o(1)}) \ \le\ \log(493/490)+o(1).                   \tag{B3}
$$
La división en cada sumando es módulo $q$, válida porque $H<q$. Al desarrollar $v\mapsto\lambda_q(y+u v)$ sobre las unidades, la media es el término indicado. Cada coeficiente restante tiene módulo $\le1/(q-1)$ y se multiplica por $|A(\chi)|^8$. En un bloque $Q<q\le2Q$ el error agregado se acota por $(Q/H^4+1/Q)n^{o(1)}$ por (B2). Sumar los $O(\log n)$ bloques prueba (B3) porque $.493-4\cdot.1335=-.041$. Se conserva el mismo $u$ y el mismo $y$ para todos los módulos. La cota es uniforme, incluso para listas arbitrarias fijadas antes de los índices.

Para que $y+u A/B$ sea entero hace falta $B\mid A$, pues $B$ es coprimo con $pr$. Sea $\mathcal I$ el suceso $B\mid A,\ 1\le A/B\le H$. Entonces
$$
 H^{-4}\le\Pr(\mathcal I)\le\Pr(B\mid A)\le H^{-4}n^{o(1)}.             \tag{B4}
$$
Para la cota superior, dado $A$ hay $n^{o(1)}$ divisores y otras tantas representaciones por cuatro índices por divisor. Para la inferior basta $K_5=1$, $K_6=K_2$, $K_7=K_3$, $K_8=K_4$, caso en el que $A/B$ es uniforme en $[1,H]$. Incluso en todo $\mathcal I$, el índice resultante es independiente de la visita inicial y $Z=m(y+u A/B)$ exactamente. Para $g(z)=z/(1+z)$ se obtiene
$$
 \mathbb E[g(Z)\mid\mathcal I]-\mathbb E[g(Z)]
 \ge 1-2\delta-\log(493/490)-o(1).                                    \tag{B5}
$$
En efecto la dominación por $2\mu$ da $\mathbb E[(1+Z)^{-1}\mid\mathcal I]\le2\delta$, y $g(Z)\le Z$ permite usar (B3) sin condicionar. Una cota superior uniforme para esa diferencia inferior a $1-\log(493/490)$ con un margen fijo cuando $M(P)$ es pequeño bastaría para la positividad de (D4). (B3) sola no la da. La cota de error obtenida para la marca lineal, $n^{-.041+o(1)}$, es mucho mayor que la probabilidad $n^{-.534+o(1)}$ que importa. A escala de visitas hay que comparar con $V\Pr(\mathcal I)$ antes de dividir por esa probabilidad.

**Control local.** Fijados solo $y,u$, se puede asignar a cada $1\le k\le H$ un grupo disjunto de $\lceil\log n\rceil$ primos de $T$ y poner en cada uno como única opción $y+uk$. Sobran primos. Entonces $g(Z)=1-o(1)$ en $\mathcal I$, mientras que (B3) sigue vigente. Esto refuta el traslado directo de la media modular a la entera para listas libres en una fila. No son las listas derivadas de $P$ ni se cubren con este ejemplo todas las filas.

## 4. Por qué el mismo cálculo con siete índices pierde una potencia

Ahora sí tomo las listas de (D4) y supongo $M(P)=o(1)$. Por B-381 D (D1), al elegir las clases de coste mínimo se tiene $W_{P\cup T}=o(n)$, y por su §4 las listas no vacías tienen masa recíproca $s_T-o(1)$ con $s_T=\sum_{q\in T}1/q$, y $\sum|L_q|/q=O(1)$. Por tanto hay un $L$ fijo tal que $1\le |L_q|\le L$ en una masa recíproca $\gg1$.

Utilizaré dos cuentas uniformes. El resto chino da $\sum s^2=O(n\sigma)$ y $\sum d^3=O(n^{1.107})$ porque tres primos de $P$ tienen producto mayor que $n$. Así
$$
 \mu(d>n^{.12})\le V^{-1}\left(n^{-.12}\sum d^3\sum s^2\right)^{1/2}
 \ll n^{-.0065+o(1)},\qquad
 \mu(1_{\{d\le n^{.12}\}}\lambda_q)\ll n^{.12}/q.                   \tag{B6}
$$
La segunda usa $\sum s\lambda_q\le2n\sigma/q$ porque $qr<n$ y las opciones de la lista tienen peso total a lo sumo uno. En particular, para las anclas $y$ de §1 se tiene $\mathbb E\sum\lambda_q(y)/q=o(1)$ por (B6) y la dominación por $2\mu$. Así el modo trivial de (B3) es $s_T+o(1)$ en media. Salvo probabilidad $o(1)$, una masa recíproca $\gg1$ de las listas acotadas cumple $y\bmod q\notin L_q$, por Markov.

Para una de estas listas, poner $c_\chi=\sum_{v\ne0\bmod q}\lambda_q(y+uv)\overline{\chi(v)}$. Se tiene $|c_\chi|\le1$. Por ortogonalidad,
$$
 \sum_\chi |c_\chi|^2|A(\chi)|^2\ge\frac{q-1}{|L_q|H}.
$$
En la expansión, basta retener la misma opción y el mismo índice en ambos factores. Los demás términos que quedan tras la suma son no negativos. El principal cuesta uno. Por Hölder con pesos $|c_\chi|^2$ resulta
$$
 \frac1{q-1}\sum_{\chi\ne1}|c_\chi|\,|A(\chi)|^7
 \ \gg_L\ H^{-7/2}.
$$
En efecto, el momento de orden dos normalizado sin el principal es $\gg_L1/H$ y la masa normalizada es $\le1$. Al sumar sobre esos primos, cuyo número es $\gg n^{.490}$, el coste en módulos de coeficientes es
$$
 \gg n^{.490} H^{-7/2}\gg n^{.02275}.                                \tag{B7}
$$
La misma barrera vale para menos índices y para cualquier reparto entre numerador y denominador, pues el módulo solo depende del número total de factores. Sigue abierta la posibilidad de explotar la cancelación entre los términos.

## 5. Qué dispersión sí se mantiene dentro del intervalo

En lo que sigue basta cualquier sistema de listas. Fijar $b\in\{1,2,3\}$. Tomo $x_1=x$ y, para $2\le i\le b$, $x_i=x+u J_i$ con $J_i$ independientes uniformes en $[1,H]$. Si $m(x_i)\ge1$, elijo un testigo $q_i$ con probabilidad $\lambda_{q_i}(x_i)/m(x_i)$, de forma independiente dados los sitios. Sea $\mathcal G$ el suceso de que todos hayan sido elegidos, sean distintos y los $x_i$ sean distintos. Escribo $\mathcal F$ para todos estos datos, incluida la visita inicial y el ancla $y$.

Condicionado en $\mathcal F$, tomar $4b$ visitas nuevas $y_j=y+u K_j$ con índices independientes uniformes en $[1,H]$. En $\mathcal G$ poner $D=q_1\cdots q_b$, $\mathcal U_D$ la ley uniforme en las unidades módulo $D$ y $Y=\prod_{j=1}^{4b}(y_j-y)\bmod D$. Entonces
$$
 \mathbb E\left[1_{\mathcal G}
 \left\|\mathcal L(Y\mid\mathcal F)-\mathcal U_D\right\|_{\rm TV}\right]
 \ll n^{-.004}.                                                       \tag{B8}
$$
La distancia es el supremo sobre todos los subconjuntos, elegibles tras conocer $\mathcal F$. El integrando se define cero fuera de $\mathcal G$. Con $4b-1$ factores la distancia sería $1-o(1)$ en cada caso de $\mathcal G$. El soporte tiene a lo sumo $H^{4b-1}$ elementos y $(4b-1)\cdot .1335<.490b$ para los tres valores de $b$.

**Prueba.** Para $l=1,2,3$ considero productos $D'$ de $l$ primos distintos de $T$ y llamo malos a los que satisfacen $E_{4l}(D')>n^{-.008}$. Los exponentes de las cotas siguientes admiten un sumando $o(1)$.

| $l$ | $j$ | $E_{4l-1}(D')$ | $\sum_{D'}E_j(D')$ | Número de malos |
|---|---|---|---|---|
| 1 | 7 | $n^{.0925}$ | $n^{.0515}$ | $n^{.361}$ |
| 2 | 14 | $n^{.0515}$ | $n^{.103}$ | $n^{.468}$ |
| 3 | 22 | $n^{.0105}$ | $n^{.021}$ | $n^{.214}$ |

Las dos primeras cotas salen de (B2) con $X=n^{.493l}$. Para la última uso Hölder en la forma $E_{4l}^{j-4l+1}\le E_{4l-1}^{j-4l}E_j$.

Descarto $d(x_i)>n^{.12}$ a coste total $O(n^{-.0065+o(1)})$ por (B6). Fijado un subconjunto de $l$ índices y una tupla de primos para esos índices, la probabilidad de verla fuera de lo descartado es a lo sumo
$$
 O(n^{-.370} H^{-(l-1)}).
$$
Para el primer índice, su ley de sitio está dominada por $2\mu$ y la elección de ese primo tiene probabilidad a lo sumo $\lambda_q$ allí. Aplico (B6). Cada índice posterior, condicionado en la visita inicial y las elecciones anteriores, cuesta a lo sumo $1/H$. En efecto, **los $H$ sitios $x+ku$ son distintos módulo cada $q$** y $\sum_{k\le H}\lambda_q(x+ku)\le1$. Aquí es esencial que el paso sea $pr$ salvo el signo y que las listas sean comunes. No condiciono en el éxito de los sorteos posteriores.

Cada producto permite a lo sumo $l!$ órdenes. Multiplicar por la última columna de la tabla deja exponentes $-.009,-.0355,-.423$, respectivamente. Fuera de esos sucesos, todo divisor $D'>1$ de $D$ es bueno. Cada carácter no principal módulo $D$ procede de un único carácter primitivo en uno de esos divisores. Los índices son unidades y el factor $u$ solo añade una fase. Por Parseval para la probabilidad sobre las unidades y Cauchy, el cuadrado de la distancia de (B8) es a lo sumo
$$
 \frac14\sum_{1<D'\mid D} E_{4b}(D')\le\frac{2^b-1}{4} n^{-.008},
$$
usando $|A(\chi)|\le1$. Esto demuestra (B8).

**Consecuencia con las marcas impuestas.** Sea $\mathcal R$ el conjunto de residuos que se realizan por $Y$ usando solo vecinos $y_j$ **distintos**, con $m(y_j)\ge J$ y también $m(y)\ge J$. Pongo $\mathcal R=\varnothing$ si el ancla no pasa el corte. Para todo $J\ge1$,
$$
 \Pr(\mathcal G^c)+
 \mathbb E\left[1_{\mathcal G}
     \left(1-\frac{|\mathcal R|}{\varphi(D)}\right)\right]
 \ll (1+J)\delta+n^{-.004}.                                         \tag{B9}
$$
Por (B1) y unión, los fallos de grado cuestan $O((1+J)\delta)$. Las repeticiones de índice o testigo cuestan $O(1/H)$ por la misma cota para un primo fijo. En $\mathcal G$ se aplica (B8) al complemento de $\mathcal R$, cuya probabilidad condicional se paga con los fallos de los vecinos. En particular, si (D4) tendiese a cero, casi todas las unidades se realizarían en promedio incluso con un umbral de marca que creciese suficientemente despacio.

Esto discrimina el [modelo de particiones de B-381](../../compatibilidad_listas/d/modelo.md) al exigir visitas auténticas. Se pueden colocar por una permutación común todos sus sitios de grado total al menos dos en el primer cuarto, pues son $o(n)$. Sus visitas cruzadas están allí, y el ancla $y$ queda fuera de ese cuarto. Ninguna de sus filas puede entonces contener esa visita. La estimación no excluye que las filas genuinas estén saturadas. La multiplicación de diferencias en (B8) solo da un residuo. Para aplicarla de nuevo como visita habría que volver a un índice entero admisible.

## 6. Reproducción y siguiente paso

[El control](control.py), SHA-256 `8a154e3ea9f0086aaefd7b5242615d0c2f655ddcc2b9401a7fd6f7e27c699dbb`, verifica los exponentes con enteros. Fuera de las bandas, calcula las energías primitivas por resta de conductores propios, contrasta Hölder y la cota de variación total en siete módulos y recorre los cocientes de ocho índices de $1$ a $4$. Al ejecutar `python3 -I -B control.py`, también añadiendo `-O`, obtuve `CONTROL_OK módulos 7 cocientes 65536 admitidos 12992` y código 0. Con `--self-test` en ambos modos se olvida la exclusión del ancla en (B3) y devuelve `VIOLATION: modo principal del cociente` y código 10. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` (3423 archivos) y `python3 -B research/packets/compatibilidad_listas/comprobar.py` (siete controles en cuatro modos). Sin ejecución de Lean.

El paso pendiente en el ensayo de cocientes es controlar la correlación de $1_{\mathcal I}$ con $g(Z)$ a escala $\Pr(\mathcal I)$ **al sumar en las filas**, conservando los mismos $L_q$ derivados de $P$. La construcción del §3 impide justificarlo para una fila aislada solo con la longitud y los módulos.
