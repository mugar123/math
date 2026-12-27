# B-232 · Grupos de cinco primos en una segunda dirección

**Autor y alcance.** Orquestador, rama local r20/cinco_primos. Reserva sobre aabd0dbbd7db06d9d6ca693ae0bdbea6e9b7d228, copia 83459a3856e55d4c83e29c9d3518f68541edfb3d, versiones 66/9/106. Prueba escrita para revisión. El antecedente es [B-218, §§1–6](../incidencias_altas/informe.md) con su [revisión independiente](../../reviews/lectura_incidencias/informe.md).

**Pregunta y primer ensayo.** Para una clase por primo de $(n^u,bn^u]$ sin exigir cobertura, ¿se puede ahorrar una potencia en el número de parejas que llegan al mismo índice con los mismos productos reducidos? El primer intento fue fijar el primo común, escribir los dos sitios en su progresión y usar las celdas que restringen el tamaño de las dos parejas. Se consideraría suficiente para cerrar este encargo una condición simultánea nueva que implicase una mejora de potencia al refutarla. Hay que separar el caso de sitio repetido, los centros, la coincidencia de etiquetas activas y la compatibilidad con el ejemplo sobre un cuerpo finito.

**Resultado.** Una concentración en la potencia crítica obliga a poder organizar una gran parte de las marcas de B-218 en grupos con dos reglas de congruencia a la vez. Dentro de cada fila de un grupo se conserva la igualdad original del producto. Entre filas se impone la igualdad del producto desplazado para los primeros miembros. Los sitios son todos distintos. Dos filas del grupo no pueden compartir siquiera un primo auxiliar distinto del primo común, aunque se cuenten **todos** los primos que aciertan en sus sitios. Se pueden usar casi todos los desplazamientos sobre una misma selección inicial. El argumento no da un ahorro de potencia incondicional.

## 1. Enunciado

Fijemos $1/e\le u\le0{,}37$, $1<b<2$ y $0<\beta<\delta/12$, donde
$$
 P=n^u,\quad \delta=(3u-1)/2,\quad S=\{p\text{ primo}:P<p\le bP\},
 \quad s=|S|,\quad N=\binom s2,\quad
 K=\left\lceil n/P^2\right\rceil,\quad D=\sqrt{s/K},\quad B=KD.
$$
Usaré $M_*=NB$, $s\asymp P/\log n$, $D\asymp n^\delta/\sqrt{\log n}$.
Para las clases arbitrarias $a_p$ sean $L_y=\{p\in S:y\equiv a_p\bmod p\}$, $d(y)=|L_y|$ y
$W_S=\sum_{y=1}^n(d(y)-1)_+$. Una marca es $(y,r,e)$ con $r\in L_y$ y $e=\{p,q\}\subset L_y\setminus\{r\}$. Si $M_e=pq$, $S_e=p+q$ y $z_e\in[1,M_e]$ es la solución simultánea de las clases, el índice $t=\lfloor(y-1)/M_e\rfloor$ cumple $y=z_e+tM_e$ y $0\le t<K$. Usamos un entero positivo $\ell\ge2$ y dos enteros positivos $J_1,J_2$ con
$$
 J=J_1J_2,\qquad J\ell^2\le D n^{-12\beta},\qquad
 c_e=\left(\left\lfloor J_1 M_e/P^2\right\rfloor,
 \left\lfloor J_2 z_e/(b^2 P^2)\right\rfloor\right).
 \tag{1}
$$
Hay $O_b(J)$ celdas. La hipótesis de interés es
$$
 W_S\le n^{1-\delta+\beta}.                                    \tag{2}
$$

**Teorema.** Si (2) vale y $n$ es suficientemente grande, existen al menos
$$
 c_b M_* n^{-2\beta}/\ell                                       \tag{3}
$$
listas de $\ell$ marcas, sin repetir ninguna marca entre listas. La primera marca de cada lista se denomina raíz. El factor $c_b>0$ puede sustituirse por una constante positiva dependiente de los parámetros fijos. Las listas tienen las siguientes propiedades.

