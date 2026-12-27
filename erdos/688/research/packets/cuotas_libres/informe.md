# B-335 · Las cuotas para ecuaciones aritméticas y la rigidez de los índices

Codex, producción matemática `cuotas_libres`, lote 225 del 27 de diciembre de 2026 UTC. Prueba escrita de autor.

**Pregunta y ensayo inicial.** ¿Impiden las congruencias que el reparto de B-331 §4.2 mezcle todos los subconjuntos de sitios con todos los subconjuntos de colores? Probé a cambiar el origen y la escala en cada progresión de una pareja de etiquetas, conservando el color y permitiéndole otra clase elegida al final. Para falsar el argumento hay que permitir un centro común, etiquetas repetidas, degeneraciones módulo un primo y errores pequeños sin una tasa prefijada. Busqué una contradicción para clases libres o una exclusión aritmética que valga sin hipótesis de centro. El criterio de parada parcial es excluir una familia que satisfaría las cuotas rectangulares y probar dónde falla la extensión a todos los índices. Uso «sitio» para un entero y conservo la pareja cuando hay varias en un sitio.

**Resultado.** Las cuotas rectangulares de B-331 permiten cambiar la prueba por una ecuación que depende **a la vez** del sitio y del primo. El polinomio lo escoge la pareja, el primo aporta su clase verdadera y un segundo resto libre. La prueba es uniforme incluso si cada pareja reparte sus sitios en hasta $n^{0{,}018}$ partes arbitrarias y escoge un polinomio diferente en cada una. La clave es contar los primos en que tres curvas pueden coincidir por accidente y levantar las demás coincidencias a puntos complejos. Así las pruebas se pueden tratar en un espacio real de dimensión fija.

Para el intervalo completo doy la cota cuantitativa (4), válida **para todas las clases**, sin muestreo ni traslación. En particular (6) impide, cuando la pérdida tiende a cero, acertar en una proporción fija de las asignaciones al predecir el índice de una visita mediante la diferencia entre un resto libre del color y una corrección de la pareja elegida para ese sitio. Y (8) caracteriza qué cambios afines de los sitios conservan una proporción positiva de las asignaciones con alguna segunda elección de clases. Si la segunda realización respeta también los pasos de cada pareja y no repite imágenes dentro de la pareja, conservar casi todo obliga a una sola traslación o reflexión salvo una fracción despreciable, incluso con cambios racionales de grado acotado.

**Límite.** No he excluido el primer reparto. En las franjas propuestas el índice recorre entre $n^{0.26410}+O(1)$ y $n^{0.26412}+O(1)$ valores por pareja. La condición de intervalo que le queda al índice reúne muchas más igualdades de las que puedo tratar. No he probado una pérdida fija general ni $0{,}36$.

## 1. Enunciado sin muestreo

Tomo constantes
$$
 1/e<a<b<u<v<1/2,\qquad \lambda\ge0,\qquad
 \gamma=3-2b-6v-3\lambda>0.
 \tag{1}
$$
La segunda elección de B-331 §2 permite
$$
 (a,b,u,v,\lambda)=(0.367900,0.367910,0.367940,0.367950,0.018),
 \qquad \gamma=0.002480 .
$$
En las fórmulas los decimales son racionales. Sea $I=\{1,\ldots,n\}$, $R$ la franja de primos $(n^a,n^b]$ y $Q$ la de $(n^u,n^v]$, dividida en $Q_1,Q_2$ por el exponente $(u+v)/2$, que se incluye en la primera. Se elige una clase $a_j$ por primo, con indicadora $X_j$. Escribo
$$
 s_B=\sum_{j\in B}1/j,\qquad d_B=\sum_{j\in B}X_j,\quad r=d_R,\quad
 d_i=d_{Q_i},\quad D=r+d_1+d_2,\qquad w=\frac1n\sum_I(D-1)_+.
$$
Para $e=(q,l)\in Q_1\times Q_2$ pongo $m_e=ql$ y tomo el representante $1\le y_e\le m_e$ de sus dos clases. El conjunto de visitas es
$$
 V=\{(e,x):x=y_e+t m_e\in I,\ t\in\mathbb Z\},\qquad
 N=|V|=\sum_I d_1 d_2=n s_{Q_1}s_{Q_2}+O(n^{2v})\asymp n.
 \tag{2}
$$
Aquí $t\ge0$ es el índice de la visita. Cada $p\in R$ puede acertar en **una visita a lo sumo de cada pareja**, pues $p m_e>n$. Para cada pareja se pueden repartir sus visitas en $J=\lfloor n^\lambda\rfloor$ partes, sin condición de forma ni de tamaño. Escribo $i=i(e,x)$ para la parte, incluyendo la pareja en $i$.

Fijados un entero $d\ge1$ y $C>0$, cada parte elige un polinomio entero $F_i(X,Y)$ de grado total a lo sumo $d$ y coeficientes de módulo a lo sumo $n^{C K}$, con $K=n^{\gamma/2}$. Se permite el polinomio nulo. Cada primo bajo elige un resto $b_p$ adicional libre. La prueba y la medida que la lee son
$$
 A_{e,x,p}=1_{F_{i(e,x)}(a_p,b_p)\equiv0\bmod p},\qquad
 T(A)=\frac1N\sum_{(e,x)\in V}\frac{\sum_{p\in R} X_p(x) A_{e,x,p}}{\max(1,r(x))}.
 \tag{3}
$$
Todas las elecciones se pueden hacer después de ver las clases. Sean $h=\binom{d+2}2$ y $\eta=1/(4h(h+1)+2)$.

**Teorema.** Uniformemente en todos esos datos,
$$
 \boxed{\quad
 \left| T(A)-\frac1N\sum_{(e,x)\in V}\sum_{p\in R}
                  \frac{A_{e,x,p}}{p\,s_R}\right|
 \ll_{a,b,u,v,\lambda,d,C} (w+n^{-\gamma})^\eta .
 \quad}                                                               \tag{4}
$$
La clase $a_p$ usada al evaluar el polinomio sigue siendo la verdadera incluso en el segundo término. Sustituirla por $x$ en ese término invalidaría la comparación. El mismo resultado cualitativo se aplica a los repartos muestreados, en el alcance del §6.

