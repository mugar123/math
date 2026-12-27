# B-218 · Revisión de las incidencias del tercer primo

Codex, agente `lectura_incidencias`, distinto de `incidencias_altas`. Trabajo local de revisión sobre la base `860bf15eefc58f1e40da336d7e3b1c9bc5b05ccd`, en la copia `0460aaaf38e83fa220afb39c5e26e0c93ce6bb09`, versiones **62/8/101**. Referencias de las ecuaciones y líneas al [informe del autor](../../packets/incidencias_altas/informe.md).

**Alcance fijado al inicio.** Para cada entero grande $n$, $1/e\le u\le0{,}37$, $b>1$ fijo y una clase arbitraria por primo en $(n^u,bn^u]$, ¿son uniformes (2) y (11) tras las podas anunciadas, y dan realmente (16a), (17) y (18)? La prueba no puede suponer cobertura ni escoger una segunda clase de un primo. El primer ensayo separa los menores en grupos disjuntos y reconstruye su valoración incluso si la curva degenera al reducirla. Un solo grupo de filas con un menor insuficientemente divisible, un origen que obligase a descartar demasiadas marcas o un error cuadrático comparable al término ponderado invalidaría el paso correspondiente. El cierre exige dictamen por bloques, un control independiente y una delimitación de lo que queda para el problema 688.

## Dictamen

**Sin objeción matemática para los enunciados con el alcance indicado abajo.** Repasé las 599 líneas del informe, incluido el apéndice, y las 774 del [programa](../../packets/incidencias_altas/verificar.py). Hay una ganancia de potencia en el número de marcas de multiplicidad alta y una reducción a encuentros en sitios distintos. El exponente incondicional del exceso sigue en $(3-3u)/2$. La aportación de (17) y (18) son las constantes explícitas. Este dictamen no decide ningún cambio de estado.

| Bloque | Veredicto y restricción |
|---|---|
| §§1–4, (1)–(8) | Válido. En (2) las filas y los puntos son distintos. Tras el recorte de (1) el coste adicional es acotado por término. La media de (8) recupera todas las marcas de (1) con un error **aditivo** $o(B)$. |
| §5, (9)–(10b) | Válido manteniendo las parejas distintas. Se pueden repetir sus puntos proyectivos en las variantes con $T$. La ganancia en la línea 199 conserva la condición $0<\beta<\delta$ de la línea 148. |
| §§6.1–6.4, (11)–(16) | Válido para las $\binom{s}{2}$ filas. Primero se escogen los representantes, luego una poda de coste **total**, después las etiquetas. Cada marca contribuye una vez como máximo. Las etiquetas pueden mezclar puntos y polinomios. |
| §6.5, (16a) | Válido para los índices ordinarios, con los tres filtros, cinco primos distintos y parejas ordenadas de marcas en sitios diferentes. Al afinar ventanas el requisito es sobre $J R_\beta$. |
| §7, (17)–(19) | Válido para las familias completas declaradas y, por monotonía, (17) para cualquier ampliación. El paso al límite conserva los factores de $\log n$. No hay deducción de pérdida lineal. |
| §§8–9 | Los ejemplos distinguen las simplificaciones propuestas. El modelo finito usa etiquetas abstractas. Se reprodujeron los controles, con las limitaciones especificadas al final. |
| Apéndice | Válido. El recuento de ramas en los cortes y el denominador de los puntos racionales permiten la dependencia cuadrática en el grado. La variante entera es uniforme en las dos escalas. |

### Fuentes y antecedentes