1. Cada sitio está en $[n/2,n]$, con $D n^{-2\beta}\le d(y)\le D n^\beta$ y sin dos primos de $L_y$ a distancia $\le8 b^4P/K$. En una lista se fijan $r,t,c_e$ y $M_e\bmod r$, luego también $z_e\bmod r$. Sus sitios son distintos. Para dos marcas diferentes de la lista, $e\cap L_{y'}=e'\cap L_y=\varnothing$. Se permite que $L_y,L_{y'}$ compartan, además de $r$, un primo ajeno a las dos parejas.
2. **Cada** par ordenado de dos miembros distintos de la misma lista pertenece al recuento $R_{3\beta}(J_1,J_2)$ de [B-218, §6.5](../incidencias_altas/informe.md), con los filtros y multiplicidades de allí.
3. Sea $\Theta$ cualquier intervalo de $\lfloor P\rfloor$ enteros consecutivos. Para todo $\theta\in\Theta$ salvo $O_{b,u,\beta}(P n^{-\beta})$ excepciones se pueden dividir **todas salvo una fracción $O_{b,u,\beta}(n^{-\beta})$** de las mismas listas en grupos de tamaño al menos
$$
 k_0=\frac{D n^{-10\beta}}{J\ell^2}.                              \tag{4}
$$
En cada grupo se fijan $r,t,c_e$ para todas las marcas. Para las raíces del grupo se fijan además, módulo $r$, los dos datos
$$
 (p+\theta)(q+\theta),\qquad z_e-t\theta S_e.                   \tag{5}
$$
Los productos originales de las raíces son distintos módulo $r$. Para cualesquiera dos marcas de **listas distintas del grupo** se tiene $L_y\cap L_{y'}=\{r\}$. En particular todos los sitios del grupo son distintos. Todos los productos en una misma celda satisfacen $|M_e-M_f|<P^2/J_1$ y $|z_e-z_f|<b^2P^2/J_2$. Por tanto $|y-y'|<tP^2/J_1+b^2P^2/J_2$.

La elección de listas y raíces puede hacerse antes de consultar el intervalo o el desplazamiento. La partición en grupos puede cambiar con $\theta$. Son uniformes los costes de las excepciones en los parámetros de (1) y en la posición del intervalo. Pueden pedirse varios intervalos por separado. El desplazamiento cero es necesariamente excepcional si está incluido y $n$ es grande.

Por ejemplo, con $J=1$, $\ell=2$ cada lista es una coincidencia original de cinco primos. Si $W_S\le n^{1-\delta+o(1)}$, se exigen grupos con $n^{\delta-o(1)}$ listas para casi todo desplazamiento, en el sentido de (3)–(4) con $\beta$ arbitrariamente pequeño. Incluso con $J=1$, $\ell=n^{\delta/4+o(1)}$ se exigen grupos de $n^{\delta/2-o(1)}$ listas. Aquí y en lo que sigue un límite de potencia se obtiene primero para cada pérdida fija y luego por diagonalización.

## 2. Selección de marcas

Escribo los ingredientes de B-218 usados en la prueba, para precisar la poda y el origen de las escalas. Con $H=2\sqrt s$,
$$
 \sum_{d>H} d^2\le 2s^2,\qquad
 \sum_{d\le H}d(d-1)(d-2)\ll s^2 B.                              \tag{6}
$$
La primera cota usa que dos sitios distintos comparten a lo sumo dos primos, pues $P^3>n$. Si hay $j$ sitios excluidos de masa $v$, entonces $v^2/s\le v+2j^2\le v+v^2/(2s)$, luego $v\le2s$. La segunda es B-218 (8) con pesos uno y todas las $N$ parejas. La versión de (2) de aquel trabajo para las coordenadas $(M_e:z_e:1)$ permite retirar $O_b(NK)$ marcas para que, entre las restantes, el número $G^0_{r,t}$ con $r,t$ fijos cumpla
$$
 \sum_{r,t}(G^0_{r,t})^2\le24N^2.                               \tag{7}
$$
En efecto $N\ge n^{1-u+\eta}$ para $\eta=1/100$, se puede tomar altura $n$ y el índice se lee como entero porque $K<P$. Tanto (6) como (7) se aplican antes del filtrado por celdas. La parte de (7) que se utiliza será estable al pasar a subconjuntos.

Contemos parejas por sitio en la mitad superior. Hay $\gg_b NK$ incidencias por las longitudes de las progresiones. Los grados hasta $D n^{-2\beta}$ cuestan $\le D n^{-2\beta} W_S=o(NK)$ por (2). Los superiores a $D n^\beta$ cuestan $O(s^2+s^2B/(D n^\beta))=o(NK)$ por (6). Dentro del resto, los sitios que tienen dos primos demasiado cercanos cuestan $O_b(sP D^2n^{2\beta})=o(NK)$. En efecto hay $O_b(sP/K)$ parejas cercanas, cada una acierta a lo sumo $K$ veces y $2u+2\delta+2\beta<1$. Quedan $\gg_b NK$ parejas con sitio admisible. Cada una aporta al menos $D n^{-2\beta}-2$ marcas. El total $m_0$ satisface
$$
 M_* n^{-2\beta}\ll_b m_0\ll_b M_*.                              \tag{8}
$$

Para verificar la pertenencia exacta a $R_{3\beta}$ hacemos el filtro de multiplicidad con la **población original de ese recuento**, más amplia en grados. La condición $J\le V n^{-3\beta}$, $V=(s-1)D/(2P)$, se sigue de (1) para $n$ grande. En grupos originales $(r,t,c_e,M_e\bmod r)$ de multiplicidad menor que $V n^{-3\beta}/J$ se pierden $O_b(s P K V n^{-3\beta})$ marcas. Para los de multiplicidad superior a $D^2 n^{6\beta}$ se pierden $O_b(NK+M_* n^{-3\beta})$ por B-218 (16) aplicada a la terna sin celda, cuya multiplicidad es mayor o igual. Ambas pérdidas son $o(m_0)$. Retiramos también las marcas de la poda (7). Quedan $m\asymp m_0$ marcas, agrupadas por los cuatro datos originales. Hay a lo sumo $O_b(s P K J)$ grupos. No volvemos a imponer los umbrales de multiplicidad después de las retiradas.

## 3. Construir listas sin que una pareja activa alcance el sitio de otra

### 3.1. Diagonal

Para $y\ge n/2$, todas las parejas activas en $y$ con índice $t$ tienen sus productos en un intervalo de longitud
$$
 \frac{y-1}{t(t+1)}\le \frac{8b^4 P^2}{K},\qquad
 t\ge\frac{K}{2b^2}-O_b(1).
$$
Fijado un extremo $p$ de una pareja, los extremos posibles restantes están por ello en un intervalo de longitud $\le8b^4P/K$. En un sitio que cumple el filtro de separación, a lo sumo uno de ellos está presente. Así, fijados $y$ y $t$, las parejas que aportan marcas forman un emparejamiento, aun sin usar el producto reducido.

Sean $v_{g,y}$ las multiplicidades tras el §2, para los grupos originales $g=(r,t,c_e,M_e\bmod r)$. La diagonal cumple
$$
 \sum_{g,y}v_{g,y}(v_{g,y}-1)\le 2m_0.                          \tag{9}
$$
Dos parejas distintas en el mismo sitio con el mismo índice son disjuntas. Dados $p,q,p'$ en $L_y$ hay a lo sumo un $q'$ para el índice de la primera pareja. Además $M_e-M_f$ es no nulo por unicidad de la factorización y tiene módulo $<P^2$ por la cota del intervalo cuando $n$ es grande. Solo un $r\in S$ puede dividirlo. El número de elecciones ordenadas de $p,q,p'$ es $d(y)(d(y)-1)(d(y)-2)$, el doble de las marcas de ese sitio antes de la poda. Esto prueba (9).

Por Cauchy, el número de celdas no vacías $(g,y)$ es al menos $m^2/(m+2m_0)\gg m_0$. Conservar una marca por celda mantiene una proporción positiva. Los sitios son ahora distintos dentro de cada grupo original.

### 3.2. Prohibir las incidencias cruzadas

En un grupo original las parejas son disjuntas. Si compartieran un primo, el producto módulo $r$ determinaría el otro extremo módulo $r$ por ser ambos distintos de $r$. Los elementos de $S$ son distintos módulo $r$ pues $(b-1)P<r$. Una misma pareja e índice determina un único sitio.

Trabajemos con cualesquiera $h$ marcas restantes de ese grupo, en sitios distintos. Sobre estos vértices se pone una arista si algún extremo de la pareja de uno acierta en el sitio del otro. El conjunto $A$ de extremos tiene tamaño $2h$. Para $d_i'=|L_{y_i}\cap A|$, como los sitios ya comparten $r$ y $r\notin A$,
$$
 \sum_{i=1}^{h}\binom{d_i'}2\le\binom{2h}2,\qquad
 \sum_{i=1}^h d_i'\le h+2 h^{3/2}.                              \tag{10}
$$
La segunda desigualdad se deduce por Cauchy. Cada arista cuesta al menos una incidencia, pues cada extremo corresponde a una pareja única. Hay un conjunto independiente de tamaño $\ge h/(3+4\sqrt h)\ge\sqrt h/7$. En efecto, ordenar al azar los vértices y tomar cada vértice anterior a todos sus vecinos da media $\sum_i(1+\deg i)^{-1}$, y se aplica Cauchy. Las mismas cotas se aplican al resto.

Por tanto mientras haya al menos $49\ell^2$ marcas se puede extraer una lista de $\ell$ que cumple 1–2. Se pierden a lo sumo
$$
 O_b(s P K J\ell^2)=o_b(M_* n^{-2\beta})
$$
marcas en los restos por (1). Esto da (3). Se designa una raíz arbitraria por lista antes de elegir $\theta$.

## 4. Proyectar las raíces

Sean $T$ el número de listas y $G_{r,t,c}$ las cantidades por $(r,t,c_e)$. Por (7), $\sum G_{r,t,c}^2\le24N^2$. Basta trabajar con
$$
 G=G_{r,t,c}\ \ge\ \frac{P D n^{-4\beta}}{J\ell}.               \tag{11}
$$
De hecho las clases menores reúnen $O_b(s K P D n^{-4\beta}/\ell)=O_b(T(\log n)n^{-2\beta})$ listas por (3). Se pueden quitar de modo definitivo antes de dar (3), reduciendo la constante. El argumento solo precisa la poda para la cota superior de energía que damos más adelante. La construcción de los grupos también funciona sin esa cota superior.

### 4.1. Varianza sobre una dirección común

Dentro de una clase $(r,t,c)$ las raíces tienen parejas distintas. Sea $g_{\theta,x}$ el número que verifica $M_e+\theta S_e=x\bmod r$. La igualdad entre dos de estas expresiones para parejas distintas ocurre como mucho una vez al variar $\theta$ en el cuerpo de $r$ elementos. Si coinciden las dos sumas y los dos productos, las parejas son las mismas por el polinomio cuadrático mónico y la distinción de primos módulo $r$. Si solo coinciden las sumas, no hay solución. En particular
$$
 \sum_{\theta\bmod r}\sum_{x\bmod r}
       \left(g_{\theta,x}-G/r\right)^2
 \le rG+G(G-1)-G^2=(r-1)G.                                     \tag{12}
$$
El cambio de $M_e+\theta S_e$ a $(p+\theta)(q+\theta)$ suma $\theta^2$, común. La condición de la segunda coordenada en (5) es automática por $z_e+t M_e\equiv a_r$.

En $\Theta$ no se repite ningún residuo módulo $r$. Sumando (12) en las clases, la varianza total para un mismo $\theta$ es $\le T n^\beta$ salvo $O_b(P n^{-\beta})$ excepciones. En una clase, si $g=g_{\theta,x}$ no está entre $\mu/2$ y $2\mu$, donde $\mu=G/r$, entonces $g\le 2(g-\mu)^2/\mu$. Por (11), en tales grupos se pierden para cada $\theta$ bueno a lo sumo
$$
 O_b(T J\ell n^{5\beta}/D)=O_b(T n^{-7\beta})
$$
listas. Para asegurar que las raíces de cada grupo tengan productos originales distintos, hay que excluir las listas cuyo $r$ divide a $\theta$. En un intervalo alejado del origen los desplazamientos afectados pueden ser distintos según el primo. Calculamos el coste **por listas**.

### 4.2. Excepciones dependientes del primo

Para cada lista existe a lo sumo un $\theta\in\Theta$ con $\theta\equiv0\bmod r$. Sumando sobre listas y usando $P>n^{2\beta}$, hay $O(n^\beta)=O(P n^{-\beta})$ desplazamientos para los que ocurre en más de $T n^{-\beta}$ listas. En los demás se retiran solo las listas afectadas. Ahora dos raíces de igual producto desplazado no pueden tener el mismo producto original. En caso contrario tendrían también la misma suma, prohibida por la prueba de (12).

### 4.3. Conflictos entre listas

En una clase $(r,t,c)$ se llama conflicto a un par ordenado de listas distintas que tienen, en sendos sitios, algún primo común además de $r$. Para una primera lista hay a lo sumo
$$
 \ell\,(D n^\beta)\,K\,(D n^\beta)
      =\ell s n^{2\beta}                                      \tag{13}
$$
segundas listas en conflicto. En efecto elegimos uno de los $\ell$ sitios y uno de sus primos $r'\ne r$. La segunda lista debe tocar la progresión de intersección de las clases de $r,r'$, que tiene a lo sumo $K$ sitios. En uno de ellos, fijados $r,t$, hay a lo sumo $D n^\beta$ marcas posibles por el emparejamiento del §3.1. Cada una pertenece a una sola lista. El argumento incluye la repetición del mismo sitio. La estimación sería peor si se contasen todas las parejas del segundo sitio.

Por (12), o directamente por la comparación de las dos expresiones lineales, un conflicto sobrevive dentro de un mismo grupo desplazado para a lo sumo un $\theta\in\Theta$. Por tanto salvo $O_b(P n^{-\beta})$ desplazamientos, el número total de conflictos que sobreviven es $\le T\ell n^{3\beta}$. Quitamos las listas con más de $\ell n^{4\beta}$ vecinos en conflicto en su grupo, a lo sumo $T n^{-\beta}$ listas.

Se colorea por el algoritmo voraz el grafo de conflictos restante en cada grupo desplazado. Bastan $2\ell n^{4\beta}$ colores. Se descartan las clases de color de tamaño menor que (4). Cada grupo antes de quitar conflictos tenía $g\ge D n^{-4\beta}/(2bJ\ell)$, luego se descartan por este motivo a lo sumo $2\ell n^{4\beta} k_0\le 4b n^{-2\beta}g$ listas por grupo. Las clases de color conservadas satisfacen 3. Sumando las pérdidas se concluye la prueba.

## 5. Qué excluye el teorema y qué sigue pendiente

Sea $\mathcal A_\theta$ el número máximo de listas que se pueden empaquetar en grupos con las propiedades 1–3 y umbral (4) para un desplazamiento fijo. Solo se exige que no se repitan marcas entre listas. Si en un intervalo de longitud $\lfloor P\rfloor$ al menos $P n^{-\beta/2}$ desplazamientos tienen
$$
 \mathcal A_\theta < M_* n^{-3\beta}/\ell,
$$
entonces $W_S>n^{1-\delta+\beta}$ para $n$ grande, por (3). En particular basta excluir la existencia de cualquier grupo de la anchura (4) para cada uno de esos desplazamientos. La prueba de incompatibilidad pendiente trata simultáneamente muchas coincidencias de cinco primos en **sitios distintos**. No basta con refutar la condición para $\theta=0$.

También se puede trabajar con la suma de coincidencias de raíces. En cada $\theta$ bueno hay $\gg_b T k_0$ pares ordenados de raíces distintas de un grupo. A lo largo de $\Theta$ ningún par de raíces marcadas se repite y la cantidad total $Z$ de tales pares satisface por (3), (4) y (7)
$$
 P M_* D n^{-12\beta}/(J\ell^3) \ll_b Z\le 24N^2.
$$ Con $J=1$, $\ell=2$ y $\beta$ arbitrariamente pequeño esto exige $n^{4u-o(1)}$ pares ordenados cuando $W_S\le n^{1-\delta+o(1)}$. Las raíces llevan el primo y el sitio como datos. No he probado que correspondan a ese número de pares diferentes de productos sin las marcas.

**Límites y siguiente ensayo.** La varianza (12) sola es compatible con que todos los sitios compartan otro primo. La estimación (13) usa el índice común, la separación entre los primos de cada sitio y las longitudes de las progresiones para excluir ese caso en una dirección típica. No excluye que los dos sitios de una lista compartan un primo adicional inactivo. Un primer paso más fuerte sería probar que en muchas direcciones con $J=1$, $\ell=2$ son $o(M_* n^{-3\beta})$ las listas que tienen $k_0-1$ compañeras con los datos (5) y sin etiquetas compartidas fuera de $r$. Para ello, en la progresión de $r$ se puede anotar para cada lista el entero
$$
 (y-y')/r=t(M_e-M_f)/r+(z_e-z_f)/r.
$$
Los dos coeficientes del lado derecho son enteros. La proyección usa el producto de la raíz junto con la suma de sus factores. El paso pendiente es aprovechar la restricción simultánea sobre las otras $\ell-1$ marcas. El teorema es una condición necesaria en el régimen crítico de una banda. Una mejora pequeña de la potencia en esa banda seguiría sin dar una pérdida lineal ni una mejora de $1/e$.

## 6. Comprobaciones y procedencia

* La [prueba de B-218](../incidencias_altas/informe.md) tiene SHA-256 `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d`. Reproduje los cálculos del [autor](../incidencias_altas/verificar.py) y del [revisor](../../reviews/lectura_incidencias/control.py) con resultado `CONTROL_OK`. Para (6) y (7) importa que el coste en (2) de B-218 se pague **una vez por término**. En la prueba de (8) allí, las $sK$ coordenadas dan por Cauchy $m/B\le\|V\|_2+O(K/B)$ para la media $m$ por fila. Como $B n^\epsilon/\sqrt N=o(1)$ para $\epsilon$ pequeño, (7) de allí acota $m/B$ uniformemente. Solo se usa esa versión de orden.
* Si todos los primos se centran en un sitio de $[1,n]$, la única contribución de ternas está en el centro por $P^3>n$. Su grado $s$ sobrepasa el filtro. En el modelo (20) de B-218, en la posición nula todas las parejas de parámetros de $A_0$ con datos nulos llegan al mismo índice $k=0$. Para $q=11$ hay diez parejas y cada extremo figura en cuatro. Falla la propiedad de emparejamiento del §3.1. No se asignan falsos valores de producto de primos a las etiquetas del modelo.
* El [programa local](verificar.py), SHA-256 `728407571bf32762045ef279d7c5979d0357294660ff772070c6ba1548bebb9b`, comprueba la identidad de varianza completa en 32 834 subconjuntos, la cuenta (10) en cuatro planos afines con extremos adicionales, 398 pares en conflicto de los que sobreviven 367 en total y el coloreo. En el ejemplo de incidencia de (10), $h=q^2$ sitios llevan en total $h+h^{3/2}$ etiquetas activas. La potencia $3/2$ no baja usando solo el límite de una etiqueta secundaria compartida y la distinción de extremos.
* Hay también una prueba de compatibilidad aritmética. Para $n=4^{19}$, $P=4^7$, $b=3/2$, $r=16411$, $t=480$, $J=1$, se construyen dos listas con dos marcas cada una y $\theta=411$. En orden, las parejas son $(18433,19763),(19051,21067)$ y $(18839,22751),(18947,22481)$. Los sitios resultan $174859877851,192646776091,205730938171,204454818811$. Se fijan clases para los 825 primos de la banda y se reconstruyen los cuatro conjuntos de etiquetas, la celda, el espaciado y ambas reglas de congruencia. El ejemplo ilustra las condiciones locales. No se le atribuyen las escalas asintóticas de grado, multiplicidad o $W_S$.
* Desde la raíz, `python3 research/packets/cinco_primos/verificar.py` devuelve 0 y `CONTROL_OK`. Con `--self-test` se identifican dos parejas distintas módulo siete al sacar un extremo del intervalo admitido. Se obtiene código 10 y `VIOLATION: varianza 7 2 1176 2`. Ambos resultados se reprodujeron con `-O`. Los ejemplos finitos no demuestran la conclusión asintótica ni constituyen una verificación Lean.
* En la revisión de base, la rama principal local alcanzó ba52922b408b084c871ec6578fafd0805bf71de5, versiones 68/9/107. Las fuentes matemáticas de esta ficha conservan sus huellas. No había remoto configurado.