Para la entrada sobre primos basta $s_{(n^c,n^{c'}]}=\log(c'/c)+O_c(1/\log n)$ para exponentes fijos $0<c<c'\le1$. Recuerdo la prueba elemental de B-331 §1. De $\prod_{j<p\le2j}p\le\binom{2j}{j}\le 4^j$ sale $\sum_{p\le z}\log p\ll z$ por potencias de dos, y $\pi(z)\ll z/\log z$ separando en $\sqrt z$. En $\log(\lfloor z\rfloor!)$ quitar los suelos de las primeras potencias cuesta $O(z)$ por esa suma de logaritmos. Las potencias superiores cuestan $O(z\sum_{j\ge2}\log(j)/(j(j-1)))$. Comparando con la integral de $\log t$ sale $\sum_{p\le z}(\log p)/p=\log z+O(1)$ y se concluye por sumación parcial. La otra entrada en (2) es el resto chino con error de una visita por pareja.

## 2. Qué descarta la desigualdad

### 2.1. El índice y una corrección elegida por sitio

Para cada $e$ se admite cualquier lista no vacía $L_e$ de hasta $J$ enteros de módulo $\le n^C$. Sea $b_p$ cualquier resto. En cada sitio de cada pareja se elige una sola corrección de la lista, viendo incluso los colores que lo aciertan. La ecuación que se quiere satisfacer es
$$
                 t+s\equiv b_p\pmod p,\qquad s\in L_e.
 \tag{5}
$$
Entonces
$$
 \boxed{\quad
 \frac1N\sum_{(e,x)\in V}\max_{s\in L_e}
 \frac{\#\{p\in R:X_p(x)=1,\ t+s\equiv b_p\bmod p\}}{\max(1,r(x))}
       \ll (w+n^{-\gamma})^{1/50}.
 \quad}                                                               \tag{6}
$$
La prueba es (4) con el polinomio lineal $X-y_e+m_e(s-Y)$, de altura polinómica con exponente fijo. Los sitios que escogen el mismo $s$ forman una parte. En §5 probamos además que para todo polinomio entero no nulo $G$ de grado acotado y altura polinómica fija,
$$
 \sum_{p\in R:G(a_p)\equiv0\bmod p}\frac1{p s_R}
                 \ll (w+n^{-\gamma})^{1/2}.                             \tag{7}
$$
En la ley independiente del segundo término de (4), para cada $p$ tomo dos visitas uniformes independientes. Si sus parejas $e,f$ son distintas y las dos ecuaciones se cumplen, se anula en $a_p$ módulo $p$ el polinomio
$$
 m_f (X-y_e)-m_e(X-y_f)+m_e m_f(s_e-s_f).
$$
No es nulo porque $m_e\ne m_f$. Si la pareja es la misma, la probabilidad total de ese caso es a lo sumo $\max_e |V_e|/N\ll n^{-2u}$, donde $V_e$ son las visitas de $e$. Por (7) y Cauchy, el segundo término de (4) es $O((w+n^{-\gamma})^{1/4})$. Para el primero se usa que el color ya acierta $x$, y se obtiene (6). Con $d=1$ se tiene $h=3$ y $\eta=1/50$.

La lista única por pareja y la corrección única por sitio son importantes. Las correcciones pueden ser mucho mayores que $p$. No se está usando que el índice sea menor que $p$ para identificar el resto del color con un único entero común a todos los colores.

**La excepción exacta para predictores polinómicos.** En lugar de $t+s$ cada parte puede escoger un polinomio entero $P_i(t)$ de grado $\le d$ y altura $\le n^C$. La misma cota, con exponente $\eta$, vale para la fracción de aciertos con $P_i(t)\equiv b_p\bmod p$ si
$$
          \Phi_i(X)=P_i\big((X-y_e)/m_e\big)\notin\mathbb Z[X]
$$
en todas las partes. Por ejemplo basta que el coeficiente principal de $P_i$ de grado $j$ no sea divisible por $m_e^j$. Se puede maximizar la fracción local sobre la lista de los $J$ polinomios de la pareja, pues los lugares donde se elige cada uno constituyen una parte.

En efecto uso $F_i(X,Y)=m_e^d(\Phi_i(X)-Y)$. Dos visitas con $\Phi_i$ distintas vuelven a dar (7) por resta tras quitar denominadores. Para dos con la misma $\Phi_i$ las parejas han de compartir una etiqueta, pues algún coeficiente tiene denominador mayor que uno y sus divisores primos pertenecen a la pareja. La probabilidad de compartir etiqueta es $O(n^{-u}+n^{v-1})$ por la cuenta de (2), sumando sobre parejas que tocan un extremo dado. Esto basta en el mismo segundo momento. La excepción de los polinomios enteros en la variable original es necesaria. Para todo $G\in\mathbb Z[X]$ de grado y altura permitidos se puede tomar $P_i(t)=G(y_e+m_e t)$, ajustando el exponente fijo de altura, y $b_p=G(a_p)$. Entonces se conservan todas las incidencias. El argumento del apartado siguiente precisa cuánto se puede conservar si se mezclan las dos posibilidades.

### 2.2. Una segunda colocación

En cualquier parte de $V$ se intenta asignar a cada visita otro entero $x'\in I$. Se permiten por pareja hasta $J$ cambios afines reales $\phi(X)=A X+B$, elegidos al final. Cada visita usada escoge un cambio con $x'=\phi(x)$. Sean $\alpha$ la mayor fracción de **todo** $V$ que ha escogido un mismo cambio, y $U$ la parte usada. Se toma $\alpha=0$ si $U$ es vacío. Entonces
$$
 \boxed{\quad
 \max_{(b_p)}\frac1N\sum_{(e,x)\in U}
  \frac{\#\{p:X_p(x)=1,\ x'\equiv b_p\bmod p\}}{\max(1,r(x))}
  =\alpha+O((w+n^{-\gamma})^{1/50}).
 \quad}                                                               \tag{8}
$$
Aquí y en este apartado se cuentan solo colores de $R$. Se mantiene (8) para $U$ y cambios fijados antes de maximizar. La cota superior vale también para cualquier elección conjunta.

En efecto, descarto las partes con una sola visita, de coste $O(n^{2v+\lambda}/N)$. Tanto la media como $\alpha$ cambian a lo sumo ese coste. Dos valores en puntos distintos determinan el cambio como $\phi(X)=(A_1X+A_0)/B_1$ con enteros de módulo $\le 2n^2$ y $B_1\ne0$, por resta y producto cruzado. Uso la misma representación para cada cambio idéntico. En (4) tomo $F_i=A_1X+A_0-B_1Y$ dentro de la parte usada y $F_i=1$ fuera. Se puede admitir una parte más por pareja, pues la prueba solo usa $O(n^{2v+\lambda})$ partes en total. Si $p\mid B_1$ la ecuación puede aceptar de más. Cada parte tiene $O(1)$ de esos primos y cada uno toca una sola visita de esa pareja. El coste real del error es $O(n^{2v+\lambda}/N)$.

En la ley independiente escribo $z_p$ para la fracción de visitas en que la ecuación acepta. La probabilidad de dos aceptaciones con el mismo cambio es a lo sumo $\alpha z_p$. Con cambios distintos la probabilidad, promediada en $p$, es $O((w+n^{-\gamma})^{1/2})$ por (7) aplicada a la diferencia tras multiplicar en cruz. Así, con $Z$ la media de $z_p$, se tiene $Z^2\le\alpha Z+O((w+n^{-\gamma})^{1/2})$. Para la cota inferior, si queda alguna parte usada, se toma como $b_p$ el valor en $a_p$ del cambio de masa $\alpha$ cuando $p\nmid B_1$. La masa de los demás es $O(n^{-a})$. Esto da las dos cotas de (8), usando $1-2v-\lambda\ge\gamma$. Si se aplican los mismos dos momentos a todas las $\Phi_i$ del apartado anterior sin restricciones, el máximo sobre $(b_p)$ es, con error $O((w+n^{-\gamma})^\eta)$, la mayor fracción que usa un mismo polinomio de $\mathbb Z[X]$. En efecto cada $\Phi_i$ no entero se usa en una fracción $O(n^{-u}+n^{v-1})$ a lo sumo, y para el entero más frecuente se elige su valor en $a_p$. Si ninguno es entero la fracción se toma igual a cero.

**Rigidez.** Supóngase $w\to0$. Si se pide además que los $x'$ de cada pareja sean distintos y respeten otras clases fijas de $q,l$, una proporción de éxito en (8) mayor que $1/2$ con margen fijo obliga a que el cambio de masa máxima sea $x\mapsto x+B$ o $x\mapsto -x+B$ con $B$ entero. En efecto, más de la mitad de todas las visitas con margen fijo usan ese cambio. Dos de ellas son consecutivas en alguna progresión de paso $m_e$, pues sin dos consecutivas habría a lo sumo $N/2+O(|Q|^2)$ visitas. El paso de llegada es múltiplo no nulo de $m_e$, luego la pendiente es entera no nula. Con módulo al menos dos, los $x$ con $\phi(x)\in I$ están en un solo intervalo de longitud $\le n/2$, donde caben a lo sumo $N/2+O(|Q|^2)$ visitas por (2).

En particular, si se conserva $1-o(1)$, se usa en $1-o(1)$ de las visitas una única traslación de tamaño $o(n)$ o la reflexión $x\mapsto n+1-x$ seguida de tal traslación. El tamaño se deduce aplicando (2) al intervalo que queda dentro de $I$. Coinciden con ese cambio las clases de llegada salvo masa recíproca $o(1)$ en las tres franjas. Para $R$ se aplica (4) a las visitas del cambio dominante con la ecuación que comprueba la clase de llegada. Para $Q_1$ una subfamilia que no coincidiera perdería todas sus visitas con $Q_2$, de masa dada por (2), y lo mismo vale intercambiando los colores altos. El corte en la mitad en la cuenta geométrica tiene una razón concreta. En $x\le n/2$ se puede tomar $x'=2x$ y doblar todas las clases. Ahí se conservan todas las incidencias, que en la medida de (8) darían $1/2+o(1)$ si $w\to0$.

### 2.3. Si se admiten cambios racionales

La fórmula (8) sigue siendo cierta, con el exponente $\eta$ del grado usado, si los $J$ cambios por pareja son **funciones racionales reales de grado acotado**, definidas en las visitas donde se usan. El grado de una fracción es el máximo de los dos grados tras cancelar factores comunes. Los cambios se identifican como funciones racionales. Además, si un cambio ocupa una fracción separada de cero de las visitas con imágenes enteras en $I$, necesariamente es afín para todo $n$ grande. Así se mantiene la conclusión de rigidez.

En efecto, sea $d_0$ una cota fija del grado. Descarto las partes con menos de $2d_0+1$ visitas. Las restantes dan funciones racionales sobre $\mathbb Q$ de altura polinómica. Para verlo impongo a los coeficientes del numerador y denominador $P,Q$ las ecuaciones $P(x)=x'Q(x)$ en $2d_0+1$ de las visitas. El sistema entero de tamaño acotado y altura polinómica tiene una solución no nula por hipótesis. También tiene una racional de altura polinómica por menores. En ésta $Q$ no puede ser cero y el producto cruzado con la función de partida es un polinomio de grado $\le2d_0$ con $2d_0+1$ raíces, aun si ha aparecido algún factor común. Reduzco la fracción, con altura aún polinómica por el argumento de factores del §4.1.

Si $Q$ es no constante, en cada visita el entero $Q(x)\ne0$ divide a $P(x)$ y por tanto al resultante entero fijo no nulo de $P,Q$. Esto último se sigue por la adjunta de la matriz del §4.1, que expresa el resultante como combinación polinómica entera. Un entero no nulo de altura polinómica tiene $n^{o(1)}$ divisores. Para cada $\epsilon>0$ el factor $j+1$ que aporta una potencia prima $p^j$ es $\le p^{\epsilon j}$ si $p\ge2^{1/\epsilon}$ y $\ll_{p,\epsilon}p^{\epsilon j}$ para los otros primos. Cada valor de $Q(x)$ da a lo sumo $d_0$ sitios. Descarto todas estas partes con coste $n^{2v+\lambda-1+o(1)}$.

Quedan polinomios racionales $P(X)/B$, en forma primitiva con $B>0$. Si su grado es $j\ge2$, en una sola progresión podrían aparecer muchos valores enteros. Pero para que el mismo polinomio se use en una fracción $\ge c>0$ de **todas** las visitas ha de usarse con densidad $\ge c/2$ en progresiones de masa total $\ge c/2$. Se pueden elegir dos de ellas sin etiquetas comunes. Las que comparten un extremo con una dada tienen masa $O(n^{-u}+n^{v-1})$ por la cuenta de (2). En cada una de las dos hay $j+1$ usos entre índices de diferencia $\le C(c,d_0)$, agrupando los índices en bloques de longitud fija suficientemente grande. Las longitudes de las progresiones tienden uniformemente a infinito.

Por interpolación, $B$ divide al determinante de Vandermonde de esos $j+1$ enteros $x$. En efecto la adjunta muestra que $B$ divide al determinante por cada coeficiente de $P$, y se usa la primitividad. El determinante es $m_e^{j(j+1)/2}$ por un entero no nulo de módulo $O_{c,d_0}(1)$. Al usar las dos parejas coprimas resulta $B=O_{c,d_0}(1)$. Por otra parte, en el conjunto total de usos cabe elegir $j+1$ abscisas separadas entre sí por $\gg_{c,d_0} n$ aplicando (2) a intervalos. Cada intervalo de longitud $\epsilon n$ contiene a lo sumo $\epsilon N+O(n^{2v})$ visitas. Interpolar allí con $|x'|\le n$ acota el coeficiente principal por $O_{c,d_0}(n^{1-j})$, imposible.

Para que la afirmación con **error cuantitativo** de (8) sea precisa cuando hay polinomios de grado mayor, aplico el argumento de §2.2 con $F_i=P(X)-B Y$ de grado $\le\max(1,d_0)$. Se obtiene (8) con el exponente $\eta$ de ese grado, en lugar de $1/50$. La diferencia de dos cambios distintos tras multiplicar en cruz sigue siendo un polinomio no nulo en (7), y los primos divisores de $B$ se tratan como antes. El argumento de interpolación solo ha sido necesario para identificar los cambios de masa positiva.

## 3. De rectángulos a incidencias sobre los reales

Para dos leyes en un conjunto finito $V\times R$ escribo $\Delta$ para la máxima diferencia absoluta de sus masas en $S\times B$ con $S\subset V$, $B\subset R$. En adelante las leyes son $\mu$ y una ley producto $\sigma\otimes\nu$, sin exigir que sus marginales sean iguales. Si cada $v\in V$ aporta un vector $z_v\in\mathbb R^h$ y cada $p\in R$ un subespacio afín $L_p$ de ese espacio, admitiendo vacío, entonces
$$
 \left|\mu(z_v\in L_p)-(\sigma\otimes\nu)(z_v\in L_p)\right|
 \ll_h \Delta^{1/(2h(h+1)+1)}.                                         \tag{9}
$$
También se puede requerir $v\in V_0$ para cualquier parte común. Incluyo el argumento de partición para no depender de una estimación externa para grafos geométricos.

Cada $L_p$ propio no vacío está definido por hasta $h$ ecuaciones de hiperplanos reales. Distribuyo masa $\nu_p/h$ en cada uno y pongo la sobrante en un símbolo que no corta nada. Con parámetro $0<\delta<1/2$ elijo $s=\lceil C_h\delta^{-2}\rceil$ hiperplanos de esa ley independientemente. Añado las $2h$ caras de una caja que contiene los puntos en su interior. Puedo conseguir que todo símplice de dimensión entre cero y $h$ cuyos vértices sean intersecciones únicas de $h$ de esos planos, y para el que ningún plano de la muestra tenga signos opuestos estrictos en dos vértices, tenga masa a lo sumo $\delta$ de planos con esos signos opuestos.

En efecto, para especificar los vértices por sus índices hacen falta a lo sumo $H=h(h+1)$ planos. Fijados esos índices y revelados solo ellos, un candidato cuya masa de planos con signos opuestos sea mayor que $\delta$ sobrevive con probabilidad $\le(1-\delta)^{s-H}$. La unión sobre $O_h((s+2h)^H)$ elecciones cuesta menos de uno tomando $C_h$ grande.

Parto la caja por los signos de la muestra, incluido el signo cero. Cada punto está en el interior relativo de un símplice con las propiedades anteriores. Para verlo se toma la celda cerrada que imponen las desigualdades débiles y las igualdades de su signo, dentro de la caja. Un punto donde los planos activos no generan todas las normales es combinación convexa de dos puntos con más normales independientes, prolongando en ambos sentidos una recta ortogonal a las normales activas hasta el borde relativo. Iterando, el punto es combinación de vértices del tipo indicado. En una combinación con el menor número de términos, los vértices son afínmente independientes, pues una dependencia permite mover los pesos hasta anular uno sin volver negativo ninguno. Los pesos son positivos. Los planos de la muestra tienen signos débiles compatibles en todos esos vértices.

Asigno cada $v\in V_0$ a uno de sus símplices, con $O_h(s^H)$ grupos. Dentro de un grupo, salvo masa $\le h\delta$ de colores, la pertenencia a $L_p$ es constante. En efecto un hiperplano que alcanza el interior relativo sin contener el símplice tiene signos opuestos en dos vértices. La parte de pertenencia constante por grupo cuesta a lo sumo $\Delta$ en la diferencia. En el rectángulo de grupo y colores excepcionales, la masa bajo la ley producto no supera $h\delta$ por la masa del grupo, y la otra ley añade a lo sumo $\Delta$. Sumando se obtiene $O_h(\delta+\delta^{-2H}\Delta)$. Tomo $\delta=\Delta^{1/(2H+1)}$ cuando es menor que $1/2$, usando la cota trivial en otro caso. Si $\Delta=0$ las dos leyes son iguales. Esto prueba (9).

## 4. De ecuaciones modulares a incidencias reales

Doy una versión finita que se aplica a la vez al intervalo completo y a la muestra. Aquí $V$ puede ser cualquier conjunto finito y $\mu$ cualquier ley en $V\times R$. Los colores $p\in R$ son primos distintos $>n^a$ para un $a>0$ fijo. Cada uno tiene dos restos $a_p,b_p$. Hay a lo sumo $M$ partes $V_i$ en $V$, con polinomios $F_i$ de grado total a lo sumo $d$ y altura a lo sumo $n^{C K}$, con $K\ge1$ arbitrario. La altura es el máximo módulo de los coeficientes enteros. Para la ley producto de comparación $\sigma\otimes\nu$ defino
$$
 \Lambda=\tfrac12(\mu+\sigma\otimes\nu),\qquad
 \bar\nu_p=\Lambda(V\times\{p\}).
$$
Supongo $\Lambda(V_i\times\{p\})\le\omega$ y $\bar\nu_p\ge\tau>0$. Pongo
$$
 \Omega= K\left(M\omega + M^2\omega^2/\tau+M^3\omega^3/\tau^2\right).
 \tag{10}
$$
Sea $A$ el suceso $F_{i(v)}(a_p,b_p)\equiv0\bmod p$. Entonces
$$
 \boxed{\quad
 |\mu(A)-(\sigma\otimes\nu)(A)|
 \ll_{a,d,C} \Omega^{1/4}+\Delta^{1/(2h(h+1)+1)} .
 \quad}                                                               \tag{11}
$$
No se cobra $M$ veces el error rectangular. No hace falta que los restos $a_p$ eviten un centro común, ni que $F_i$ sea irreducible.

### 4.1. Alturas y resultantes

Llamaré acotado a un grado o un tamaño de matriz acotado en función de $d$. La expresión «altura controlada» quiere decir $\le n^{O_{d,C}(K)}$, para los racionales aplicada al numerador y al denominador. Un entero no nulo de altura controlada tiene $O_{a,d,C}(K)$ divisores primos mayores que $n^a$. Se conservan las alturas controladas mediante un número acotado de operaciones aritméticas y al resolver sistemas lineales racionales de tamaño acotado y determinante no nulo, por la fórmula de Cramer.

Cada $F_i\ne0$ es un entero por producto de a lo sumo $d$ factores primitivos no constantes irreducibles sobre $\mathbb Q$, con signo normalizado. Estos factores tienen altura controlada. Sustituyo $X=T,\ Y=T^{d+1}$ para separar monomios de grado a lo sumo $d$. Cada factor se convierte en un divisor entero de un polinomio univariado de grado acotado y altura $\le n^{C K}$. Su coeficiente principal divide al inicial y sus raíces tienen módulo a lo sumo $1+n^{C K}$ por la serie geométrica. Desarrollar el producto de factores lineales da la cota, y la sustitución conserva todos los coeficientes. Se ha usado la factorización usual en polinomios enteros mediante el lema de Gauss. El mismo argumento univariado servirá para los factores de otros polinomios de grado acotado y altura controlada.

Para dos polinomios de grados $s_1,s_2$ con $s_1+s_2>0$, el resultante es, salvo signo, el determinante de los coeficientes de $U f+V g$ en grados menores que $s_1+s_2$, con $\deg U<s_2,\deg V<s_1$. La coprimalidad da núcleo nulo por divisibilidad, y un divisor común no constante da una relación. Una raíz común tras especializar anula el determinante por evaluación, aun si cae el grado. Si un argumento es constante no nulo el determinante es una potencia de éste. Todo resultante que empleo tiene grado acotado y altura controlada.

### 4.2. Levantar una pareja de ecuaciones

Para cada pareja ordenada $i,j$ de partes se pueden marcar $O_{a,d,C}(K)$ colores y para cada terna $i,j,l$ otros $O_{a,d,C}(K)$. Las marcas se harán antes de elegir los restos. Tienen la propiedad siguiente.

Si un color $p$ sin marca de pareja anula en $(a_p,b_p)$ un factor de $F_i$ y uno **distinto** de $F_j$, existe un punto $(\alpha,\beta)\in\mathbb C^2$, común a todas las pruebas siguientes, tal que
$$
 \begin{split}
 F_l(\alpha,\beta)=0&\ \Longrightarrow\ F_l(a_p,b_p)\equiv0\bmod p
                                  &&\text{para todo }l,\\
 F_l(a_p,b_p)\equiv0\bmod p&\ \Longrightarrow\ F_l(\alpha,\beta)=0
                                  &&\text{si }i,j,l\text{ no lleva marca de }p.
 \end{split}                                                          \tag{12}
$$
La primera implicación incluso para las ternas marcadas permite comparar con la ley producto sin una hipótesis sobre la concentración de las clases.

**Construcción.** Recorro las posibilidades de dos factores distintos $f,g$ de la pareja. Si ambos son polinomios solo en una de las variables, marco los colores divisores de su resultante entero no nulo y queda descartado el acierto doble. En otro caso
$$
                G(X)=\operatorname{Res}_Y(f,g),\qquad
                H(Y)=\operatorname{Res}_X(f,g)
$$
son polinomios enteros no nulos. En efecto dos factores distintos irreducibles que dependen de la variable eliminada son coprimos aun sobre el cuerpo de funciones de la otra variable por el lema de Gauss. Si uno no depende de la variable eliminada se usa el caso de la constante. Marco en la pareja los divisores de los contenidos de $G,H$, es decir, de los máximos comunes divisores positivos de sus coeficientes. Por el acierto doble se tiene $G(a_p)\equiv H(b_p)\equiv0\bmod p$. Fuera de las marcas, en cada polinomio algún factor primitivo irreducible no constante tiene que anularse. Llamo $G_0,H_0$ a dos de esos factores.

Para precisar todas las marcas recorro cada posibilidad de $G_0,H_0$. Marco los divisores de sus coeficientes principales. Escribo $g_0,h_0$ para sus grados y $m=g_0h_0$. En el álgebra
$$
               \mathcal A=\mathbb Q[X,Y]/(G_0(X),H_0(Y))
$$
hay una base de los $m$ monomios con exponentes menores que $g_0,h_0$ respectivamente. Generan por división. La independencia se ve evaluando en los $m$ pares complejos de raíces, distintas en cada variable por irreducibilidad en característica cero. Un polinomio de esos grados que se anula en todos los pares es nulo, aplicando dos veces el límite de raíces.

Hay un entero $0\le c\le \binom m2$ tal que $Z=X+cY$ separa esos pares, pues cada comparación prohíbe a lo sumo un $c$. Por evaluación las potencias $1,Z,\ldots,Z^{m-1}$ son independientes y por tanto forman otra base. Expresando $X,Y,Z^m$ en esa base se obtienen relaciones
$$
             X=P(Z)/D,\qquad Y=Q(Z)/D,\qquad U(Z)=0
$$
en $\mathcal A$, con $P,Q,U$ enteros, $D$ entero positivo y $U$ primitivo de grado $m$. Las reducciones por $G_0,H_0$ y el cambio de base tienen tamaño acotado y altura controlada. Marco los divisores de $D$, los denominadores usados y el coeficiente principal de $U$. Así las relaciones se conservan módulo un color no marcado al evaluar en $a_p,b_p$, pues se obtuvieron por divisiones con denominadores invertibles. En particular $z_p=a_p+c b_p$ anula algún factor primitivo irreducible $U_0$ de $U$ módulo $p$.

Finalmente, para cada posibilidad de $U_0$ y cada tercera parte $l$, pongo
$$
                     W_l(Z)=D^d F_l(P(Z)/D,Q(Z)/D).
$$
Si $U_0\nmid W_l$ en $\mathbb Q[Z]$, marco en la terna los colores divisores de $\operatorname{Res}_Z(U_0,W_l)\ne0$. Si $W_l=0$ no marco nada. Son las únicas marcas de terna. Todos los números de opciones recorridas por pareja o terna son acotados, y los enteros no nulos usados conservan altura controlada. Esto prueba los límites en el número de marcas.

Para ver (12) elijo cualquier raíz compleja $\theta$ del $U_0$ hallado para $z_p$, y tomo $\alpha=P(\theta)/D$, $\beta=Q(\theta)/D$. Anularse en $(\alpha,\beta)$ equivale a $U_0\mid W_l$ por irreducibilidad. Esta división es entera por el lema de Gauss, luego da la anulación modular. Si no hay tal división pero hay acierto modular, $z_p$ anula a la vez $U_0$ y $W_l$ módulo $p$, lo que obliga a la marca de la terna. Esto prueba la propiedad con el mismo punto para todos los $l$.

### 4.3. Contar con los pesos de las visitas

Condicionado el color $p$, las probabilidades de parte son $\rho_{ip}=\Lambda(V_i\times\{p\})/\bar\nu_p$. Tomo dos o tres partes con esta ley independientemente, permitiendo repeticiones. La suma $B_p$ de la probabilidad de pareja marcada para $p$ y la probabilidad de terna marcada para $p$ cumple
$$
 \sum_p\bar\nu_p B_p
 \ll K(M^2\omega^2/\tau+M^3\omega^3/\tau^2).                             \tag{13}
$$
En efecto, una pareja marcada pesa a lo sumo $\omega^2/\bar\nu_p$ y una terna marcada a lo sumo $\omega^3/\bar\nu_p^2$, incluyendo la probabilidad del color. Aquí está la ganancia para el intervalo completo. Se pueden usar muchos más de $n^{a/3}$ polinomios distintos.

Basta $\Omega<1$. Pongo $r_0=\Omega^{1/4}$, de modo que fuera de una masa de colores $O(r_0)$ se tiene $B_p\le r_0^3$. Fijo uno de éstos. Dejo aparte el polinomio cero, siempre aceptado, y marco como aceptada para esta elección de pareja cada parte con algún factor que se anule módulo $p$ en los restos del color. El único acierto que se puede perder con esta convención en una parte con $F_i\ne0$ es por el contenido de $F_i$. Su coste total en $\Lambda$, sumado en partes y colores, es $O(KM\omega)$. Elijo un único factor que se anule por cada parte aceptada.

Si la probabilidad de dos partes aceptadas con factores elegidos distintos es $\le r_0^2$, un solo factor da toda la masa aceptada salvo $r_0$. En efecto, si $b$ es la masa aceptada y $b_*$ la de su factor más pesado, la probabilidad es al menos $b(b-b_*)$. Tomo como $L_p$ el subespacio real de los polinomios de grado total $\le d$ divisibles por ese factor. Si $b=0$ tomo solo el vector cero. Los polinomios enteros en ese subespacio aciertan módulo $p$. La divisibilidad de un polinomio racional por un factor racional en el espacio real implica divisibilidad racional por resolución de un sistema lineal racional, y se aplica de nuevo el lema de Gauss.

En el otro caso hay una pareja $i,j$ aceptada con factores elegidos distintos, sin marca para $p$, tal que la probabilidad de marcar la terna con una tercera parte $l$ es $\le r_0$. Si todas las parejas buenas de ese conjunto pagaran más de $r_0$, las marcadas ya pagan uno y por promedio $B_p>r_0^3$. Aplico (12) y tomo
$$
                    L_p=\{F:F(\alpha,\beta)=0\}.                          \tag{14}
$$
Esto son a lo sumo dos ecuaciones lineales reales en el vector de $h$ coeficientes. La pertenencia implica aceptación y recoge todas las partes que aciertan salvo a lo sumo $r_0$ de masa condicional.

En ambos casos se incluyen los polinomios nulos. Para los colores descartados tomo el vacío. Con $\mathcal L$ el suceso de que el vector de coeficientes de $F_{i(v)}$ pertenezca a $L_p$, resulta
$$
                \Lambda(A\mathbin{\triangle}\mathcal L)\ll\Omega^{1/4}.
 \tag{15}
$$
Por eso se usó la mezcla de las dos leyes. El coste de la sustitución para ambas sumadas es el doble del lado izquierdo. Aplicar (9) a $\mathcal L$ prueba (11).

## 5. Aplicación a todas las clases iniciales

Escribo $\xi=w+n^{-\gamma}$. Basta $\xi$ suficientemente pequeño, pues las cantidades de (4) están en $[0,1]$. Para $H_0=\{D\ge2\}$, media $E$ en $I$ y coeficientes reales $|c_j|\le1$ con $\sum c_j/j=0$, reproduzco (7) de B-331,
$$
 E1_{H_0}\left(\sum_j c_j X_j\right)^2\le 2w+O(n^{2v-1}).
 \tag{16}
$$
La diagonal cuesta $E1_{H_0}D\le2w$. Los términos distintos ya tienen soporte en $H_0$. Por el resto chino su principal suma $-\sum_j c_j^2/j^2\le0$ y el error total es $O(n^{2v-1})$. En (1), $1-2v-\lambda<b$ y $0<\gamma\le 1-2v-\lambda$.

Pongo $s=s_R$, $c_0=s/(2(s+s_Q))$ y restrinjo (2) a visitas con
$$
                      r\ge c_0 D,\qquad r\ge \xi^{-1/2}.
 \tag{17}
$$
Se pierde una fracción $O(\sqrt{\xi})$. En efecto, por (16) con $c_j=1_{j\in R}-2c_0$ la media de $D^2$ en $H_0\cap\{r<c_0D\}$ es $O(\xi)$. En el resto de $H_0$ que incumple (17) se tiene $D\le \xi^{-1/2}/c_0$ y basta usar $E1_{H_0}D\le2w$. Toda visita estaba en $H_0$, con multiplicidad $d_1d_2\le D^2$. El número restante $N_*$ es $\asymp n$.

En las visitas restantes tomo $\sigma$ uniforme y, dada la visita $(e,x)$, doy a $p$ peso $X_p(x)/r(x)$. Es la ley $\mu$ de los §§3–4. Escribo $\nu^0_p=1/(p s)$ para la ley de comparación. Para toda parte $B\subset R$,
$$
 \frac1{N_*}\sum_{(e,x)\ {\rm restantes}}
       \left(\frac{d_B(x)}{r(x)}-\frac{s_B}s\right)^2
 \ll \xi .                                                            \tag{18}
$$
Se aplica (16) a $c_j=1_{j\in B}-s_B/s$ en $R$, cero fuera, y se usa $d_1d_2/r^2\ll1$ en (17). Por Cauchy, en cualquier rectángulo la diferencia de $\mu$ y $\sigma\otimes\nu^0$ es $O(\sqrt\xi)$, simultáneamente. En particular $\Delta\ll\sqrt\xi$. Con $\tau=c_* n^{-b}$ suficientemente pequeña para que $\nu^0_p\ge2\tau$ resulta $\bar\nu_p\ge\tau$ en el §4.

Para probar (7) fijo $G\ne0$ de grado acotado y altura $\le n^{O(1)}$, sin el factor $K$ del teorema. En cada visita con $G(x)\ne0$, los colores activos en que $G(a_p)\equiv0$ dividen al entero no nulo $G(x)$ de altura polinómica. Hay $O(1)$ de ellos y la parte de la masa que reciben es $O(\sqrt\xi)$ por (17). Los $O(1)$ enteros que anulan $G$ cuestan $O(n^{2v-1})$ por la multiplicidad de las visitas. Esto prueba (7) por la comparación con $\nu^0$ en el rectángulo de todas las visitas restantes y ese conjunto de colores. El resultado incluye centros racionales de altura polinómica. Una masa recíproca separada de cero de colores con $B a_p\equiv A\bmod p$ para los mismos enteros $A,B$ de altura polinómica con $B\ne0$ fuerza $w\gg1$ por $G(X)=BX-A$. La mera restricción de los restos a una ventana con un número creciente de valores no da ese centro.

Por la unicidad de la visita para cada $e,p$ la ley $\mu$ da a una parte y un color masa conjunta a lo sumo $1/N_*$. La ley producto da a lo sumo $O(n^{1-2u-a}/N_*)$ por (2) y $2u+a>1$. Se puede tomar $\omega=1/N_*$ para la mezcla. Con $M\ll n^{2v+\lambda}$, en (10) se obtiene
$$
  \Omega\ll K\left(n^{2v+\lambda-1}
       +n^{4v+2\lambda+b-2}+n^{6v+3\lambda+2b-3}\right)\ll n^{-\gamma/2}.
$$
Como $\Omega^{1/4}\ll n^{-\gamma/8}\le \xi^\eta$, (11) da (4) tras reponer las visitas descartadas con error $O(\sqrt\xi)$. Esto incluye las visitas sin color, que se computan con numerador cero en (3). No se ha supuesto que haya cobertura.

## 6. El reparto de B-331 y los límites de la exclusión

### 6.1. La versión muestreada es determinista una vez dado el reparto

Sea $R$ como en §1. Supóngase dado un conjunto de visitas $V_*$ de tamaño $N'=n^{b+o(1)}$, en sitios distintos $x\in I$, cada uno en las dos clases de su pareja, con etiquetas de $Q$ que forman a lo sumo $n^{2v+b-1+o(1)}$ parejas. Cada sitio lleva $k\to\infty$ colores distintos de $R$, activos en las clases $a_p$ verdaderas. Escribo $C_p(Y)$ para sus asignaciones en $Y\subset V_*$. Pido la cuota
$$
 \sup_{Y\subset V_*}\sum_{p\in R}\left|C_p(Y)-k|Y|/(p s_R)\right|
                           =o(kN').                                    \tag{19}
$$
Por $p m_e>n$ un color se usa a lo sumo una vez por pareja. No necesito la condición más fuerte de emparejamiento sin extremos repetidos. Para los mismos polinomios y particiones del §1 se tiene
$$
 \boxed{\quad
 \sup\left|\frac1{kN'}\sum_{(e,x)\in V_*}\sum_{p\ {\rm asignado\ a}\ x}
 A_{e,x,p}
 -\frac1{N'}\sum_{(e,x)\in V_*}\sum_{p\in R}
 \frac{A_{e,x,p}}{p s_R}\right|=o(1).
 \quad}                                                               \tag{20}
$$
El supremo se toma **después** de conocer el reparto. Vale igualmente (6) con sus promedios sobre los $k$ colores asignados y error $o(1)$, y (8) con el mismo cambio y $\alpha$ relativo a $V_*$. Para la prueba de (6) basta que ninguna pareja aporte una proporción fija, pues $|V_e|\le 1+n^{1-2u}=o(N')$.

En efecto, para (11) tomo $\mu$ uniforme sobre las $kN'$ asignaciones. De (19) se obtiene por suma sobre colores la comparación en rectángulos con $\sigma\otimes\nu^0$, donde $\sigma$ es uniforme en $V_*$. Así $\Delta=o(1)$ y se toma $\tau=c_*n^{-b}$ como antes. El argumento de divisores de §5 da $O(1/k+1/N')$ en las asignaciones al contar las raíces modulares de (7), ahora sin repetir sitios. En $\nu^0$ se añade un error $o(1)$ por (19). Tomo $\omega=1/N'$, que vale para las dos leyes por la unicidad y la longitud de las progresiones como antes, y $M\le n^{2v+b-1+\lambda+o(1)}$, con lo cual $\Omega\le n^{-\gamma/2+o(1)}$. Esto prueba (20) y justifica las otras dos conclusiones por los argumentos del §2.

En la segunda línea de B-331 §2 y con la conclusión de su §4.2 se tienen estos tamaños en las realizaciones con $n^{v-(1-b)/2+o(1)}$ etiquetas y $N'\asymp n\tau_{\rm muestra}^2$. Solo invoco los datos de una realización. He cotejado en B-331 que (19) se pide para el **mismo** reparto en todas las partes y que se borran sitios enteros en los conflictos. Ni una lista fija de intervalos como la de B-332 (4), ni maximizar de nuevo para cada subconjunto, da directamente (19). La primera línea de B-331 no satisface (1).

También encaja la forma de los datos de B-334 §1 en la referencia consultada durante esta producción. En su notación $N'\asymp n^{0.36800}$, hay a lo sumo $n^{0.104}$ parejas y los colores tienen tamaño $\le n^{0.36795}$. Con $\lambda=0.018$ el exponente del término cúbico de (10), antes de multiplicar por $K$, es
$$
       3(0.104+0.018)+2(0.36795)-3(0.36800)=-0.00210.
$$
Los términos lineal y cuadrático son menores. Aun con $K=n^{0.001240}$ queda una potencia de ahorro. La aplicación se limita a estas hipótesis y (19). No uso como premisa la existencia de las muestras de B-331 ni la del traslado de B-334. El §5 da directamente la versión para clases libres.

### 6.2. Dónde se detiene el argumento

En la elección numérica de (1) las longitudes de las progresiones están entre $n^{0.26410}+O(1)$ y $n^{0.26412}+O(1)$. Fijada la clase del color, la prueba de que hay una visita a la progresión de $e$ exige que
$$
       [(a_p-y_e)\overline{m_e}]_p
               \in \{0,\ldots,|V_e|-1\}.                                 \tag{21}
$$
Aquí $V_e$ se refiere a la progresión completa, incluso cuando luego se muestrean visitas. El corchete es el resto no negativo y la barra es la inversa módulo $p$. (21) permite elegir un índice distinto para cada pareja y primo. En (6) se puede elegir la corrección por visita pero solo de la lista corta y ha de servir a todos los colores que se quieran contabilizar en esa visita.

El intento de aumentar las listas hasta todos los índices falla por la siguiente identidad. Si se permite una parte por visita, se toma $s=-t$ en cada una y $b_p=0$. En la medida muestreada la aceptación es exactamente uno. En la del §1 es uno salvo las visitas sin color. Para la ley independiente la ecuación equivale a $a_p\equiv x\bmod p$, con probabilidad por visita a lo sumo la de (7) para $G(X)=X-x$. Así, en cualquier hipotética sucesión con $w\to0$, esta extensión de la comparación daría una diferencia que tiende a uno. En (13) se ha perdido la potencia de ahorro. Esta identidad explica el coste de permitir todos los índices, sin afirmar que exista tal sucesión.

En particular, si se obtuviera para el lado izquierdo de (6) una cota **inferior** positiva en las asignaciones de pérdida arbitrariamente pequeña, con las listas cortas, habría una contradicción. El resultado actual excluye los repartos con esa propiedad. La independencia rectangular por sí sola no se ha usado como si fuera independencia frente a ecuaciones modulares. El paso decisivo en (13) usa una sola visita de cada color en la pareja, y (7) usa que el mismo color tiene una sola clase en todas las visitas.

### 6.3. Un ejemplo que distingue la aritmética de las cuotas

Las cuotas y las restricciones de los emparejamientos permiten que una ecuación lineal distinta en cada pareja acierte **siempre**, si se reemplazan los módulos primos distintos por un mismo cuerpo finito. Doy el ejemplo con los pesos exactos $1/(p s_R)$, el número de parejas y la longitud de las progresiones en las escalas anteriores. Se imitan las incidencias del grafo. No se asignan enteros $x$ en las clases originales.

Tomo $\rho=0.051905$ y, en una sucesión de tamaños $n$, un primo $r\sim n^\rho$, por ejemplo eligiendo primero $r$ y redondeando $r^{1/\rho}$ a un entero. Uso dos copias de $\mathbb F_r$ como etiquetas. Las parejas son $e=(m,c)$ entre las dos copias. Cada una tiene $L=\lfloor n^{b-2\rho}\rfloor$ sitios distintos, con $b-2\rho=0.264100$. Sean $N_0=r^2 L\sim n^b$ y $k\to\infty$ con $k=n^{o(1)}$. Mantengo los primos de $R$ como nombres de los colores. Escribo $\pi_p=1/(p s_R)$.

Doy a cada color una marca $(A_p,B_p)$ en $\mathcal P=\mathbb F_r^*\times\mathbb F_r$. Se pueden repartir de modo que cada punto tenga masa $1/|\mathcal P|+O(n^{-a})$ para los pesos $\pi_p$. Basta ordenar los colores y cortar la suma acumulada en los múltiplos de $1/|\mathcal P|$, con error a lo sumo $\max_p\pi_p$ en cada corte. La masa de la recta $e$ de ecuación $B=mA+c$ es
$$
                  \pi_e=r^{-1}(1+O(r^2 n^{-a})).
$$
En cada sitio hago $k$ elecciones independientes con los pesos $\pi_p/\pi_e$ sobre su recta, independientemente entre sitios.

**Cuotas en esperanza.** Sea $z_e$ la fracción de sitios de cada pareja que pertenecen a una parte cualquiera, $\bar z=r^{-2}\sum_e z_e$. El número esperado de elecciones del color $p$ en esa parte, dividido por $kN_0$, es
$$
 \pi_p\left(r^{-1}\sum_{m\in\mathbb F_r}z_{m,B_p-m A_p}
                                      +O(r^2 n^{-a})\right).
$$
Para $A,B$ uniformes en el plano completo, $B-mA$ y $B-m'A$ son independientes si $m\ne m'$. Así la media de $r^{-1}\sum_m z_{m,B-mA}$ es $\bar z$ y su varianza es $\le 1/r$. Restringir a $A\ne0$ aumenta el segundo momento en torno a $\bar z$ a lo sumo en un factor $r/(r-1)$. Por Cauchy y la casi uniformidad de las marcas, el error de cuotas en suma de valores absolutos, dividido por $kN_0$, es $O(r^{-1/2}+r^2 n^{-a})=o(1)$ para las esperanzas.

**Realización.** Fijadas una parte de sitios y otra de colores, la probabilidad de desvío de su cuenta respecto a la esperanza por más de $k^{-1/4} kN_0$ es $\le 2\exp(-\sqrt k N_0/2)$. En efecto cada sumando centrado $Z$ está en $[-1,1]$ y por convexidad $\mathbf E e^{tZ}\le \cosh(t)\le e^{t^2/2}$. Se multiplican las cotas y se aplica Markov con $t=\pm k^{-1/4}$. Hay a lo sumo $2^{N_0+|R|}$ elecciones y $|R|=O(N_0)$. Así se obtiene con probabilidad tendente a uno el mismo error $o(1)$ para todas las partes al sumar valores absolutos. Para una parte fija de sitios los errores por color suman cero y basta duplicar el mayor error sobre una parte de colores.

Quito sitios completos si repiten una marca entre sus $k$ elecciones o si alguna de sus elecciones se repite como color en cualquier otra elección de la misma pareja, borrando los dos sitios implicados. La probabilidad de que un sitio se pierda es
$$
                O(k^2/r+k^2 L r n^{-a})=o(1)
$$
por la masa máxima de una marca o de un color en la recta y $b-\rho<a$. Por Markov se alcanza a la vez la cuota y la pérdida de solo $o(N_0)$ sitios. Las cuotas ya valían en toda parte, luego se conservan. A cada color le corresponden parejas de la forma $(m,B_p-m A_p)$ sin repetición, un emparejamiento porque $A_p\ne0$. Tampoco dos colores pueden compartir dos sitios, pues sus marcas tendrían que ser distintas y determinarían una única recta.

El resultado cumple las cotas de tamaño y la parte de grafo de (19), incluida la restricción adicional de B-334 sobre dos colores. No reproduce las distribuciones precisas de las etiquetas en sus franjas. La ecuación $Y-mX-c=0$ sobre $\mathbb F_r$ acepta todas las asignaciones. La ley independiente solo acepta masa $(1+o(1))/r$. En (12) se estaba contando cada divisor primo a lo sumo una vez como color. Aquí una sola característica, además más pequeña que los primos de $R$, sirve para todos y no se obtiene (13). Esto da una prueba de discriminación frente a las cuotas abstractas, incluso con elección del mismo reparto para todas las partes. La unicidad de la clase verdadera de cada primo en los enteros se usa además en la cota de $\omega$ y en (7).

### 6.4. Relación con el exponente

En el #688, $\varepsilon_n$ es el supremo de los cortes positivos $c$ para los que una clase por primo $n^c<p\le n$ permite cubrir $I$, con valor cero si no hay ninguno. Si se descartara toda sucesión con $w\to0$ para alguna elección fija de franjas en (1), por extracción existiría $\delta>0$ con $w\ge\delta$ para todas las clases y todo $n$ suficientemente grande. En el corte $c=\exp(-1-\delta/2)<1/e$ están presentes ambas franjas. Añadir clases solo aumenta la pérdida. Por la suma de recíprocos y $\pi(n)=o(n)$ del §1 la capacidad total es a lo sumo $(1+\delta/2+o(1))n$. Quedarían al menos $(\delta/2-o(1))n$ huecos. Por monotonía para el extremo inferior estricto esto daría $\limsup\varepsilon_n\le c$. Para $0{,}36$ hace falta, por esta vía de capacidad, superar con margen fijo $\log(25/9)-1$. Las franjas numéricas de esta nota ni siquiera tienen tanta masa total.

**Siguiente ensayo.** Intentaría acotar (21) como intervalo, aprovechando que las variables $[(a_p-y_e)\overline{m_e}]_p$ de tres visitas de un mismo color están en el mismo tramo corto. En particular, para tres parejas distintas $i,j,l$ con índices $t_i,t_j,t_l$ es necesario que $p$ divida **ambas** diferencias
$$
    (y_i-y_j)+m_i t_i-m_jt_j,\qquad
    (y_i-y_l)+m_i t_i-m_l t_l .
$$
En vez de sumar la cota de divisores por cada terna de índices, se puede tratar la red de soluciones de esas dos congruencias en la caja de índices y separar desplazamientos entre soluciones que permanezcan en la caja. Las tres longitudes menores que $p$ dan unicidad de los otros dos índices fijado el primero. Esto solo quita dos sumas una vez fijado $p$. Falta ahorrar en el promedio sobre los colores usando que el resto $a_p$ no cambia entre ternas y que los mismos tres representantes se reutilizan para todos los colores.

## 7. Procedencia y controles

**Alcance del autor.** B-335, trabajador `cuotas_libres`, rama `r20/cuotas_libres`. Clave de reserva `d61d325b0e793acf2ef6afeb8609fb581624cd7e09d543a2d3b9281d818cd6f1`. Base `77260b96d69869e29ade6c4870fcb90f5e658724`, copia `7b9f8145684cbe496ccd99482eb32ac14ea99896`, versiones 134/15/282. Entre ambas solo cambia el catálogo. Cotejé la referencia local en `76ee97d63f19dc024161c9ddb0ac7beaaa1f196e`, versiones 136/15/285. Conservaba la reserva y las seis fuentes de la ficha. Las comprobaciones de entrega corresponden a la copia. Sin remoto configurado, sin consulta de red, sin formalización nueva ni ejecución de Lean. Prueba escrita de autor pendiente de revisión independiente.

**Antecedentes.** B-331, §§1–4.2, aporta las franjas, las visitas por pareja, el cuadrado de (16) y el reparto con cuotas sobre todas las partes. La prueba de (4) no depende del muestreo y se incluye la deducción necesaria de esos cuadrados. El paso de esperanzas a elecciones simultáneas y el borrado en §6.3 adaptan el argumento de B-331 §4.2. El contraste con intervalos prefijados y con una traslación común viene de B-332. En B-334, consultado en la referencia indicada, leí su enunciado y el principio de la argumentación para cotejar magnitudes y distinguir las hipótesis de (20). No he auditado la existencia de las realizaciones.

B-330 §7.3 trata reglas racionales escogidas por fila en una muestra. Aquí (8) estudia qué parte de las incidencias se conserva al recolocar visitas ya fijadas y exigir la misma nueva clase de cada color en todas las parejas. B-328 y el alcance de B-266 motivan comprobar qué se cobra con una sola clase por primo. De B-330 consulté en especial §§1–2 y 7, con lectura parcial de la construcción intermedia. También fueron parciales las consultas de contexto a B-184, B-189, B-253 y B-324 sobre emparejamientos, determinantes y descuentos por filas. No uso sus resultados como lemas. La observación de centros en (7) ya figura en los antecedentes de B-331. La novedad propuesta son (11)–(15), su uso en (4) y (20), la clasificación de §2 y el contraste de §6.3. No se reivindica prioridad en la literatura.

Huellas SHA-256 de la copia y, en la última línea, de la referencia local cotejada.

~~~text
07c7dce9839a1d5c09c36ab59f62242a8392c43d40f868138c4f462b822180a9  docs/research/priority-state.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
6763a749e92b51647a391f4a3b72f4b857f5088203a3c42f6e1131f0e836286b  research/packets/dos_aciertos/informe.md
bb857d5c19cc874a6da6b6d536047a564458b5186cb3d0da6911f028ddfc6d36  research/packets/reciprocidad_cruces/informe.md
08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4  research/packets/vecinos_fijos/informe.md
d442ec37171b3430645335e6fba8d23b5049ec90d9f9ea7d51986d104a95df59  research/packets/energia_recortada/informe.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
9ed54811b250193e43644bc80b67e68157d5b1465267c735bd597ae8a30b9a37  main:research/packets/traslado_unico/informe.md
~~~

**Evidencia.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia ejecuté los siguientes comandos para cada `f` de la lista, mediante `subprocess.run` con salida capturada, límite por invocación de 7 segundos de espera, 7 de CPU y $2\cdot10^9$ bytes de espacio de direcciones.

~~~sh
export PYTHONDONTWRITEBYTECODE=1
for f in research/packets/cuotas_libres/verificar.py research/packets/dos_aciertos/verificar.py research/packets/reciprocidad_cruces/verificar.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
~~~

Las 12 ejecuciones dieron `CONTROL_OK` y código 0 en modo ordinario, `VIOLATION:` y código 10 con fallos inyectados. Salidas iguales byte a byte con y sin optimización y sin diagnósticos por la salida de errores. En la tanda medida el máximo fue 0,261 s para el control nuevo y 0,854 s en el conjunto, con máximo residente de los hijos de 15 584 KiB. En el orden del bucle siguen la huella SHA-256 de cada programa y los prefijos de la huella de sus salidas normal y adversa.

~~~text
061b93f308c94dcb5a70bbbcc16762189877ddfbb23743fb7ddc88a3b7c9acaa  8582a5e33b21206f  5b5d12788a451509
862b5f14923f091f85f16c9a3d1e76ce4beec4a4b1f5e3e7043b52018b37c6b3  954bfb5465ad8afa  85be5702c4b558a5
1d20c0414a475c8eda3c2c50f6603a31894b4509123ff1a0022551daa3239552  2238652649a70190  462257f9e762e419
~~~

El [verificador](verificar.py) usa enteros y fracciones de la biblioteca estándar. Comprueba los exponentes, el resto chino y la multiplicidad en una asignación fija, la diagonal de (16), el signo de las correcciones y la clase que entra en la comparación, la interpolación y los determinantes. Para (12) prueba $G_0=X^2-2$, $H_0=Y^2-2$, $Z=X+2Y$, las dos posibilidades $U_0=Z^2-2,Z^2-18$ y una coincidencia accidental módulo 7. Comprueba también el condicionamiento en (13), la mezcla en (15), las caras de un símplice en (9) y la varianza del plano de §6.3. Los 17 fallos inyectados se rechazan cada uno por su motivo. Son controles de identidades finitas. No certifican los límites, la validez de la prueba escrita ni la inexistencia del reparto.

**Entrega.** Con el mismo entorno ejecuté

~~~sh
git diff --check
git diff --no-index --check /dev/null research/packets/cuotas_libres/informe.md
git diff --no-index --check /dev/null research/packets/cuotas_libres/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/cuotas_libres --allow-no-receipt --strict-warnings
~~~

Sin avisos de espacios. Los dos cotejos contra `/dev/null` devuelven 1 por los archivos nuevos. Control público local correcto con 2971 archivos, 515 módulos, 306 lemas y objetivos, 193 investigaciones y 4 reservas. El control de paquete devuelve `PASS`, un verificador comprobado, cero errores y cero avisos. No se aportan recibo ni manifiesto de constantes. El paso pendiente y el ensayo que propongo figuran en §§6.2 y 6.4.