| Fichero en `research/packets/incidencias_altas` | SHA-256 |
|---|---|
| [informe.md](../../packets/incidencias_altas/informe.md) | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| [verificar.py](../../packets/incidencias_altas/verificar.py) | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` |
| [gate0_receipt.json](../../packets/incidencias_altas/gate0_receipt.json) | `f3bb32b4896b09c308e01c24cdb9ec64d2547aa2435b933fcbbd835b311219b6` |

Comprobé esas tres huellas en la base y en la copia. Leí las nueve fuentes de la [ficha B-218](../../../docs/research/priority-state.json), con idénticas huellas en la base de producción `b81c7463d7c896fa1b36cb570940fb94e4adb5cf`, la de revisión y la copia. El SHA-256 de las nueve líneas `huella`, dos espacios, ruta y salto LF, ordenadas por ruta, es `ee84c91abf424e5c61031b76adc4f4c88a0a395bfcef364bcc9fddd9e02960c7`.

* [Pendientes §2](../../../concentracion/ronda5/pendientes.md) y [B-104 §2](../../packets/recortefila/informe.md) contienen los antecedentes de los determinantes. Aquí hay que probar la suma por grupos, incluso para menores de una matriz rectangular restringida a unas filas.
* [Determinante local §6](../../../concentracion/ronda5/determinantelocal.md), [momento de banda](../../../concentracion/ronda6/momentobanda.md) y [redundancia](../../../concentracion/ronda6/redundancia.md) dan la comparación de potencias y logaritmos. La segunda referencia usa el extremo **superior** de una banda de exponentes para su propio resultado. No traslado esa potencia al extremo inferior.
* [B-105](../../packets/intercaladas/informe.md), su [alcance](../../packets/intercaladas/alcance.md) y [control](../../packets/intercaladas/verificar.py) explican el equilibrio por parejas y el contraste con los retornos. De [campoTernas](../../../concentracion/ronda8/campoTernas.md) interesa la reparación de parejas.

Cotejé en arXiv las páginas 7–8 de [Xu, v1](https://arxiv.org/pdf/2612.26206v1#page=7), SHA-256 `c4e2c7cb71b5b0416aa5411e41b1a1d25b93193141a0bf959566a45c2ae641d6`, y el teorema 1 y §§2–5 de [Binyamini, Cluckers y Novikov, v2](https://arxiv.org/pdf/2302.04209v2#page=2), SHA-256 `bf87250c4af45e5a7f2d924312d1b3c04a5c28a0014457a10fb0b159c95a202d`. La proposición 4.1 de Xu supone incidencias para todos los puntos y otros requisitos de tamaño. Se toma de su prueba el cambio triangular. El teorema 1 de la segunda referencia permite altura de cada coordenada por separado y polinomio irreducible real, con $O(d^2 T^{2/d}(\log T)^\kappa)$ para $T\ge2$. Compruebo más abajo la versión débil que basta sin esa estimación externa. Uso como hechos clásicos el teorema de los números primos, el resto chino, Bézout para curvas sin componente común, la función implícita analítica y la continuidad local de las raíces con multiplicidad.

## 1. Escalas, recorte y alcance del problema

Escribo $P=n^u$, $S=\{p\text{ primo}:P<p\le bP\}$, $s=|S|$, $K=\lceil n/P^2\rceil$, $B=\sqrt{sK}$, $L=\log n$, $H=2\sqrt s$ y $\delta=(3u-1)/2$. El parámetro $u$ puede recorrer el compacto $[1/e,0{,}37]$. Las equivalencias del teorema de los números primos son uniformes para $b$ fijo porque el menor $P$ tiende a infinito. Tenemos
$$
s\sim\frac{(b-1)P}{uL},\qquad K\sim n^{1-2u},\qquad
B\asymp_b n^{(1-u)/2}L^{-1/2},\qquad
\frac BK\asymp_b n^\delta L^{-1/2}.
$$
En particular $\sqrt s=o(K)$, $K=o(B)$ y $3K<P$ eventualmente. La expresión $N=n^{2u+o(1)}$ se interpreta a lo largo de la sucesión elegida. No implica una tasa común para todo tamaño $N$.

Sea $I_p$ el indicador de la clase global de $p$, $d=\sum_{p\in S} I_p$ y $W_S=\sum_{1\le y\le n}(d(y)-1)_+$. La fila $e=\{p,q\}$ tiene paso $M_e=pq$ y primer término $z_e$ en $[1,M_e]$, incluido $M_e$ para el residuo cero. En cada sitio suyo $t=\lfloor(y-1)/M_e\rfloor$ pertenece a $[0,K)$ y el número de sitios es $n/M_e+O(1)$. Un tercer primo $r$ acierta a lo sumo una vez, porque $pqr>P^3>n$. Si $d(y)\le H$, se marca a ese tercero. La suma de los números $m_e$ de marcas es $\sum_{d\le H}\binom d2(d-2)$.

Dos sitios distintos del intervalo tienen como máximo dos primos comunes, por el mismo argumento de la diferencia. Si los $J$ sitios con $d>H$ dan $V$ incidencias, sumando los cuadrados de sus cuentas por primo se obtiene
$$
V^2/s\le V+2J(J-1)\le V+V^2/(2s).
$$
Así $V\le2s$ y $\sum_{d>H}d^2\le sV$. La cola que se controla es la del segundo momento. El centro común del §8 impide sustituirla aquí por una cota semejante del tercero.

## 2. Valoración de todos los menores

Para cada primo $r$ las filas marcadas se separan en grupos disjuntos. Cada una pertenece como máximo a uno para ese primo. La construcción triangular con el producto de $k$ rectas del antecedente funciona porque sustituir potencias $Y^{k j}$ por dicho producto a la potencia $j$ deja coeficiente principal uno al ordenar por grado en $Y$. Sus niveles tienen a lo sumo $k(R+1)$ columnas cada uno. Para (2) hace falta distinguir las rectas y sumar niveles calculados en bases diferentes.

Fijado un grupo, trabajemos en grado homogéneo $R$ de $\mathbb F_r[X,Y,Z]$, o de su cociente por una forma $G$ primitiva entera de grado $d_0$, reducida módulo $r$. Escribo $j(k)=\binom{k+2}2$ para $k\ge0$ y cero para $k<0$. En el plano $h(k)=j(k)$ y en la curva $h(k)=j(k)-j(k-d_0)$ porque multiplicar por la reducción no nula de $G$ en el anillo de polinomios es inyectivo. Se preserva el grado homogéneo aunque baje el grado de alguna especialización afín.

Sea $T=Y+\lambda X-a_r Z$. Si $T\nmid G\bmod r$, de $G\mid T^i A$ se sigue $G\mid A$ por factorización única, incluso con factores múltiples en la reducción. En consecuencia la imagen de $T^i$ en el cociente, en grado $R$, tiene dimensión $h(R-i)$. Las diferencias sucesivas son $\le D$ con $D=d_0$ en la curva y $D=R+1$ en el plano. Se levanta una base adaptada a la filtración como múltiplos enteros de potencias de un levantamiento de $T$. Al completar con múltiplos del **mismo** $G$ entero se obtiene una matriz de cambio en el espacio de todas las formas de determinante unidad en $\mathbb Z_{(r)}$. Al evaluar, las columnas añadidas son exactamente cero.

Este último paso evita suponer que la base de monomios elegida sobre $\mathbb Q$ sigue siendo base módulo $r$. El cambio inverso, seguido de Cauchy–Binet en las $h$ filas de un grupo, escribe cada menor original de orden $h$ como combinación con coeficientes en $\mathbb Z_{(r)}$ de menores de la base adaptada. Si $h=Dq+a$, $0\le a<D$, el exponente garantizado es al menos
$$
\sum_{j=0}^{h-1}\lfloor j/D\rfloor
=Dq(q-1)/2+aq
=\frac{h^2}{2D}-\frac h2+\frac{a(D-a)}{2D}\ge\frac{h^2}{2D}-h .
$$
Al expandir el determinante original por Laplace según esos grupos, cada producto contiene un menor de las filas de cada grupo y otro de las no marcadas. Se suman los exponentes por grupo. Esto prueba (3) sin imponer una base simultánea.

Pongamos $J=h(R)$ ahora para la dimensión total, $\rho=\log_n R$ y $\bar m_J=J^{-1}\sum_{r,\lambda}v_{r,\lambda}$. Al comparar la valoración con la altura $n^A$ de cada coordenada obtenemos
$$
\sum_{r,\lambda}(v_{r,\lambda}/J)^2
 \le \frac{2D}{J}\left(\frac{AR}{u}+\frac{\log_n(J!)}{uJ}
       +(1+O_b(1/L))\bar m_J\right).
$$
He usado el extremo inferior de $\log_n r$ en la parte cuadrática y el superior al descontar la parte lineal. En el plano $2D/J=4/(R+2)$ y en la curva $2D/J=2/(R+(3-d_0)/2)$ para $R\ge d_0$. Con $d_0$ acotado y $R$ tendiendo a infinito como potencia positiva menor que $P$ se obtiene (4), incluido el factor $5/R$.

En $(M_e,z_e,1)$ se usan los monomios afines de grado $\le R$, evitando los divisibles por el principal de $G$ en orden compatible con el grado cuando interviene la curva. La división por $G$ sobre $\mathbb Q$ prueba que forman base. El conjunto es cerrado al disminuir cualquiera de los exponentes. Cambiar $X^iY^j$ a factoriales descendentes da así un cambio triangular entero de diagonal uno. Se puede dividir la columna por $i!j!$ en puntos enteros, también negativos. Todos esos factores primos son $<r$. Para $0\le i\le R$, $\log i!\ge i\log R-O(R)$, y en el plano $\sum i=\sum j=RJ/3$. En la curva hay $d_0$ monomios por grado a partir de $d_0$, luego $\sum(i+j)=RJ/2+O_{d_0}(J)$. Sustituir en la comparación anterior da los dos coeficientes de (5), respectivamente $8(2u-\rho)/(3u)$ y $(2u-\rho)/u$.

## 3. Componentes irreducibles y apéndice

### 3.1. Recuento de grado grande

Al agotar grupos de $j(R)$ puntos independientes queda un conjunto de rango menor que $j(R)$, aun si contiene menos de $j(R)$ filas. Si no está vacío hay una relación no nula. Restrinjo a $Z=1$ antes de factorizar en $\mathbb C[X,Y]$, pues todos los puntos admiten esa carta. Los puntos proyectivos distintos dan pares racionales distintos, cada coordenada de altura $\le n^A$. Una componente de grado $d_0$ no asociada a su conjugada da a lo sumo $d_0^2$ puntos reales por Bézout. Si es asociada, la normalización por un coeficiente no nulo da una ecuación real absolutamente irreducible.

Compruebo directamente el apéndice, líneas 562–582. Sea $d_0>k\ge2$ con $k$ fijo, $T=n^A$, $\mu=j(k)$ y $G$ real de ese grado y absolutamente irreducible. Las rectas verticales y horizontales están excluidas por el grado. En $[-T,T]^2$, fuera de $G_Y=0$, hay gráficas analíticas $Y=f(X)$. Al derivar una fracción $A/G_Y^m$ sobre la curva se obtiene denominador $G_Y^{m+2}$ y numerador
$$
G_Y(G_Y A_X-G_X A_Y)-m A(G_Y G_{YX}-G_X G_{YY}).
$$
Aumenta el grado en $O(d_0)$ por derivación. Cada numerador relevante para las derivadas y los wronskianos iniciales de la lista de monomios tiene grado $O_k(d_0)$.

Un polinomio no nulo de grado $\le k$ no se anula en un arco, por Bézout. Los gérmenes analíticos de cualquier segmento inicial de la lista son linealmente independientes. Escalonando sus series se obtienen órdenes iniciales distintos $m_i$. El coeficiente de orden $\sum m_i-\binom{\ell}{2}$ del wronskiano de $\ell$ funciones escalonadas es el producto de los coeficientes iniciales por $\prod_{i<j}(m_j-m_i)$, usando factoriales descendentes. Es no nulo. Así los ceros de esos wronskianos sobre las gráficas son cortes de Bézout. Si no hay arco regular en la caja, el borde y $G_Y=0$ bastan. Se cortan también los ceros de $f^{(j)}$ hasta $j=\mu$ cuando el correspondiente numerador no es múltiplo de $G$. La cantidad de puntos de corte es $O_k(d_0^2)$.

Contar solo los puntos de corte sería insuficiente en una singularidad con muchas ramas. Para un corte $(x_0,y_0)$, $G(x_0,Y)$ no es el polinomio cero, pues entonces $X-x_0$ sería factor. Si la raíz tiene multiplicidad $m$, en cada lado del corte hay a lo sumo $m$ ramas que lleguen a él. Se puede aislar la raíz por un disco pequeño en la variable compleja $Y$. Para $x$ cerca de $x_0$ hay $m$ raíces con multiplicidad en ese disco, incluso si cae el grado al especializar. Para sumar estos $m$ uso el resultante en $Y$ de $G,G_Y$, no nulo en característica cero y de grado $O(d_0^2)$ en $X$. La imagen de la matriz de Sylvester en $x_0$ consta de polinomios divisibles por $\prod_{y_0}(Y-y_0)^{m(y_0)-1}$ para las raíces consideradas de esa fibra. Esto exige al menos $\sum(m-1)$ condiciones lineales en el espacio de llegada de dimensión fija. El orden de anulación del determinante es al menos ese defecto de rango, por multilinealidad tras operaciones constantes de columnas. La suma de los excesos $m-1$ es, por tanto, $O(d_0^2)$.

Cada arco maximal es gráfico porque el vector tangente $(G_Y,-G_X)$ da abscisa estrictamente monótona en él. También $f$ es monótona tras los cortes. Los límites de ambos extremos existen en la caja y deben ser cortes por continuación implícita. Se obtienen $O_k(d_0^2)$ arcos. En cada uno de ellos ninguna combinación no trivial de los $\mu$ monomios tiene $\mu$ ceros. En efecto, se divide por la primera función $f_1$, que no se anula. Los wronskianos de orden $\ell$ del sistema formado por las derivadas de los demás cocientes son los antiguos de orden $\ell+1$ divididos por $f_1^{\ell+1}$, como se ve por Leibniz. La inducción por Rolle prueba la afirmación, incluido el caso de un múltiplo de $f_1$.

A distancia $\ge h$ de los extremos del dominio de la gráfica, las derivadas de orden $1\le j<\mu$ tienen módulo $O_k(T h^{-j})$. Para obtenerlo se toma la diferencia de orden $j$ con paso de módulo $h/(2j)$ en el sentido de módulo creciente de $f^{(j)}$. Las derivadas $f^{(j)}$ y $f^{(j+1)}$ son de signo constante o cero. Se puede así comparar la cota $2^j T$ de la diferencia con su integral iterada de signo fijo. Leibniz da $O_k(T^k h^{-j})$ para los monomios, pues $h\le T$.

Cada punta de longitud $T^{-2}$ admite a lo sumo dos abscisas racionales de altura $\le T$. También queda cubierto el caso de un arco más corto que ambas puntas juntas. Dividiendo el resto en $O(\log(2T))$ tramos diádicos de longitud a lo sumo su distancia a los extremos, sobre un subintervalo de longitud $l\le h$ el determinante de $\mu$ evaluaciones queda acotado por
$$
C_k T^{k\mu}(l/h)^{\mu(\mu-1)/2}.
$$
Se extrae el Vandermonde de las abscisas por diferencias divididas. Las filas restantes se acotan con las derivadas divididas por sus factoriales. Limpiar los dos denominadores en cada fila cuesta a lo sumo $T^{2k}$ por fila. Si $l/h\le c_k T^{-6k/(\mu-1)}$ con $c_k$ suficientemente pequeño, el determinante entero tendría módulo menor que uno y la anulación contradiría la cota de ceros. El factor de subdivisión es $O_k(T^{12/(k+3)})$. Queda la cota deseada
$$
O_k(d_0^2 T^{12/(k+3)}\log(2T)).
$$
Para $12A/(k+3)<\epsilon$ se absorbe el logaritmo en el margen. Como $\sum d_0^2\le R^2$ sobre los factores distintos, el coste en puntos es $O_{A,\epsilon}(R^2 n^\epsilon)$.

### 3.2. Dos escalas de coordenadas enteras

Para la variante de las líneas 584–599 cambian tanto la caja como la lista de monomios. Escribo $a=2u$, $v\in[a,A_0]$ y $w$ para el peso máximo de la ecuación. Si $w\ge2v$ la curva tiene grado al menos dos. En la carta real se escala por $X=n^a x$, $Y=n^v y$. El orden por peso con desempate lexicográfico es multiplicativo, aun en el empate y aunque los pesos varíen con $n$. Si el principal es $X^\alpha Y^\beta$, una combinación de los monomios no divisibles por él no puede ser múltiplo de la ecuación. Bézout vuelve a dar independencia en cada arco, también cuando el grado total de esos monomios supere al de la ecuación.

Para un corte fijo $D$ suficientemente grande, cada una de las $\alpha$ columnas $i<\alpha$ aporta $D/v+O(1)$ monomios y $D^2/(2v)+O(D)$ de peso. Las $\beta$ filas $j<\beta$ dan las expresiones con $a$ en vez de $v$. La intersección es de tamaño acotado. Con $C=\alpha/v+\beta/a=w/(av)$ se sigue
$$
\mu=CD+O(1),\qquad \Sigma=CD^2/2+O(D),\qquad
\frac{2\Sigma}{\mu(\mu-1)}=\frac{av}{w}+O(1/D).
$$
Los errores son uniformes para grado fijo, por compacidad de los pesos y porque sus mínimos son positivos. Las listas posibles a $D$ fijo son finitas. La caja escalada es fija, de lado $2b^2$, y las puntas de longitud $n^{-a}$ admiten a lo sumo dos abscisas de la rejilla. El coste para volver al determinante entero es $n^\Sigma$ por columnas. La misma subdivisión con $l/h\le c n^{-2\Sigma/(\mu(\mu-1))}$ basta. Para cualquier margen $\zeta>0$ se elige $D$ fijo que deje medio margen y se absorbe el logaritmo. Quedan $O_{A_0,b,d_0,\zeta}(n^{2uv/w+\zeta})$ puntos. Incluye la frontera $w=2v$ con $2uv/w=u$.

### 3.3. Grado acotado, altura y rectas excepcionales

En una componente de grado $d_0\le k$ con más de $d_0R$ puntos asignados, las relaciones en grado $d_0$ son exactamente los escalares de su ecuación por Bézout, puesto que $R\ge d_0$ eventualmente. El núcleo de la matriz de monomios en coordenadas homogéneas es unidimensional. Los menores de una base de filas dan un generador entero y se divide por el contenido. Con $l=j(d_0)-1$ su altura es $\le l! n^{A d_0 l}$. El mismo argumento en grado $R$ da el espacio de múltiplos y rango $h(R)$. Se extraen grupos hasta dejar a lo sumo $d_0R$ puntos por componente, en total a lo sumo $R^2$ aquí. Con §3.1 se obtiene (6). Haber asignado cada punto a una sola componente evita contar dos veces sus marcas.

Para los grupos sobre componentes de grado $d_0\ge2$ comprobé especialmente la eliminación modular de líneas 95–99. En $G(T,c+aT,1)$, $F_0(c)=G(0,c,1)$ no es nulo porque $X$ no divide a $G$, y $F_{d_0}(a)=G(1,a,0)$ es no nulo por el grado afín. Si alguno es constante sirven sus divisores. En otro caso las parejas de sus raíces complejas son a lo sumo $d_0^2$. Para cada pareja no se anulan todos los $F_i$, pues de otro modo habría un factor lineal. La caja de lado cardinal $d_0^2+1$ contiene una combinación entera $U$ que evita todos esos ceros, porque cada hiperplano excluye a lo sumo una fracción $1/(d_0^2+1)$ de la caja.

La fórmula del producto del resultante interior lo expresa, salvo potencia de un principal fijo, como el producto de $U(c,a)$ en las raíces de $F_{d_0}$ con multiplicidad. Es no nulo en cada raíz de $F_0$. El resultante exterior es un entero no nulo de altura polinómica por tamaño fijo de las matrices. Una raíz común modular anula los determinantes especializados, aun con descenso del grado de $U$, pues toda la imagen se anula en la raíz correspondiente. Para un resultante interior constante se usa su potencia de exponente $\deg F_0$. Los divisores grandes de los principales se pueden excluir también. Solo hay $O_{A,\epsilon}(1)$ primos $>P$ por componente.

En una recta vertical la reducción primitiva sigue sin coeficiente de $Y$, mientras que el de $T$ vale uno. Para $Y=cZ+aX$ se retiran los divisores de los denominadores. Si $T$ coincide al reducir, en el sitio **real** $y$ de la marca se cumple $y\equiv c\bmod r$. Fuera de $y=c$ el numerador no nulo de $y-c$ tiene altura polinómica y por tanto $O_{A,\epsilon}(1)$ divisores $r>P$. Este argumento no exige que la carta racional elegida provenga de una fila real. La marca sí ha de provenir de la clase global de $r$. Los divisores de $X_e Z_e$ cuestan $O_A(1)$ por fila. Queda a lo sumo un sitio de igualdad por fila con a lo sumo $H$ marcas, que se reserva para reintegrarlo. El coste temporal por fila es $O(K+H)=O(K)$.

## 4. De los grupos a (2), (8) y las listas

Sea $\mathcal E$ una familia de $N\ge n^{1-u+\eta}$ parejas distintas, $\eta>0$. Los puntos de (2) son racionales, distintos proyectivamente, con representantes primitivos de altura $\le n^A$, $A\ge1$ fijo y $X_eZ_e\ne0$. Fijamos $0<\epsilon<\min(1/100,\eta/2)$. Para $N_i>n^{0{,}39}$ y $R_i=\lfloor\sqrt{N_i}n^{-\epsilon}\rfloor$, tenemos $n^{0{,}16}\le R_i<P$ eventualmente por $N_i\le s^2$. De (6),
$$
N_{i+1}\ll_{A,\epsilon} N_i n^{-\epsilon},\qquad
\sum_i N_i/N=1+o(1),\qquad
\sum_i \frac{N_i}{N R_i}\ll n^\epsilon/\sqrt N.
$$
Solo se reaplica el procedimiento al resto, sin podas acumuladas sobre una fila ya agrupada. Al final se quitan de las filas restantes solo los primos que dividen $X_eZ_e$. Su vector de frecuencias dividido por $N$ tiene norma $\le n^{0{,}39}\sqrt{s}/N=o(1)$, pues $0{,}39+u/2<1-u$.

Los vectores de frecuencias en cada grupo se normalizan primero por su propio tamaño. Para la etapa $i$ se promedian con pesos $J/N_i$ y se completa por cero. La convexidad de la norma al cuadrado y (4) dan, al volver a dividir por $N$ en la suma global, un coste en norma de a lo sumo
$$
\frac{N_i}{N}\sqrt{4A/u+o(1)}
+\left(\frac{5N_i}{N^2R_i}\sum_{e\ {\rm agrupada\ en}\ i}m_e\right)^{1/2}.
$$
Cauchy al sumar el segundo término da (7), con $\bar m=N^{-1}\sum m_e$ calculada **antes** de las supresiones. Para obtener $\bar m\ll B$ se usa primero la carta $(M_e,z_e,1)$, de altura $\le n$ y sin repeticiones por factorización única. Hay $\le sK$ coordenadas posibles porque $\lambda_{er}=t\bmod r$. Por Cauchy, $\bar m\le B\|V\|_2+O(K)$ para el vector previo al reintegro. Dado que $B n^\epsilon/\sqrt N=o(1)$, para $x=\bar m/B$ queda $x\le C+o(1)\sqrt x$. Se obtiene $x=O(1)$ sin presuponer la cota que se intenta demostrar.

La misma media inicial sirve para toda elección posterior de cartas, luego (7) acota su norma por $\sqrt{4A/u}+o(1)$. Al reintegrar los sitios de igualdad válidos, dos sitios distintos comparten a lo sumo dos terceros primos, y pedir igualdad de índices solo reduce esa cuenta. Para un sitio de grado $\le H$ hay a lo sumo $\binom{\lfloor H\rfloor}2$ filas, con a lo sumo $H$ coincidencias por pareja. La norma al cuadrado añadida como vector separado es $\le2+H^3/N=2+o(1)$ porque $3u/2<1-u$. Por la desigualdad triangular
$$
\big(\sqrt{4A/u}+\sqrt 2\big)^2<24A.
$$
El peor margen relativo es el de $A=1$ y $u=1/e$. Así se prueba (2) con coste final acotado por término y una poda anterior a cualquier selección de listas. También se puede restringir a una selección inicial de marcas. Para $(M_e,c_e z_e-b_eM_e,c_e)$ se obtiene $c_e t+b_e$ eliminando los divisores exigidos. Cualquier factor común inicial divide a $M_e$ y no es $r$. Para $c_e=1$, $|b_e|\le K$, los valores enteros posibles están en un intervalo de longitud $<3K<r$.

Si $N=n^{2u+o(1)}$, se puede fijar $\eta>0$ con margen por $3u-1>0$. En la primera etapa $\rho_0=u-\epsilon+o(1)$. El mayor de los dos coeficientes de (5) es $\frac83(1+\epsilon/u)+o(1)$. Las demás etapas pesan $o(1)$ y se conserva la cota de error anterior. Para $0\le w_r\le1$, el vector que repite $w_r$ en sus $K$ índices tiene norma $\sqrt{K\sum w_r^2}\le B$. Las marcas temporalmente retiradas, incluso las de igualdad, cuestan $O_{\epsilon,b}(K)=o(B)$ en la media. Tomar primero $n$ grande, después $\epsilon$ arbitrariamente pequeño, prueba (8) para las marcas completas. Se conserva la uniformidad en pesos elegidos a partir de las clases, sin reclamar error relativo para pesos de norma pequeña. Al tomar $N=\binom s2$ y $w_r=1$, (1) da la tercera potencia factorial con coeficiente $\sqrt{8/3}$.

### 4.1. Familias pequeñas y puntos repetidos

Cauchy sobre las $J=\sum_r|\Lambda_r|$ coordenadas de las listas, más $O(NK)$ supresiones, da (9). Para (9a) se toman desde el comienzo solo las marcas válidas en listas. Denoto por $m$ su media. Si el mismo punto proyectivo se usa $d_g$ veces, sea $T=N^2/\sum_g d_g^2$. Con una copia de cada punto por capa, la capa $j$ tiene $N_j$ filas y $M_j$ de esas marcas.

Fijado $0<\epsilon<\min(1/100,\gamma/4)$, la repetición del procedimiento hasta quedar $\le n^{4\epsilon}$ filas mantiene $R_i\ge n^\epsilon/2$ en las etapas tratadas. La estimación de (4) solo requería aquí crecimiento como potencia positiva. El coste total de supresión sigue en $O(NK)$ sin reintegro. La suma de la etapa agrupada de la capa tiene norma sin normalizar $O(N_j+n^{\epsilon/2}N_j^{1/4}\sqrt{M_j})$. Para el resto de tamaño $h$ la norma es $\le\sqrt{hM_j}\le n^\epsilon N_j^{1/4}\sqrt{M_j}$ por $h\le\min(N_j,n^{4\epsilon})$. Tenemos
$$
\sum_j jN_j=(N+\sum_g d_g^2)/2,\quad
\sum_j\sqrt{N_j}\ll\sqrt L\,N/\sqrt T,\quad
\sum_j N_j^{1/4}\sqrt{M_j}\ll L^{1/4}N\sqrt{m/\sqrt T}.
$$
La segunda usa Cauchy con $\sum_{j\le N}1/j=O(L)$, la tercera con $\sum M_j=Nm$. Dividir por $N$ y usar Cauchy en el soporte de tamaño $J$ da
$$
m\ll K+\sqrt J+n^\epsilon L^{1/4}\sqrt{Jm/\sqrt T}.
$$
Se absorbe media $m$ y $n^{2\epsilon}L^{1/2}=O(n^\gamma)$, lo que prueba (9a).

### 4.2. Transferencia y dos lecturas que fallarían

En cada fila se pierden por el recorte de (1) a lo sumo $s/(H-2)=O(\sqrt s)=o(K)$ sitios, por unicidad del tercero. Para el número $a_y$ de filas de la familia que pasan por $y$ con $d(y)\le H$, $F=\sum a_y\asymp_b NK$. Cauchy con el peso $d(y)-1$ allí donde $a_y>0$ da
$$
F^2\le W_S\sum_{d\ge2}\frac{a_y^2}{d(y)-1}
\le\frac{W_S}{2}\sum_y a_y d(y)=\frac{W_S}{2}\left(2F+\sum_e m_e\right).
$$
Se usó $a_y\le\binom{d(y)}2$. Las marcas con división prohibida cuestan $O_A(N)$ en total, las válidas fuera de las listas se suman como $U$. Sustituyendo (9) o (9a) se obtienen (10) y (10a).

* La distinción que se levanta en (9a) es la de **puntos asignados**. Admitir repeticiones ilimitadas de una misma pareja rompería la cota de $a_y$. Por ejemplo, con un centro interior común y $s>4$ no hay marcas de (1). Repetir una sola fila $N=n^2$ veces con listas vacías daría por (10a) $W_S\gg NK$, imposible incluso por $W_S\le sn$.
* Para $N=n^{2u-\sigma+o(1)}$, $0\le\sigma<3u-1$ y $\beta$ como en la línea 148, el exponente de $NK^2/B$ es $1-\delta-\sigma$. Con $J\le B^2 n^{-2\beta}$ y $U\le NB n^{-\beta}$ hay ganancia $\beta$ porque $K$ tiene exponente inferior. Si se borrara la restricción sobre $\beta$, la deducción por potencias usaría $\min(\beta,\delta)$. El mismo centro con todas las parejas y $J=U=0$ descarta la ganancia literal para $\beta>\delta$, pues $W_S\le\sum d=O_b(n/L)$. Para $K=o(Bn^{-\beta})$ se toma separación fija del extremo si varía $u$. La aplicación directa de (10) requiere margen fijo entre $\sigma$ y $3u-1$. Si este margen se pierde, aún se obtiene la afirmación en potencias por (10a) con $T=N\ge n^{1-u-o(1)}$ y $\gamma<\beta$ fijo, pues $n^\gamma J/\sqrt N\le Bn^{\gamma-2\beta+o(1)}$.

Con $N=n^{2u+o(1)}$ y $T\ge n^{1-u-2\beta}$, la parte $n^\gamma J/\sqrt T$ es $\le B n^{-\beta+\gamma+o(1)}$, lo que da las potencias estrictamente menores que $\beta$. A la inversa, $W_S\le n^{1-\delta+o(1)}$ implica $\sum_e m_e\ge2F^2/W_S-2F\ge NB n^{-o(1)}$. Para cualquier parte de ese orden en potencia, (9a) obliga a que $\sqrt J$ o $n^\gamma J/\sqrt T$ sea $\ge B n^{-o(1)}$ salvo constantes. Como $\gamma$ es arbitrario se obtiene (10b). Para (2) el coste $NK$ es menor en potencia y se necesitan $\ge B^2 n^{-o(1)}=n^{1-u-o(1)}$ parejas de índices. Las condiciones sobre listas que darían una mejora general siguen abiertas.

## 5. Etiquetas mixtas y los dos grados de determinante

En (11), $N_*=\binom s2$ y cada fila tiene representante entero $Y_e=z_e+j_e M_e$, con $|Y_e|\le b^2 n^v$, $2u\le v\le A_0$ fijo o variable en ese rango, $A_0\ge1$ fijo. Cada marca de (1) tiene $r\nmid M_e$. Su punto $(M_e,Y_e)\bmod r$ y el par $(M_e\bmod r,t-j_e\bmod r)$ se recuperan mutuamente una vez fijados $r,a_r$. Solo para los orígenes adecuados puede interpretarse el último dato como entero sin ambigüedad.

### 5.1. Comprobación de (12)

En el plano $J_R=j(R)$. Para una etiqueta polinómica formal no nula $C$ de grado $d_C>0$, los múltiplos de su homogeneización a la potencia $i$ tienen dimensión $j(R-i d_C)$. La pérdida por escalón es $\le d_C(R+1)$, también para reducciones con factores repetidos y para $d_C>R$. Si el grado excede $R$ basta el nivel cero. En las etiquetas puntuales una traslación entera al punto reducido da los niveles $i+j$ de los monomios. El nivel $\ell$ empezando por uno es al menos $\sqrt{2\ell}-2$ por la cuenta triangular, y por integración la suma de los primeros $h$ es $\ge(2\sqrt2/3)h^{3/2}-2h$.

Cauchy–Binet y Laplace como en §2 suman ambas contribuciones para grupos disjuntos. Después del descuento de factoriales, el logaritmo en base $n$ del determinante dividido por los factoriales es a lo sumo
$$
\left((2u+v-2\rho)/3+o(1)\right) RJ_R.
$$
Al multiplicar la comparación por $2(R+1)/(u J_R^2)$, el coeficiente puntual exacto de la parte principal es
$$
\frac{4\sqrt2(R+1)}{3\sqrt{J_R}}=
\frac83\sqrt{\frac{R+1}{R+2}}.
$$
Para obtener $8/3$ se puede multiplicar toda la derecha por $\sqrt{(R+2)/(R+1)}$, pues la otra suma es no negativa. No hace falta suponer que la energía puntual ya estaba acotada. Los términos lineales cuestan $O(\bar m_{J_R}/R)$ y la parte principal de la derecha pasa a $4(2u+v-2\rho)/(3u)+o(1)$ como en (12). Los errores no dependen de la cantidad de etiquetas ni de sus grados.

### 5.2. Exclusión aritmética anterior a las etiquetas

Para $d_*=\lceil3A_0\rceil$ y $C_0=10(1+A_0)(d_*+1)^3$ considero los racionales $c$ de altura $\le n^{C_0}$ y los primos $S_c\subset S$ donde están definidos y coinciden con la clase. Para $c\ne c'$ el numerador no nulo de la diferencia tiene módulo $\le2 n^{2C_0}$. Como $u>1/3$, hay a lo sumo $D_0=3(2C_0+1)$ primos comunes. Si $h_c=|S_c|>D_1\sqrt s$ con $D_1>\max(2,\sqrt{2D_0})$, Cauchy sobre las incidencias de esos centros con los primos da, para $I$ centros y $V=\sum h_c$,
$$
V^2/s\le V+D_0 I^2\le V+V^2/(2s),\qquad \sum h_c\le2s.
$$
En cada uno se suprimen las filas con ambos extremos en $S_c$. En los sitios $d(y)\le H$ no puede haber $y=c$ y $d_c(y)$ está acotado por los divisores de la diferencia. La suma de $\binom{d_c(y)}2(d(y)-2)$ con $2\le d(y)\le H$ se domina por una constante veces $\sum d_c(y)(d(y)-1)\le h_c sK$. Incluso cobrando dos veces una fila que pertenezca a dos centros se obtiene $O_{A_0,b}(N_*K)$ marcas. Esta poda inicial es común a todos los representantes.

Sea una componente compleja irreducible de grado fijo $d_0$ en el resto. Si su peso máximo $w\ge2v$, §3.2 da $O(P n^\zeta)$ puntos para todo $\zeta>0$. Para $w<2v$ el grado en $Y$ es $\le1$ y $2u d_0\le w<2v$ implica $d_0<v/u\le3A_0$. Con $\le d_0^2$ puntos ya basta. En otro caso los menores de §3.3 dan ecuación entera primitiva de altura $\le n^{C_0}$, ya que el exponente requerido es a lo sumo $(A_0+o(1))d_0(j(d_0)-1)+o(1)$. Esta elección de $C_0$ precede a la de $\epsilon$.

Salvo $X=0$, sin puntos de las filas, $G(0,Y)$ es no nulo. Para **cada** extremo $p$ de una pareja se cumple $G(0,a_p)=0\bmod p$ por las dos congruencias de origen. Si es constante, sus divisores grandes dan $O(1)$ extremos. Si es lineal, los divisores del coeficiente principal originan $O(s)$ filas y el resto de extremos pertenece a $S_c$ con $c$ su única raíz, de altura $\le n^{C_0}$. Para $h_c>D_1\sqrt s$ ya se retiraron todas sus parejas. En el caso restante hay $O(s)$ parejas. Esto verifica (13) sin exigir ningún patrón común de los $j_e$.

### 5.3. Tamaño de los restos, presupuesto y límite

Sea $0<\epsilon<1/200$. Al perder rango en el plano, cada componente pequeña cuesta $O(Pn^{\epsilon/4})$ por (13), y las grandes juntas $O(R^2n^{\epsilon/4})$ por §3.1, usando altura $n^{A_0+1}$ si hace falta absorber $b^2$. El resto es $O((RP+R^2)n^{\epsilon/4})$. Para $R_0=\lfloor n^{u-\epsilon}\rfloor$ es $O(P^2 n^{-3\epsilon/4})\le N_* n^{-2\epsilon/3}$. Para $R_1=\lfloor B n^{-\epsilon/2}\rfloor$ sobre ese resto, es $O(PB n^{-\epsilon/4})\le sB n^{-\epsilon/8}$.

Ambos topes están por debajo de $N_*$ y por encima de $n^{1-u+1/100}$ eventualmente. Sus exponentes sin logaritmos son $2u-2\epsilon/3$ y $(1+u)/2-\epsilon/8$, con margen estricto. Para aplicar $\bar m\ll B$ se completan con filas distintas de la familia **original** hasta el techo del tope, sin conservar ninguna de las adiciones en la nueva poda. La última pérdida es $O(sB^2 n^{-\epsilon/8})=o(N_*K)$. Nada obliga a que los subconjuntos pequeños por sí solos tengan media $O(B)$.

Las funciones de las frecuencias de (11) son convexas y no negativas. En el promedio con pesos $J_R/N_*$ se pone cero en lo no agrupado. En el primer paso el error medio es $O(B/R_0)=o(1)$. El segundo paso completo cuesta $O(n^{-2\epsilon/3}(1+B/R_1))=O(n^{-\epsilon/6})$, por la cota de marcas en el primer resto. El primer término deja $4(v+2\epsilon)/(3u)+o(1)$.

La constante de presupuesto se fija sumando al coste uniforme de los centros una unidad de $N_*K$. Para cada familia de clases y representantes hay finitas podas, y el supremo sobre etiquetas para una dada es finito incluso sin limitar los grados, pues los denominadores son $\ge1$ y el número de marcas es finito. Minimizar ese supremo bajo el presupuesto fijo da una poda anterior a **todas** las consultas. Para cada $\epsilon$ fijo la cota anterior vale uniformemente al crecer $n$. El exceso sobre $4v/(3u)$ tiene límite superior a lo sumo $8\epsilon/(3\inf u)$, de donde (11). Esta operación no intercambia el orden de elección de los representantes y de la poda. Tampoco da un coste por término como el de (2).

### 5.4. De (11) a (16)

Para la unión de curvas y puntos se adjudica a cada marca admisible una sola etiqueta. Cauchy con pesos $\deg C_r$ y Hölder con exponentes $3/2,3$ acotan las dos masas medias por $\sqrt{(4v/(3u)+o(1))J}$ y $(v/(2u)+o(1))^{2/3}Q^{1/3}$. La constante uno indica una curva vacía y no se usa como etiqueta. Se suma $O(K)$ de poda. Esto da (14), y la misma desigualdad de transferencia de §4.2 da (15). Para $J\le B^2 n^{-2\beta}$, $Q\le B^3 n^{-3\beta}$ y $U\le N_* B n^{-\beta}$ se gana $\beta$ en potencia para $0<\beta<\delta$.

En el caso extremo una parte de al menos $N_*B n^{-o(1)}$ marcas requiere grado total $B^2 n^{-o(1)}$ si solo se usan polinomios, o $B^3 n^{-o(1)}$ etiquetas si solo se usan puntos. En los orígenes ordinarios bastan $K$ rectas por primo. Si hubiera menos de $s n^{-\beta}$ primos con evaluación inyectiva en grados $\le K n^{-\beta}$, usar esas rectas allí y un elemento no nulo del núcleo en cada uno de los demás daría $O(sK n^{-\beta})$ de grado, imposible. Con $|j_e|\le K$ el intervalo $[-K,2K-1]$ da $3K$ factores. La cuenta de dimensión sola daría $sK^2 n^{-o(1)}$, inferior a $B^3 n^{-o(1)}$ por el factor $B/K$. Esta última es una cuenta de ternas de datos distintos con repeticiones de sitios permitidas.

Para (16) se etiquetan por puntos todas las supervivientes. Si una terna original de multiplicidad $m\ge(s/K)n^\theta$ tiene menos de $m/2$ supervivientes, su coste completo se carga al doble del borrado. Para las demás, sumando $g^{3/2}$ y dividiendo por $\sqrt{s n^\theta/(2K)}$ queda $O(N_*^{3/2}\sqrt{K/s}\,n^{-\theta/2})=O(N_*B n^{-\theta/2})$. Esto da el ahorro declarado con el sumando $O(N_*K)$ incluso si las marcas retiradas se concentran en pocas ternas.

## 6. Dos sitios distintos en (16a)

Aquí $D=B/K$, $V=N_*B/(s P K)$ y $0<\beta<\delta$, con margen fijo si $u$ varía. Se usan índices ordinarios, $J=J_1J_2\le V n^{-\beta}$ y las celdas de las líneas 341–346, de anchuras $P^2/J_1$ y $b^2P^2/J_2$ en las coordenadas $M_e,z_e$. Hay $O_b(J)$ celdas, incluso con extremos enteros. $V\asymp_b n^\delta/L^{3/2}$ permite $J=1$ para $n$ grande.

En la mitad superior cada fila tiene al menos $K/(2b^2)-O_b(1)$ sitios. Las parejas con sitio y grado mayor que $D n^{\beta/2}$ cuestan
$$
O_b(s^2+N_*B/(D n^{\beta/2}))=o(N_*K)
$$
por (1) sobre $d>H$ y (8) sobre el resto. Los cortes de grado están eventualmente entre 3 y $H$ puesto que $3\delta<u$. Por debajo de $D n^{-\beta}$ se pierden a lo sumo $D n^{-\beta}W_S$ parejas. Si este término alcanza una fracción fija suficiente de $N_*K$, ya tenemos $W_S\gg_b N_*K^2 n^\beta/B$, que basta.

Para la cercanía de dos primos, el intervalo de radio $8b^4P/K$ deja $O_b(sP/K)$ parejas aun usando todos los enteros como segundos candidatos, pues $P/K\to\infty$. Cada una acierta conjuntamente a lo sumo $K$ veces. Aplicado ya el tope de grado, el coste en parejas es $O_b(sP D^2 n^\beta)=o(N_*K)$ por $2u+2\delta+\beta<1$. Quedan $F\gg_b N_*K$ parejas con sus sitios y $M$ marcas. Vale $2F^2\le W_S(2F+M)$.

El número de grupos $(r,M_e\bmod r,t,c_e)$ es $\ll_b s P K J$. Las multiplicidades por debajo de $V n^{-\beta}/J$ cuestan $O_b(N_*B n^{-\beta})$ marcas. Las que superan $D^2 n^{2\beta}$ cuestan lo mismo por (16), pues cada grupo está contenido en una terna exacta original para $Y_e=z_e$ y $K=o(Bn^{-\beta})$. Si quedan $M'$ marcas, $M-M'=O_b(N_*B n^{-\beta})$.

**Diagonal.** Para $y$ fijo en la mitad superior, $t\ge K/(2b^2)-O_b(1)>0$ y
$$
(y-1)/(t+1)<M_e\le(y-1)/t,\qquad
\frac{y-1}{t(t+1)}\le 8b^4P^2/K .
$$
Dado un extremo $p'$, el otro está en un intervalo de longitud a lo sumo $8b^4 P/K$. El espaciado exigido es estricto, así que hay a lo sumo uno. Dos productos distintos de la misma celda difieren en menos de $P^2/J_1$ y la diferencia no nula tiene a lo sumo un divisor primo $>P$. Esto valida el recuento del autor por $p,q,p'$ que da $\le2M$ para la diagonal disjunta. Si $e$ y $f$ comparten un primo, fijarlo, junto con $r$ y el producto reducido, determina el otro módulo $r$, con $O_b(1)$ posibilidades. La cuenta incluye los pares idénticos.

**Comprobación independiente de la misma cota.** En realidad las parejas de un mismo grupo son ya un emparejamiento. Si compartieran $p$, la diferencia de productos sería divisible por $pr>P^2$. En un sitio e índice fijos también forman un emparejamiento las parejas del sitio antes de fijar $r$, por el espaciado. Si sus números por índice son $k_t$, cada pareja ordenada de aristas distintas puede contribuir para a lo sumo un $r$. Por tanto la diagonal disjunta en ese sitio es a lo sumo
$$
\sum_t k_t(k_t-1)\le(d(y)/2-1)\binom{d(y)}2=M_y/2,
$$
donde $M_y=\binom{d(y)}2(d(y)-2)$ cuenta todas las marcas antes del filtro de multiplicidad. Esta verificación da $\sum\nu^2\le R_\beta+M'+M/2$. Basta el $O_b(M)$ de la prueba original y no cambia la potencia.

Por Cauchy, $(M')^2\ll_b s P K J(R_\beta+M)$. Es importante usar $M$ y no solo $M'$ en el coste de la diagonal. Como $s P K J\le N_*B n^{-\beta}$, se absorbe el término con $\sqrt M$ por la desigualdad entre medias. Resulta
$$
M\ll_b N_* B n^{-\beta}+\sqrt{s P K J R_\beta},\qquad
W_S\gg_{b,\beta}\frac{N_* K^2/B}{n^{-\beta}+\sqrt{P J R_\beta}/N_*}.
$$
En la última cuenta se usa $B^2=sK$. El factor inicial es $\asymp_b n^{1-\delta}/L^{3/2}$. La hipótesis $W_S\le n^{1-\delta+o(1)}$ exige $J R_\beta\ge n^{3u-o(1)}$ porque $N_*^2/P=n^{3u+o(1)}$. Las $n^{3u-o(1)}$ llegadas dobles sin el factor $J$ se pueden exigir tomando $J=1$.

El recuento por máximo común divisor es correcto incluso con $z_e=z_f$. El primo $r$ divide las diferencias de productos y orígenes, es único si existe y no divide a ninguno de los dos productos coprimos. El índice módulo $r$ determina a lo sumo un entero en $[0,K)$ y ha de comprobarse en ambas filas. Si $h=(M_e-M_f)/r$, $k=(z_e-z_f)/r$, la diferencia de sitios es $r(th+k)$. Se debe excluir $th+k=0$, verificar los extremos, los grados y el espaciado, y calcular $\nu$ en la población anterior al filtro de multiplicidad.

## 7. Pesos y constantes de (17)–(19)

Como contraste, se puede tomar $g=d\mathbf1_{d\le H}$. La tercera potencia ordinaria de $g$ suma $O(s^2 B)$ al añadir a la factorial los términos de los dos primeros momentos, $O(n)$ por el resto chino y absorbidos ya que $s^2B/n\asymp_b n^\delta/L^{5/2}$. Frente al grado $D'$ de una segunda banda disjunta de masa fija debajo de la raíz, el cruce $\gg_b n/L$ pierde a lo sumo $O(s\sqrt n)$ por (1). Sobre $gD'>0$ hay al menos un acierto fuera de la segunda banda y se puede cargar $D'$ entero al exceso. De ahí que $(\sum gD')^3\le(\sum g^3)(\sum (D')^2)W$ dé la escala $n^{1-\delta}/\sqrt L$ de la ronda 6.

Para los coeficientes vuelvo a la notación del §7 del autor. Sea $\mathcal P$ la familia hasta $\sqrt n$ por encima de $P$, o solo $S$. Sean $D,m,W$ su grado, masa recíproca y exceso. Si $W>n^{0{,}97}$, ambas cotas ya son ciertas para $n$ grande por $1-\delta<0{,}97$. Si $W\le n^{0{,}97}$, en $\Omega=\{D\ge2\}$ se tiene $\sum_\Omega D\le2W$ y
$$
\sum_\Omega D^2=nm^2+O(|\mathcal P|^2+n/P+W)=(1+o(1))nm^2.
$$
Para la banda fija, $m\sim\log b/(uL)$ y $|\mathcal P|=O_b(P/L)$. Para la familia hasta la raíz, $m=\log(1/(2u))+o(1)$ y $|\mathcal P|=O(\sqrt n/L)$. Ambos errores son pequeños en su propia escala.

La identidad subyacente a (19) para pesos reales $c_p$ con $\sum c_p/p=0$ es
$$
\sum_\Omega(\sum c_p I_p)^2
=\sum_p c_p^2\sum_\Omega I_p
 -n\sum_p c_p^2/p^2
 +\sum_{p\ne q}c_p c_q\left(\sum_{y=1}^n I_p(y)I_q(y)-\frac n{pq}\right).
$$
Todas las parejas distintas están en $\Omega$ y cada paréntesis tiene módulo menor que uno. Las dos cotas $2W\max_p|c_p|^2$ y $(\sum_p|c_p|)^2$ dan (19), sin independencia.

Para $0<\xi<b-1$ fijo, sea $S_0=(P,(1+\xi)P]\cap S$, $s_0=|S_0|$ y $X$ su grado. Sean $Y=\sum_{r\in S}(P/r)I_r$, $\alpha=\sum_{p\in S_0}1/p$ y $\beta=P\sum_{r\in S}1/r^2$. El teorema de los números primos y la sumación parcial dan
$$
s_0\sim\frac{\xi P}{uL},\quad
\alpha\sim\frac{\log(1+\xi)}{uL},\quad
\beta\sim\frac{1-1/b}{uL},\quad
\sum_{r\in S}(P/r)^2=P\beta .
$$
Los errores $X-(\alpha/m)D$ e $Y-(\beta/m)D$ tienen pesos centrados y acotados, de norma uno $O_{\xi,b}(P/L+\sqrt n/L^2)$ para la familia mayor y $O_b(P/L)$ para $S$. Sus sumas de cuadrados en $\Omega$ son $O_{\xi,b}(n^{0{,}97}+P^2/L^2+n/L^4)=o(n/L^2)$.

Se puede tomar tolerancia relativa $L^{-1/2}$ en ambos casos. El coste en $D^2$ del desacuerdo de $X$ queda acotado por $L(m/\alpha)^2$ veces la suma de error cuadrático, que es $o(nm^2)$, y análogamente para $Y$. Quitar $D<L^3$ cuesta a lo sumo $2L^3W$. En el resto $D\le(1+o(1))(m/\alpha)X$ y $X\le d$, así que $d>H$ cuesta $O((m/\alpha)^2s^2)=o(nm^2)$. Esta última comparación necesita que el acuerdo de $X$ se haya impuesto antes.

En la parte $\Omega'$ resultante, $X,Y\gg_{\xi,b} L^2$ y $\sum_{\Omega'}D\le(1+o(1))W$. Cada pareja ordenada de $S_0$ pierde como máximo dos unidades del peso $Y$ al imponer un tercero distinto. Los sitios tienen $d\le H$ y cada marca se recupera una sola vez por ordenación. Sale
$$
\begin{aligned}
2\sum_{e\subset S_0,\ |e|=2}\sum_{r\ {\rm marcado}}P/r
&\ge\sum_{\Omega'}X(X-1)(Y-2)\\
&\ge(1-o(1))\frac{\alpha^2\beta}{m^3}
 \frac{(\sum_{\Omega'}D^2)^2}{\sum_{\Omega'}D}
\ge(1-o(1))\frac{m\alpha^2\beta n^2}{W}.
\end{aligned}
$$
La otra dirección usa (8) con $N=\binom{s_0}2=n^{2u+o(1)}$. Su lado superior es $(\sqrt{8/3}+o(1))s_0^2\sqrt{K P\beta}$, donde $P\beta/s\to1/b>0$ permite absorber el error aditivo para $b$ fijo. Al despejar,
$$
W\ge(1-o(1))m\left(\frac{\log(1+\xi)}{\xi}\right)^2
 \sqrt{\frac{3(1-1/b)}{8u}}\ \frac{n^{1-\delta}}{\sqrt L}.
$$
Se toma primero $n$ grande y luego $\xi\downarrow0$. En la banda fija queda (18), y para la familia mayor se toma después $b\to\infty$, obteniendo (17). Para cada $b$ fijo, $bP<\sqrt n$ eventualmente. La uniformidad se conserva por compacidad en $u$ y no se requiere una tasa que permita $b=b(n)\to\infty$.

| $u$ | Coeficiente de (17), factor $n^{1-\delta}/\sqrt L$ | Coeficiente de (18) con $b=2$, factor $n^{1-\delta}/L^{3/2}$ |
|---|---:|---:|
| $1/e$ | $(0{,}30980826,0{,}30980827)$ | $(1{,}34514103,1{,}34514104)$ |
| $0{,}37$ | $(0{,}30313275,0{,}30313276)$ | $(1{,}33359362,1{,}33359363)$ |

Los intervalos encierran las constantes principales, sin estimar la velocidad de los términos $o(1)$. El control usa la serie de $e$ con resto geométrico y la de $\log z$ en potencias impares de $(z-1)/(z+1)$ con resto explícito. Para $1/e$ se usa $\log(e/2)=1-\log 2$.

## 8. Ejemplos, modelo y retornos

**Centros.** Si todas las clases se centran en $c\in[1,n]$, la única contribución a las marcas sin truncar viene de $c$. Alineando su índice, cada $r$ figura en $\binom{s-1}2$ de las $\binom s2$ filas y la energía normalizada es $s(1-2/s)^2$. El recorte de (1) elimina el punto para $s>4$.

En el centro exterior de $b=2$, cada terna de fila y tercero produce el intervalo entero $[rM_e+1,rM_e+n]$, de longitud $n$ y contenido en el intervalo de centros elegido. Se obtiene por promedio $\gg N_*s n/P^3\asymp N_*K/L$ marcas. Toda diferencia positiva entre el centro y un sitio es $<P^4$ para $n$ grande, de modo que no hay más de tres impactos. Reducir el índice del centro módulo $K$ deja los valores de $t-j_e$ en $(-K,K)$, congruentes con $-r\bmod K$, a lo sumo dos por tercero. Por Cauchy la energía sin poda es $\gg K^2/(sL^2)\asymp n^{2-5u}/L$. Dos bloques comparables conservan la cuenta del primero y grado conjunto $\le6$. El ejemplo prueba que hace falta tolerar pérdidas. Por sí solo no da una cota inferior de orden exacto $N_*K$ para el presupuesto óptimo.

En el ejemplo horizontal, las parejas del primer bloque tienen $z_e=c$ y $\gg K$ términos con $t\ge1$. Allí se está por encima de ambos centros. Cada bloque da grado a lo sumo dos por $P^3>n$. Cada tercero del otro bloque acierta en al menos $\lfloor\lfloor P^2\rfloor/r\rfloor$ elecciones del segundo centro para un sitio dado. Queda la misma escala inferior de energía para la etiqueta $Y-c$, sin necesidad de grados altos. El hecho de que los representantes sean ordinarios no suprime esta obstrucción.

**Modelo de (20).** Para cada $q$ primo impar grande, $n=q^{19}$, $P=q^7$ y $K=q^5$, la etiqueta en una posición alta consta de su parámetro y seis coordenadas. Dos parámetros distintos dejan $W\in\mathbb F_q^5$ libre y determinan $U,V,v,w$ al ser no nulos los determinantes $t_2-t_1$ y $t_1t_2(t_2-t_1)$. Un tercer parámetro fija $W$ por Vandermonde y la última coordenada solo impone compatibilidad. Así hay $q^{11}$ sitios altos por etiqueta, $q^5$ por pareja de distintos parámetros y a lo sumo uno por terna. Las parejas del mismo parámetro reciben sitios propios, y al añadir los simples cada etiqueta tiene
$$
q^{11}+(q^6-1)q^5+q^{12}-2q^{11}+q^5=q^{12}
$$
sitios. El total usado consta de $q^{17}$ altos, $(q-1)q^6(q^6-1)q^5/2$ dobles y $(q-1)q^6(q^{12}-2q^{11}+q^5)$ simples, suma inferior a $q^{19}$. El exceso queda en $O(q^{18})$, potencia crítica para $u=7/19$.

En las filas seleccionadas, $t_1,t_2\in A_0$ distintos, $v=0$ y $w$ queda fijado. El número de filas es $N=\binom{|A_0|}2q^{11}$. La escritura del índice $k$ es biyectiva y un tercero de parámetro $t\in B_0$ impone $k_1=u_6/t^2$. En efecto, fijados $t,k$ y los dos parámetros de la fila, las cinco coordenadas del tercero varían libremente. Para cada $w$ y cada vector de cinco coordenadas del primer extremo, el segundo queda determinado por interpolación. Hay $N/q^5$ filas por dato admisible y $|B_0| q^{10}$ datos, de modo que la energía por índice es exactamente $|B_0|$ en la familia completa antes de podar. Con $O(1)$ supresiones por término la masa baja a lo sumo una fracción $O(1/|B_0|)$ y sigue bastando Cauchy sobre ese soporte.

Para el control escalar, las cinco primeras coordenadas en $t$ son el interpolante lineal en los extremos más $(t-t_1)(t-t_2)W$. De ahí la recta de la línea 512. Para $t$ y pendiente fijos, dar $t_1$ determina $t_2$. Dar además la ordenada en el origen impone una ecuación lineal no nula en los datos de las filas, luego una recta procede de a lo sumo $q^{11}$ filas. Dos rectas diferentes comparten a lo sumo $q^4$ etiquetas. En $N'\ge q^{12}$ filas el promedio de etiquetas comunes es a lo sumo $|B_0|(q^4+q^{16}/N')\le2K$, incluyendo parejas idénticas. En la familia completa cada etiqueta de $B_0$ aparece en $N/q$ filas, dando energía escalar $|B_0|/q$. Se separan así las dos energías. La construcción no suministra una asignación de clases de enteros para módulos primos distintos ni recoge las demás propiedades de Fourier de la versión original.

**Retornos.** En B-105 se parte de dos parejas disjuntas activas en la misma raíz. La posición opuesta, cuando pertenece al intervalo, difiere de cada regreso por un múltiplo del producto de la otra pareja y pierde las cuatro etiquetas por $P^3>n$. El control en promedio del segundo retorno no impone dos etiquetas nuevas. En (2) las filas se cuentan sin raíz previa y se permite cambiar el origen, pero con hipótesis de cardinal. Tampoco se obliga a un grado pequeño en una de seis posiciones prescritas de una única progresión del ejemplo de B-104. No encontré que se usara una transferencia entre estos experimentos.

## 9. Verificación y límites

Usé Python 3.12.14 desde la raíz de la copia, sin modificar fuentes. Los comandos siguientes se repitieron también con `-O` detrás de `-B`, cotejando los códigos y las salidas byte a byte.

```sh
python3 -B research/packets/incidencias_altas/verificar.py
python3 -B research/packets/incidencias_altas/verificar.py --extenso
python3 -B research/packets/incidencias_altas/verificar.py --self-test
python3 -B research/reviews/lectura_incidencias/control.py
python3 -B research/reviews/lectura_incidencias/control.py --self-test
```

Los recorridos positivos dieron código 0 y `CONTROL_OK`. Los dos negativos dieron código 10 y `VIOLATION:` en ambos modos. Los SHA-256 de las salidas, con salto final, fueron los siguientes.

| Recorrido | SHA-256 |
|---|---|
| Autor, normal | `2fbcea7b199147ba9036d27bebb2aa0d34d905f7544354d74f3b848ecb4436ed` |
| Autor, extenso | `9a655d4466ce234a16d99343f7407dc8c35dea3827d767cd19c72f1ae2da919d` |
| Autor, negativo | `5c61f9579d3b69130a4b86577a08dfebe1ea575cfffc4e4dcb419bafd2ae2e2b` |
| Revisión, normal | `48982fc9ba700f491b85faca65f0c91b768e1ac813dfbd7cdbf43f99229a92ff` |
| Revisión, negativo | `5837d42326d550dee17f3be1382bb96114ed32c28925d83b6284eed15276079a` |

### 9.1. Controles del autor

Coinciden los 56 determinantes separados y 30 mixtos, los 2.083 menores separados del normal y 20.057 del extenso, y los 2.502 mixtos. Se recuperaron los 3.231 y 17.817 perfiles, 5.547 y 31.890 marcas, 35.005 y 188.236 parejas con sitio y los tres extremos en cada recorrido. Coinciden los 558 y 186 aciertos seleccionados de centros exteriores, 95 del ejemplo horizontal, 4.096 composiciones en capas, 68 rangos y 26 traslados. Las dos cuentas de sitios especiales dan `(204,30,2,0)` y `(204,6,0,2)`. En el modelo reducido se obtienen 12.500 y 336.140 ternas. En cinco coordenadas se recorren 3.125 sitios para $q=5$ y 50.421 adicionales para $q=7$. Las cuentas de rectas para $q=5,7,11,13$ confirman los cuatro cocientes escalares. El negativo del autor une dos pendientes distintas y da `VIOLATION: valoración por pendiente 11 2 3 9`.

Se ejecutó también `python3 -B research/packets/NOMBRE/verificar.py` con y sin `--self-test` y ambos modos de Python para los cuatro antecedentes de la línea 551. Se obtuvieron códigos 0 y 10, respectivamente para el recorrido normal y el negativo. En `intercaladas` se reprodujeron 21 casos y 2.004 válidos de 3.256, en `recortefila` los 284 rangos y 17 testigos, en `paseos` los 1.084 casos y 18.306 válidos, y en `simultaneos` los 1.024 grafos y 252 sumas. Los negativos detectaron persistencia falsa, grado frente a fibra, cuarto choque obligatorio y ocho parejas comunes frente a nueve.

El verificador del autor acredita los ensayos descritos. En particular, el control por capas usa una aproximación inferior a la suma de raíces y no certifica por sí solo esa desigualdad real. El ejemplo de las siete etiquetas en (16a) no realiza los umbrales asintóticos. La cuenta modular en las filas de cinco coordenadas no enumera $q^{17}$ posiciones. Estas limitaciones no afectan a las pruebas anteriores.

### 9.2. Control independiente

El archivo [control.py](control.py), SHA-256 `51645caa863389b744a5a16978b1408e0ebde6891440f9a1b12bdc0862d617a2`, usa solo la biblioteca estándar y no importa ni lee el programa de producción.

* Calculé menores como coeficientes del producto exterior de las filas. En $Y^2=p^2 XZ$ usé dos bases racionales, una de las cuales deja de ser base módulo $p$, sobre puntos proyectivos con denominador variable. Hubo 24 matrices, 7.596 menores y 42 grupos con ganancia estrictamente positiva. En el plano usé nodos de Newton con segundas coordenadas de ambos signos, tres primos simultáneos, recta, recta al cuadrado, parábola y polinomio de grado superior al de evaluación. Hubo 2.448 distribuciones por tamaños y 13.650 menores examinados en los repartos mixtos elegidos, con un caso de valoración global exacta.
* El negativo omite la hipótesis $T\nmid G\bmod p$. Para $p=13$, $R=4$, $G=Y^2-13^2XZ$, los nueve puntos $(a^2,13a,1)$, $1\le a\le9$, se reducen todos a $Y=0$. Los monomios no divisibles por $Y^2$ dan, salvo orden, las potencias $a^j$ de 0 a 8 multiplicadas por 13 en las columnas impares. El determinante tiene valoración 4 por Vandermonde, inferior al $9^2/4-9=45/4$ de aplicar erróneamente (3). La salida es `VIOLATION: factor doble admitido 13 4 4 45/4`.
* Se ensayaron 6.208 rectas sobre fibras de $(Y-X-A)(Y-2X-B)=m$, con seis reducciones en las que aparecen factores y trece especializaciones con descenso de grado del polinomio auxiliar en una raíz. También se ensayaron 60 listas de monomios en cúspides $Y^a=X^b$, con pesos a ambos lados de los empates y en ellos, y 134 wronskianos iniciales por derivación directa.
* En doce asignaciones enteras para $P=64$, $n=80.000$, contrasté la cuenta por ternas con los grados obtenidos al recorrer clases. Hubo un sitio extremo, 194 marcas con divisor prohibido para una de las cartas, 8.250 comparaciones de representantes enteros, 1.245 marcas en el ensayo de reintegro, 48 subfamilias y 48 controles exactos de (19). En la extracción finita de la desigualdad ponderada hubo 15 sitios contabilizados entre los ensayos, usando tolerancia $1/2$, $X\ge2$ e $Y\ge4$. Sobre cuatro centros racionales de cónicas de peso bajo se ensayaron dos divisores prohibidos de denominadores, 159 representantes y 111 marcas cobradas.
* Para $P=20.000$, $n=470.000.000.000$, $b=3/2$, se usaron siete primos de la banda, el índice 387 y tres parejas en una celda. Dos recuentos, uno por ternas y otro por división modular fila a fila, coincidieron en 80 combinaciones de asignación, anchuras y cortes de multiplicidad. Con el tercer primo 20.011 se obtuvieron 36 marcas, dos pares ordenados diagonales y cuatro en sitios diferentes para la primera configuración con $J_1=J_2=1$. Cambiar en $-20.011$ el centro de una pareja dio nueve marcas, ninguna diagonal y seis pares en sitios distintos. Se ensayó la coincidencia exacta de orígenes y la separación al estrechar las celdas. Las ventanas de multiplicidad son finitas de prueba, sin exigir la ley de tamaños de $S$.
* Para (20) se calcularon rangos de las aplicaciones lineales en las 17 variables del modelo y en las 16 tras imponer $v=0$. En 32 particiones para $q=5,7,11,13,17$ hubo 3.242 controles de fibras, 920 de la ecuación de recta y 110 del índice prefijado. Son verificaciones de rangos de dimensión pequeña y de las cuentas algebraicas deducidas de ellos.

Las salidas ordinarias de revisión tardaron 2,13 s y 1,61 s en los modos normal y optimizado en una ejecución local. El tiempo depende de la carga. Comprobé también

```sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/incidencias_altas --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_incidencias --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
git diff --check
```

Ambas compuertas dieron `PASS` sin errores ni avisos. La primera incluyó el recibo del autor. La segunda fue estática, sin recibo propio. No se usó manifiesto de constantes. Las ejecuciones reales constan arriba.

En la copia de revisión, `python3 -B tools/check_public.py` dio control local correcto con 2.148 archivos, 406 módulos, 216 lemas y objetivos, 85 investigaciones y 5 reservas. `git diff --check` terminó con código 0. Para los dos ficheros sin añadir, `git diff --no-index --check /dev/null RUTA` terminó con código 1 por la diferencia, sin mensajes de espacios en blanco. La copia mantuvo `0460aaaf38e83fa220afb39c5e26e0c93ce6bb09` y 62/8/101. El contraste con `main` en `6bba1c0fece5fdf36f6f8093c96d4c1c8b3a6dfd`, 64/9/103, mostró cambios de estado en B-225 y B-226 y ninguna variación en la ficha, reserva, relevo ni fuentes de B-218 o en los otros controles repetidos. No había remoto configurado. No se modificaron fuentes revisadas, no se hizo commit y no se ejecutó Lean. Se trata de revisión escrita y ensayos finitos. La integración corresponde al orquestador.

## 10. Aplicación al problema y relevo

En Erdős 688 cada primo $n^c<p\le n$ aporta una clase. Si $c\le u$, para $n$ grande las dos familias de (17) y (18) están disponibles, y el exceso total domina sus excesos para cualquier elección entera, con o sin cobertura. Para la familia total se tiene $\sum D=n-h+W$, con $h$ el número de huecos. Una cota inferior de $W$ solo fuerza huecos al compararla con la capacidad disponible. Las dos expresiones obtenidas aquí son $o(n/\log n)$, incluso en $u=1/e$. La mejora condicional en potencia por (16a) con $\beta<\delta$ fijo y margen fijo también es sublineal. No se excluyen coberturas en el corte crítico ni se resuelven las partes I o II. Se conserva la cota general $\limsup\varepsilon_n\le1/e$.

Queda sin contrastar por una prueba universal el tope de $R_\beta$ que permitiría ganar potencia. Tampoco se verificaron la optimalidad de los coeficientes, la validez fuera del intervalo de $u$ declarado ni propiedades de Fourier del nuevo modelo. La primera comprobación que propongo es fijar $\beta=\delta/4$ y $J_1=J_2=\lfloor n^{\delta/8}\rfloor$, admisibles porque $J\asymp n^{\delta/4}$ y $V n^{-\beta}\asymp_b n^{3\delta/4}/L^{3/2}$. Se buscaría una cota $O_b(N_*^2 n^{-2\beta}/(P J))$ para el recuento por parejas de filas disjuntas, conservando el índice **entero**, los dos extremos del intervalo, la condición $th+k\ne0$ y el filtro de multiplicidad. La unicidad del candidato $r$ para cada pareja de filas solo da $O(N_*^2)$ y el argumento de espaciado a sitio fijo no controla sitios distintos.
