# B-344 · Los dos sentidos sin recibir la lista de ternas

**Producción de Codex, lote 238, rol `ternas_bidireccionales`.** Reconstrucción tras el reinicio del entorno. El primer productor comunicó el esquema de las actualizaciones multiplicativas por ambos lados, la estimación de los grados y la máscara para unión pequeña. El relevo de productor `cierre_ternas344` rehace la demostración y los controles en la misma copia. Es una prueba escrita de autor, pendiente de lectura independiente.

Trabajo en la franja local de [B-340 §§4–6](../ciclos_cubos/informe.md). Busco un déficit fijo en la cuota común de ternas, o eliminar la necesidad de recibir las listas. El primer ensayo compara las incidencias de cada clase posible con los visitantes del lado contrario. Hay que poder recuperar información en **las mismas** dos familias. Una elección uniforme de clases con muchas ternas pero pocos emparejamientos, como en B-340 §6.2, impide deducir una contradicción de la sola propagación. El criterio de parada es forzar el déficit o demostrar una reconstrucción sin ternas y delimitar qué falta para ese déficit.

**Resultado.** Elimino la entrega de las ternas y de la partición de los primos para estimar simultáneamente los dos grados, con error total $o(M)$ y $M^{0.180+o(1)}$ semillas. Si la unión tiene densidad cero, obtengo con los mismos datos otras clases enteras con esa propiedad. Sin suponer unión pequeña, con $M^{0.385+o(1)}$ semillas puedo además conservar las opciones verdaderas en las incidencias de grado acotado, salvo $o(M)$ excepciones. En ambos casos se usa una sola asignación para los dos sentidos.

En §6 pruebo un margen fijo de $10^{-5}$ para selecciones de menús con la hipótesis probabilística (32), incluso después de observar todas las ofertas. En el intervalo original se traduce en una proporción positiva de huecos a un corte estrictamente inferior a $1/e$ si se restringe solo la franja de primos de (34). Para las clases libres solo queda probada la reducción cuantitativa de §3 y la predicción de §6.1. Falta excluir una sucesión de unión de densidad cero en los enteros.

## 1. Objetivo local

Para $I=[1,M]\cap\mathbb Z$, $M$ entero, sean
$$
 a=583/1000,\qquad b=590/1000,\qquad
 F=\{q\text{ primo}: M^a<q\le M^b\},\qquad s=\log(590/583).
$$
Una asignación elige por cada $q$ una opción $j_q=(i_q,c_q)$, con $i_q\in\{P,Q\}$ y $1\le c_q\le q$. Escribo $X_{qc}=I\cap(c+q\mathbb Z)$, $L_q=\lceil M/q\rceil$, $R=|F|$ y $H=\sum_q L_q$. La longitud de una opción es $L_q$ o $L_q-1$. Sean $D_i(x)$ los grados enteros y $U$ la unión. El defecto
$$
 A=\sum_{x\in I}|D_P(x)-D_Q(x)|
$$
es el mínimo número de incidencias sin emparejar si solo se emparejan en un mismo sitio y entre lados. El emparejamiento es libre en cada sitio. Basta que una de las listas disjuntas de B-340 tenga $(s/4-o(1))M$ ternas para que $A=o(M)$, pues cada terna empareja cuatro incidencias. Si en la lista solo se usa una subfamilia, los primos ausentes cuestan $o(M)$ incidencias y se completan arbitrariamente. A la inversa, con $A=o(M)$ se obtienen ambas listas a cuota asintótica en número total agrupando por parejas consecutivas en cada centro y descartando las que toquen una incidencia suelta. Esto por sí solo no garantiza el mínimo en cada centro.

Por (1) de B-340, $R=O(M^b/\log M)$ y $H=(s+o(1))M$. La masa real $E=\sum_{i,x}D_i(x)$ satisface $H-R\le E\le H$. Los errores son uniformes en las opciones. Toda pareja de clases de primos distintos se encuentra en a lo sumo un sitio ya que $M^{2a}>M$.

## 2. Reconstrucción de grados sin dar los lados

En esta sección para $A=o(M)$ se obtienen dos funciones calculables $B_i$ tales que
$$
                  \sum_{i,x}|B_i(x)-D_i(x)|=o(M).                  \tag{1}
$$
Los únicos datos de la asignación son $M^{0.180+o(1)}$ semillas, cada una un primo con su lado y su clase verdaderos. Se permiten repeticiones. No se dan las listas, los sitios, los compañeros ni la partición de los demás primos.

### Actualización

Comienzo con probabilidades $w_{qic}=1/(2q)$ por opción de cada primo. En cada paso calculo
$$
 B_i(x)=\sum_{q,c} w_{qic}\,1_{X_{qc}}(x).
$$
Tomo $K$ muestras frescas, independientes, con reposición, eligiendo cada vez $p$ uniformemente entre los $R$ primos y leyendo $j_p$. La misma tanda sirve para **todas** las opciones. Para $j=(i,c)$ uso la media $Z_{qj}$ de los $K$ valores
$$
 Y_{qj}(p)=\frac{R\,1_{p\ne q}\,1_{i_p\ne i}}{L_q}
     \sum_{x\in X_{qc}\cap X_{p c_p}}\frac1{\eta+B_i(x)},\qquad \eta>0.  \tag{2}
$$
Multiplico $w_{qj}$ por $1+Z_{qj}$ y normalizo por $N_q=1+\sum_j w_{qj}Z_{qj}$. Los $B_i$ corresponden al estado previo a la tanda. El primo propio se omite incluso al probar su lado equivocado. Por unicidad de la intersección,
$$
 0\le Y_{qj}\le C=\frac{R}{\eta\min L_p},\qquad
 \mathbb E Z_{qj}=z_{qj}
 =\frac1{L_q}\sum_{x\in X_{qc}}\frac{D_{\bar i,-q}(x)}{\eta+B_i(x)} .   \tag{3}
$$
La barra intercambia lados y el subíndice $-q$ retira el primo. Todas las esperanzas de un paso se condicionan al pasado. Por concavidad y por $B_i/(\eta+B_i)\le1$,
$$
 \sum_q L_q\mathbb E\log N_q
 \le H\log\left(1+\frac1H\sum_{i,x}\frac{B_i(x)D_{\bar i}(x)}{\eta+B_i(x)}\right)
 \le H\log 2 .                                                       \tag{4}
$$
Por otra parte $\operatorname{Var} Z_{qj}\le Cz_{qj}/K$. La desigualdad $\log t\ge1-1/t$ en $t=(1+Z)/(1+z)$ da
$$
 \mathbb E\log(1+Z)\ge\log(1+z)
 -\mathbb E\frac{(Z-z)^2}{(1+z)(1+Z)}
 \ge\log(1+z)-C/K .                                                  \tag{5}
$$
No hace falta concentración uniforme de las opciones en este paso.

### Potencial de la elección verdadera

Sea $m(x)=\min(D_P(x),D_Q(x))$, $y_i(x)=\eta+B_i(x)$. En la opción verdadera no se quita nada al lado contrario en (3). Por concavidad en la media de $L_q$ términos, añadiendo un cero si hace falta,
$$
 \sum_q L_q\log(1+z_{q j_q})
 \ge\sum_{i,x} D_i(x)\log(1+D_{\bar i}(x)/y_i(x))
 \ge\sum_{i,x} m(x)\log(1+m(x)/y_i(x)).                            \tag{6}
$$
Para $u\ge0$, $y>0$, aplicar la misma desigualdad de (5) en $(u+y)/(2y)$ da
$$
 u\log(1+u/y)\ge u\log 2+\frac{u-y}2+\frac{(u-y)^2}{2(u+y)}.
$$
Pongo $V=\sum_{i,x}|m(x)-y_i(x)|$. Usando $2\sum m=E-A$, $\sum_{i,x}y_i(x)\le H+2\eta M$ y Cauchy, el último miembro de (6) es al menos
$$
 H\log 2-(\log2+1/2)(R+A)-\eta M+\frac{V^2}{4(H+\eta M)}.            \tag{7}
$$
Finalmente $\Phi=\sum_q L_q\log w_{q j_q}\le0$ y al comienzo $\Phi\ge-H\log(2M)$. Restando (4) a (5)–(7) y sumando $J$ pasos, resulta
$$
 \frac1J\sum_{t=0}^{J-1}\mathbb E V_t^2
 \le 4(H+\eta M)\left(\frac{H\log(2M)}J+
 \frac{HC}K+(\log2+1/2)(R+A)+\eta M\right).                          \tag{8}
$$
Devuelvo la media aritmética de las $J$ distribuciones previas a las tandas, con grados $B_i$ promediados. Su error en (1) es a lo sumo $A+2\eta M+J^{-1}\sum V_t$. La esperanza se acota usando la raíz cuadrada del miembro derecho de (8). En particular existe tal palabra, sin tener que codificar el paso en que se detiene el proceso.

Escribo $l=\lceil\log_2(2M)\rceil$. Con $h\ge1$ entero pongo
$$
 \eta=1/h,\qquad J=hl,\qquad K=\lceil h^2R/\min L_p\rceil .           \tag{9}
$$
Así $C/K\le1/h$. Para $h=l$ se obtiene (1) incluso en esperanza si $A=o(M)$, con $JK=O(l^3 M^{2b-1})$. A precisión fija basta $h$ fijo suficientemente grande y $A/M$ suficientemente pequeño, y entonces $JK=O_h(M^{0.180})$. Se usan solo cálculos racionales en la reconstrucción. El exponente proviene de la longitud mínima de las filas y del número de primos, con el ahorro de $\log M$ en este último. Cada semilla $(p,i,c)$ cuesta $O(\log M)$ bits y la palabra incluye el orden de las consultas.

## 3. Unión pequeña. Una elección entera por primo

Para cada palabra de (9) defino $B=B_P+B_Q$ y
$$
 S=\{x:B(x)\ge1/2\}.
$$
Elijo en cada primo la clase con menos sitios fuera de $S$, desempatando por el menor representante. La unión $U'$ de estas clases se calcula sin usar ningún dato más. Con $e_B=\sum_{i,x}|B_i-D_i|$ se tiene
$$
              |U'|\le |S|+\sum_{x\notin S}(D_P+D_Q)
                    \le |U|+2 e_B .                                \tag{10}
$$
En efecto, la primera desigualdad compara cada fila con su verdadera opción. En $S\setminus U$ se cobra al menos $1/2$ de error y fuera de $S$ al menos la mitad del grado real, sobre conjuntos disjuntos. Quedan incluidas todas las etiquetas, aunque la clase elegida cambie.

Si $|U|=o(M)$ basta asignar lados por signos simétricos independientes. En un sitio de grado $D=D_P+D_Q$ el valor esperado de la diferencia absoluta es a lo sumo $\sqrt D$ por el segundo momento. Entonces $\mathbb E A\le\sqrt{|U|E}=o(M)$. Se pueden fijar los lados con ese tope antes del muestreo. Así (8)–(10) **producen una asignación entera de unión $o(M)$** con las $M^{0.180+o(1)}$ semillas. Incluso se pueden fijar antes los signos de todos los primos usando solo $O(\log M)$ bits adicionales. Basta escribir las etiquetas con $l$ bits y usar como bit de lado un producto escalar binario con un vector uniforme de $l$ bits más un bit común independiente. Los bits en dos etiquetas distintas son independientes por la diferencia no nula de los vectores, y eso basta para el segundo momento.

La reconstrucción permite emplear una palabra prefijada en cuanto a **primos consultados**. Para una asignación fija con $A=o(M)$ el error normalizado tiende a cero en probabilidad por (8). No se toma la intersección sobre todas las asignaciones. Como aplicación, sea $g_M$ el mínimo de $|U|/M$ en la franja. Para cada calendario aleatorio de (9) y signos aleatorios de dos en dos sea $g'_M$ el mínimo de $|U'|/M$ entre las palabras consistentes con esos datos, dejando libres las clases de los primos consultados. Si $g_M\to0$ en una sucesión, entonces $g'_M\to0$ en probabilidad allí para $h=l$, aplicando el argumento a un minimizador fijado antes de los sorteos. En el otro sentido $g'_M\ge g_M$ siempre.

### Una condición cuantitativa

Para $0<\delta,\rho\le1$ fijos bastaría que, con $h=\lceil(100/(\delta\rho))^2\rceil$, se tuviera para todo $M$ suficientemente grande
$$
                       \Pr[g'_M\ge\delta]\ge\rho .                   \tag{11}
$$
En efecto, si $g_M\le h^{-2}$, entonces $\mathbb E A\le M/h$ usando $H\le M$ eventualmente. Tomamos también $R\le M/h$. En (8), promediando en los signos, el primer factor es $\le8M$ y el paréntesis es $\le6M/h$, pues $\log 2<1$. Por (10) se obtiene
$$
        \mathbb E g'_M\le h^{-2}+6/h+2\sqrt{48/h}<\delta\rho .
$$
Por tanto (11) implicaría $g_M>h^{-2}$ eventualmente. Es una condición sobre las salidas de un algoritmo fijado de antemano, con $O_h(M^{0.180})$ clases de entrada. La codificación por sí sola no prueba (11).

### De nuevo las ternas

Partiendo de las nuevas clases de (10) de unión $o(M)$, se reconstruyen las dos listas completas, con el mínimo de $\lfloor M^{0.41}/3\rfloor$ pares por centro de B-340, en una subfamilia de masa recíproca $s-o(1)$. Doy las cuentas para precisar también el umbral original.

Sea $0<\xi<s/4$ fijo y $T=\lceil16/\xi^2\rceil$. Con unión $\le(\xi^2/T)M$, se retira toda fila con más de una fracción $\xi$ de sitios de grado actual $\le T$, actualizando después de cada borrado. Cada sitio justifica a lo sumo $T$ retiros, así que el coste es $\le\xi M$ incidencias. Se sortean lados independientes por fila restante y, en cada sitio, un emparejamiento uniforme de tamaño máximo entre los lados, independientemente dados los lados. Para una fila fija, dado su lado, la probabilidad de quedar suelta en un sitio de grado $d>T$ es $\le1/\sqrt T$. Es la media de la diferencia absoluta de tamaños dividida por $d$, por simetría y cambio de signos. En sus sitios estos sucesos son independientes por la unicidad del encuentro con cualquier otro primo. Para $m$ sitios de la fila, el momento exponencial a parámetro uno de la cuenta de fallos de grado alto es $\le\exp((e-1)m/\sqrt T)$. Por Markov la probabilidad de superar $(2/\sqrt T+M^{-0.1})m$ es $\le\exp(-M^{-0.1}m)$. Como $m\ge M^{0.41}-1$, se pueden imponer a la vez en todas las filas las cotas, que con el grado bajo dan una fracción de fallos $\le2\xi$ eventualmente.

Sean $E'$ la masa restante y $A_P,A_Q$ los números de incidencias sueltas. Se forman, en $q\in Q$, las parejas de índices $(0,1),(2,3),\ldots$. Para sus sitios $x,x+q$, los compañeros $p,r\in P$ dan la terna ordenada $p\xrightarrow{q}r$. Cada incidencia suelta en $Q$ arruina a lo sumo una pareja. Los extremos de las parejas del mismo centro son distintos por la unicidad de la intersección. Se conservan al menos $(1/2-2\xi)m-1$ parejas por centro, suficientes para el mínimo. Hay $(E'-A_P+A_Q)/2$ incidencias de $Q$. Por tanto la cuota de ternas es al menos
$$
 E'/4-A_P/4-A_Q-o(M)\ge(s/4-\xi/4-2\xi s-o(1))M .                 \tag{12}
$$
El mismo emparejamiento da la otra dirección, con disjunción en cada lista. Se puede imponer $1\le d_q\le\lfloor M^{0.010}\rfloor$ en todas las filas y usar los dos comienzos de cada lista por resto módulo $d_q$. Se pierden a lo sumo $2d_q$ sitios por fila en los extremos. Los emparejamientos se fijan antes de elegir los $d_q$. Al aplicar [B-340 §4.3](../ciclos_cubos/informe.md) se pierden $o(M)$ ternas uniformemente por sentido, con los mismos orígenes, agrupando caminos de una o dos ternas. El mínimo por centro se exige antes de ese recorte. Puesto que $1/4+2s<1$, ambos sentidos superan $(s/4-\xi)M$ después del recorte. Para unión $o(M)$ se pueden tomar tolerancias tendiendo a cero por diagonalización. Los datos se pueden elegir deterministamente, por ejemplo por búsqueda finita en las clases ya calculadas. Las listas obtenidas corresponden a **las nuevas clases**, sin pretensión de identidad con unas listas iniciales.

Si se demostrara el tope de B-340 §6.3, bastaría exigirlo para las clases de (10) y todas las subfamilias, particiones y listas válidas de esas salidas. En efecto (12) aplicado a esas clases daría (11) con $\rho=1$ y $\delta=\xi^2/T$. Esta condición sigue abierta.

### Transferencia al intervalo del #688

Cualquier $g_M\ge d>0$ eventual, incluso con $d=h^{-2}$, sirve. Sean $u=0.3679$, $v=0.3682$, de modo que $1/e<u<v<a/(1+a)$. Para toda elección en el corte $c<1/e$ se cobran por orden decreciente de primos las incidencias salvo la primera de cada sitio. En cada $n^u<p\le n^v$ hay $M=n/p+O(1)$ índices consecutivos en la clase. Los primos $M^a<q\le M^b$ son anteriores por $a(1-v)>v$ y dan clases completas por la inversibilidad de $p$ módulo $q$. Se cobran $\ge dM$ incidencias en esa fila. Con $W=\sum_{x=1}^n(D_{\rm total}(x)-1)_+$,
$$
       W/n\ge d\log(v/u)-o(1).
$$
A corte $c=\exp(-1-d\log(v/u)/2)$ la proporción de huecos es $1+\log c+W/n+o(1)>0$ eventualmente, por la misma cuenta de recíprocos de B-340 §1. Por monotonía se seguiría $\limsup\varepsilon_n\le c<1/e$. La deducción requiere probar una minoración como (11).

## 4. Si hay emparejamiento casi perfecto pero se desconoce el tamaño de la unión

Pruebo una segunda conclusión, con más muestras. Dada cualquier asignación con $A=o(M)$, hay un procedimiento que lee $M^{0.385+o(1)}$ primos con sus opciones verdaderas. Devuelve una **única asignación entera** $j'_q$ con grados $D'_i$ tales que
$$
 \sum_{i,x}|D'_i-D_i|=o(M),\qquad
 \sum_{q:j'_q\ne j_q}\sum_{x\in X_{q c_q}}\frac1{1+D_{i_q}(x)}=o(M).
                                                                         \tag{13}
$$
La segunda garantía cuenta como error incluso cambiar solo el lado. Para cada $T_0$ fijo esto recupera la opción verdadera en todas las incidencias de grado $\le T_0$ salvo $o(M)$. En particular recupera la opción de cada fila salvo masa recíproca $o(1)$ si los grados son acotados. En este último caso el número de semillas baja a $M^{0.180+o(1)}$. Las garantías son en probabilidad para cada asignación. Queda abierta la recuperación individual en las filas cuyos sitios tienen casi siempre grado creciente.

De la primera garantía se sigue que $A'=o(M)$ y que la diferencia simétrica entre las dos uniones es $o(M)$, por integridad. Por §1 se obtienen las dos cuotas totales de ternas, con las posiciones reales de estas clases. El mínimo por centro de B-340 se obtiene con la hipótesis de unión pequeña de §3. La forma sin esa hipótesis de (13) garantiza la cuota global aunque se pierda dicho mínimo.

### 4.1. Consultas lineales y cuadráticas

Conservo los $B_i$ de §2. Necesito reducir el efecto de grandes grados auténticos que $B_i$ haya subestimado en muy pocos puntos. Adapto la atenuación por clases de [B-203 §§2–3](../etapas_potencia/informe.md) al segundo momento. El coste de muestreo aquí usa que cada visitante toca una sola vez la fila de prueba.

Sea $L=\min L_q$. En una muestra marco cada primo independientemente con probabilidad $\theta=\min(1,l^3/\lceil\sqrt L\rceil)$ y registro las etiquetas y opciones de los marcados. Fijada una fila candidata $X_{qc}$, en cada sitio $x$ sea $d(x)$ el grado verdadero de los otros primos, de ambos lados o de uno fijado. El número $J_x$ de esos aciertos marcados es binomial de parámetros $d(x),\theta$. En la fila los $J_x$ son independientes, porque las etiquetas que los forman son disjuntas. Para $0\le G(x)\le1$ fijado antes de muestrear, se pueden estimar
$$
 Q_r=\frac1{L_q}\sum_{x\in X_{qc}}G(x)d(x)^r,\qquad r=1,2 ,
$$
sustituyendo $d$ por $J_x/\theta$ para $r=1$ y $d^2$ por
$$
             J_x/\theta+J_x(J_x-1)/\theta^2                         \tag{14}
$$
para $r=2$. Ambos son insesgados. Si $v=(1-\theta)/\theta$, las varianzas puntuales son $dv$ y $d(2d-1)^2v+2d(d-1)v^2$. En efecto (14) centrado es $(2d-1)\sum Y_p+2\sum_{p<p'}Y_pY_{p'}$ con $Y_p=1_{p\text{ marcado}}/\theta-1$ sobre los $d$ visitantes. Los monomios son ortogonales.

Por tanto para la estimación de $Q_r$, la varianza dividida por $(1+Q_r)^2$ es a lo sumo
$$
 \frac{v}{L}\quad(r=1),\qquad \frac{4v}{\sqrt L}+\frac{2v^2}{L}
                   \quad(r=2).                                      \tag{15}
$$
Para el término cúbico se usa $\sum G^2d^3\le(\sum Gd^2)^{3/2}$. Tomo la mediana de $2l+1$ muestras independientes en cada consulta de tabla. Por Chebyshev la probabilidad individual de exceder $l^{-1}(1+Q_r)$ es $O(1/l)$, de modo que el fallo de la mediana es a lo sumo $2^{2l+1}(O(1/l))^{l+1}$, menor que cualquier potencia inversa. Se permiten tablas de tamaño polinómico y un número polilogarítmico de consultas adaptativas con muestras frescas. En cada una las marcas pueden compartirse por toda la tabla, pues se suman probabilidades de fallo. Si solo se consulta $r=1$ basta $\theta=\min(1,l^3/L)$.

### 4.2. Un peso que controla el tercer momento

Para un entero $2\le k\le l$ construyo, con $O(l^2)$ consultas de tablas cuadráticas, $0\le G\le1$ con
$$
       \sum_x(1-G)\le 600H/k,\qquad
       \sum_x G D^3\le(1+8k^2)H.                                   \tag{16}
$$
Comienzo en $G=1$ y uso $Q_{qc}(G)=Q_2$ con $d=D_{-q}$ total. Los umbrales $T$ son $2^j k^2$ en orden descendente, comenzando con el primer $j\ge0$ que da $T\ge R^2$ y terminando en $j=0$. En la etapa de umbral $T$ se impone $Q_{qc}(G)\le2T$ para todas las clases. Trabajo en el suceso de estimaciones correctas, con $1/l\le1/32$.

Inicio una lista con las opciones $(q,c)$ de estimación al menos $T$. Cada miembro satisface $Q_{qc}\ge T/2$ y los excluidos tienen $Q_{qc}\le2T$ para siempre mientras $G$ solo disminuya. Sea $C(x)$ el número de clases de la lista que pasan por $x$, y sea $m$ la suma de sus $L_q$, contando todas las opciones. Si la lista no está vacía, para $\lambda=0,1/(4R),\ldots,1$ preparo la tabla
$$
                       G_\lambda=G(1-\lambda)^C
$$
con $0^0=1$. Una consulta fresca permite hallar el primer $\lambda$ para el que la masa de los miembros de estimación $\ge T/4$ es $\le m/2$. En $1$ todos dan cero, mientras que en $0$ y en el primer paso todos superan ese umbral por $C\le R$ y $(1-1/(4R))^C\ge3/4$. Así $\lambda'=\lambda-1/(4R)\ge\lambda/2$, y en $\lambda'$ una masa $>m/2$ tiene $Q_{qc}(G_{\lambda'})\ge T/8$.

Reemplazo $G$ por $G_\lambda$ y dejo en la lista solo los miembros de estimación $\ge T$ en ese $\lambda$. Se conservan las garantías de entrada, la masa se divide al menos por dos y salen miembros de forma definitiva para esta etapa. La masa inicial es $\le 2MR$, la mínima no nula $\ge1$, luego bastan $O(l)$ pasos. Con $Z(G)=\sum G D^2$, se tiene en cada paso
$$
 \sum(G-G_\lambda)\le\lambda m,\qquad
 Z(G)-Z(G_\lambda)\ge\lambda'\sum G_{\lambda'} C D^2
                         \ge\lambda mT/32 .                           \tag{17}
$$
En la segunda desigualdad se usa la serie geométrica y luego se suman los momentos por clase en $\lambda'$, con $D\ge D_{-q}$. Al entrar en la etapa $Q_{qc}(G)\le4T$ por el umbral anterior o por $D\le R$. Al sumar sobre las clases verdaderas sale $\sum G D(D-1)^2\le4TH$. Así $Z(G)\le H+2\sum GD(D-1)\le5\sqrt T H$ por Cauchy. Por (17) la etapa pierde $\le160H/\sqrt T$ de peso. La suma geométrica da la primera cota de (16). Al final $\sum G D(D-1)^2\le2k^2H$ y para $D\ge2$ vale $D^3\le4D(D-1)^2$. Esto da la segunda.

### 4.3. Identificar la opción mediante la omisión de su propio primo

Para cada $j=(i,c)$ uso el coste
$$
 a_{qj}=\left[\frac1{L_q}\sum_{x\in X_{qc}}\!
       G(x)\frac{1+D_{i,-q}(x)-B_i(x)}{1+B_i(x)}\right]_{[0,1]} .
                                                                         \tag{18}
$$
Los corchetes recortan al intervalo. Estimo el sumando que lleva $D_{i,-q}$ con una consulta lineal de peso $G/(1+B_i)$ y obtengo $\widehat a_{qj}$. Uniformemente $|a_{qj}-\widehat a_{qj}|\le4/l$. Si la parte lineal sin recortar es $\le3$, se aplica (15). Si supera 3, el resto está en $[-1,1]$ y ambas versiones se recortan a uno.

En la verdadera opción $1+D_{i,-q}=D_i$ sobre la fila. Sumando las partes positivas, con $e_B$ de (10), resulta
$$
 \sum_q L_q a_{q j_q}
 \le \sum_{i,x} G D_i(D_i-B_i)_+
 \le \sqrt{(1+8k^2)H e_B}.                                         \tag{19}
$$
Para la última desigualdad se usa Cauchy, $(D_i-B_i)_+\le D_i$ y (16). En cualquier otra opción $1+D_{i,-q}=1+D_i$ sobre la fila, incluso si solo se cambió de lado. La unidad que subsiste en este caso es la señal de recuperación.

Para distribuciones $u_{qj}$ por primo escribo $C_i$ para sus grados medios, $C_i^-$ para la parte que viene de opciones falsas. Minimizo con error $O(1)$ el funcional calculable
$$
 \mathcal L(u)=\sum_{i,x}|C_i-B_i|+\sum_{q,j}L_q u_{qj}\widehat a_{qj}.
                                                                         \tag{20}
$$
Con cada $k=2,\ldots,l$ hago el ensayo y elijo el mayor que da $\mathcal L(u)\le M/k$, con salida arbitraria si no existe. Por comparación con la opción verdadera en (19), cada $k$ fijo pasa cuando $e_B/M\to0$. El elegido tiende a infinito y $\mathcal L(u)=o(M)$. Estas afirmaciones valen en probabilidad por (8), usando la simultaneidad de las consultas. Para el caso separado de grado acotado se toma simplemente $G=1$ y se minimiza (20) una sola vez. Entonces (19) vale con $\sum D^3=O(M)$ y se prescinde de las consultas cuadráticas.

Justifico un método racional para (20). Abrevio por $P(u)$ su segundo sumando. Se empieza con $z=0$ en $[-1,1]^{2M}$. En cada paso se minimiza $P(u)+\langle z,C-B\rangle$ en un vértice, por separado en cada primo. Se actualiza $z$ sumando $M^{-3}(C-B)$ y recortando cada coordenada al intervalo. Se promedian los $M^4$ vértices obtenidos. En efecto, para cualquier $y$ de la caja el recorte no aumenta la distancia a $y$. Al desarrollar los cuadrados y sumar, la media de $\langle y-z,C-B\rangle$ se acota por
$$
       \frac{2M}{2 M^{-3}M^4}+\frac{M^{-3}}{2}\,2M R^2\le2 .
$$
En cada paso el valor minimizado es a lo sumo el mínimo de (20). Tomar para $y$ el signo de la desviación media da el error indicado.

Para **toda** propuesta $u$, incluso si se elige conociendo las estimaciones, (18) da
$$
 \sum_{i,x}\frac{C_i^-}{1+B_i}
 \le P(u)+4H/l+e_B+2\sum_{i,x}|C_i-B_i|+2\sum_x(1-G).                \tag{21}
$$
En efecto, para una opción falsa se puede minorar el coste por la media de $G/(1+B_i)$ menos la media de $G(B_i-D_i)_+/(1+B_i)$, ya que el primer término es $\le1$. Al sumar, el segundo cuesta a lo sumo $e_B+\sum|C_i-B_i|$ comparando $C_i$ con $B_i$. Retirar el factor $G$ del primer término cuesta a lo sumo $2\sum(1-G)+\sum|C_i-B_i|$. Esto prueba (21). En la propuesta elegida el lado derecho es $o(M)$. También
$$
       \sum_{i,x}\frac{D_i-(C_i-C_i^-)}{1+B_i}=o(M),                 \tag{22}
$$
pues $\sum |D_i-C_i|=o(M)$. El numerador no negativo representa la masa verdadera omitida por la propuesta.

### 4.4. Redondeo con una misma elección para ambas familias

Sea $Y$ una asignación aleatoria de ley producto con las probabilidades elegidas y $D^Y_i$ sus grados. El valor esperado de
$$
               \sum_{i,x}\frac{(D^Y_i-C_i)^2}{1+B_i}+P(Y)             \tag{23}
$$
es $o(M)$. En efecto la varianza en una coordenada es la suma de las varianzas por primo. Cada una está acotada por la probabilidad de diferir del indicador verdadero de ese primo en esa coordenada, pues centrar en la media minimiza el error cuadrático. Al sumar se obtienen precisamente los dos costes (21) y (22). El segundo término de (23) tiene esperanza $P(u)$.

Fijo los primos uno a uno tomando la opción que minimice la esperanza condicionada de (23), calculable con las medias y varianzas restantes. Se obtiene una asignación $Y$ con (23) de orden $o(M)$. Por Cauchy y $\sum_{i,x}(1+B_i)\le2M+H$ sale $\sum|D_i^Y-C_i|=o(M)$. Reaplico (21)–(22) a esa elección entera, con $P(Y)=o(M)$ y $\sum|D_i^Y-B_i|=o(M)$. En (22) puedo cambiar el denominador $1+B_i$ por $1+D_i$ a coste $\le e_B$, pues el numerador es a lo sumo $D_i$. Esto demuestra ambas conclusiones de (13) sin dar una sola terna.

### 4.5. Coste y lectura

En §4 se usan $O(l^3)$ tablas, $O(l)$ muestras por tabla y una media de $R\theta$ etiquetas por muestra. Se puede imponer como máximo $\lceil l^2(1+R\theta)\rceil$ etiquetas por muestra. En efecto, para su número $N$, $\mathbb E\exp(N)\le\exp((e-1)R\theta)$ y por Markov la probabilidad de violar alguna cota es $o(1)$. Así se gastan a lo sumo $M^{b-(1-b)/2+o(1)}=M^{0.385+o(1)}$ semillas en total. Si el grado es acotado el coste es $M^{2b-1+o(1)}$ por la variante lineal. Además de las semillas bastan los tamaños de las muestras y el convenio de desempate por orden de las opciones. Los tamaños cuestan un número polilogarítmico de bits. Ante muestras no válidas o incumplimientos de las reglas de parada se puede devolver una asignación fija.

Para conservar tiempo polinómico por palabra en §2, se puede redondear después de cada normalización a múltiplos de
$$
             1/N_0,\qquad N_0=4M^3[2(1+hR)]^J .
$$
Se toman las partes enteras tras multiplicar por $N_0$ y se distribuye el resto añadiendo una unidad a cada una de las primeras opciones necesarias. Cada nueva probabilidad difiere en $\le1/N_0$ de la normalizada. Por inducción, antes de redondear en el paso $t=1,\ldots,J$ cada probabilidad es al menos $(2M)^{-1}[2(1+hR)]^{-t}$, pues la normalización cuesta a lo sumo $1+C\le1+hR$ y el redondeo retiene al menos la mitad. La pérdida de logaritmo por paso y opción es $\le 2/M^2$ por el error relativo. En (8) se añade solo $2H/M^2$ al paréntesis. En (11) la misma cuenta vale eventualmente, usando $\log 2+1/2<3/2$ para absorberlo. El redondeo tiene longitud polilogarítmica y las sumas racionales intermedias de una etapa tienen longitud polinómica. Las potencias en §4.2 tienen exponente $\le R$ y se acumulan en un número polilogarítmico de etapas. En (20) se pueden usar denominadores comunes fijados con los datos de entrada y en (23) los marginales son múltiplos de $M^{-4}$. De ahí tiempo polinómico por palabra para las elecciones de (10) y (13). La enumeración de palabras o la búsqueda de listas adicionales es otro coste.

## 5. Qué impide continuar solo con intersecciones únicas

Doy un contraste asintótico para separar la escala de (13) de la recuperación de **todas** las clases de grado alto. Conserva los verdaderos primos y las longitudes de cada opción, y hasta permite obtener cada partición moviendo cada sitio en $\le\lceil M^{0.580}\rceil$, una fracción decreciente del paso. Se pierde la igualdad exacta del paso en los enteros. En particular no es una construcción para el #688.

Para cada $q\in F$ voy a partir $I$ en $q$ celdas, con tamaños exactamente $|X_{qc}|$ para $1\le c\le q$. Distingo en cada primo dos celdas de igual tamaño $m_q$. Siempre se pueden elegir dos de igual tamaño pues solo hay dos longitudes y $q\ge3$. Escojo las dos primeras si $M\bmod q\ge2$ y las dos últimas en caso contrario. Se cumplen simultáneamente las siguientes propiedades.

1. Toda celda de un primo corta en a lo sumo un sitio a **cualquiera de las dos distinguidas** de cualquier otro. No impongo la condición entre dos celdas no distinguidas.
2. Cualquier elección de una de las dos por primo tiene unión $O(M^{0.850})$. Por ello admite una partición con $A=o(M)$ y las dos listas de saltos entre índices consecutivos de §3 tras borrar masa $o(1)$. Incluso la extracción por bloques de B-340 §4.3 se conserva con los mismos índices y pasos aproximados.
3. Dada cualquier familia de $\exp(o(M^{0.583}))$ predicciones completas, hay una elección de tales celdas con la que **cada** predicción difiere en al menos $\tfrac14\sum_q m_q$ incidencias por cambio de celda, aun ignorando el lado.

**Construcción.** Divido $I$ en $J_*=\lceil M^{0.420}\rceil$ intervalos consecutivos, de tamaños $\lfloor M/J_*\rfloor$ o $\lceil M/J_*\rceil$. Numero los intervalos por $t=0,\ldots,J_*-1$. Tomo un primo $g$ en $(M^{0.429},M^{0.430}]$ por la cuenta de recíprocos. Se cumple $J_*<g$ para $M$ grande. En cada intervalo reservo dos copias disjuntas de $\mathbb F_g$, en total $2J_* g=O(M^{0.850})$ sitios. A las etiquetas asigno parejas distintas $(h_q,v_q)$ de elementos del cuerpo, usando $\le\lceil R/g\rceil$ pendientes $h_q$ al agotar las ordenadas antes de cambiar de pendiente. Caben porque $R<g^2$.

Cada intervalo es más corto que cualquier paso. Para las dos celdas distinguidas de un primo, una en cada copia, muevo el sitio de la clase original que cae en el intervalo $t$, si existe, a la posición
$$
                     h_q t+v_q\quad\text{de esa copia}.              \tag{24}
$$
Dos etiquetas tienen a lo sumo un encuentro por copia, pues $J_*<g$. En cada posición coinciden a lo sumo $\lceil R/g\rceil=O(M^{0.161})$ filas distinguidas. Las dos de un primo son disjuntas.

Completo por separado la partición de cada $q$. En cada intervalo $t$ asigno los sitios de la reserva aún libres para $q$ a clases distintas de $q$ que tenían originalmente un sitio allí. Para un sitio evito las clases ya usadas en ese intervalo y las que en intervalos anteriores ya hayan encontrado alguna de las filas distinguidas de los demás primos presentes en ese sitio. Esto excluye a lo sumo
$$
         2g + \lceil R/g\rceil\lceil M^{0.417}\rceil
                  = O(M^{0.578}) = o(M^{0.580})
$$
clases. La segunda cantidad cuenta los sitios anteriores de las filas que estoy evitando. Hay tantas clases disponibles antes de las exclusiones como sitios en el intervalo, de orden $M^{0.580}$. Asigno luego por biyección los sitios fuera de la reserva a las clases restantes del intervalo, pues allí no aparecen filas distinguidas. Se ha hecho una permutación por primo dentro de cada intervalo y se cumple 1.

Los índices siguen en su orden original y los extremos de cualquier salto de índice $d$ se han movido en $\le\lceil M^{0.580}\rceil$ cada uno. En particular el salto es $d q+O(M^{0.580})$. El borrado y el emparejamiento de §3 dan las dos listas. Para ver que se conservan también las agrupaciones de B-340, una ventana de $\lceil M^{0.910}\rceil$ sitios tiene en cada fila $M^{0.910}/q+O(1)$ sitios si es completa, con la correspondiente cota superior en el resto. Basta ensanchar o contraer los extremos por el máximo desplazamiento. Los saltos que atraviesan un extremo cuestan $O(d_q)$ por fila, y los bloques de $\lceil M^{0.320}\rceil$ índices son $O(M^{0.590})$ por ventana y $O(M^{0.007})$ por etiqueta allí. Al excluir un sitio en un camino, el otro extremo de su terna sigue a distancia $O(M^{0.010+0.590})$, luego tiene $O(1+M^{0.010+0.590-0.583})$ posibilidades en la fila extrema. Estas son todas las estimaciones métricas de B-340 §4.3. La unicidad del encuentro y la disjunción dan las mismas multiplicidades tras extraer las aristas paralelas y las mismas cotas de conflictos entre caminos. Así se conserva la pérdida $O(M^{0.9935})$ de la extracción dentro de las ventanas. Los índices cortos se conservan en las agrupaciones. Lo que falla es que al sumar los saltos en un ciclo se obtenga en general una relación exactamente nula entre los múltiplos de los primos.

**Incertidumbre de las opciones.** Elijo entre las dos celdas por bits justos independientes. Sea $H_* = \sum m_q\sim sM$. Frente a una predicción fija la masa de aciertos está dominada por $\sum m_q B_q$ para bits justos independientes $B_q$. Aplicando Markov a la exponencial y $\cosh t\le\exp(t^2/2)$,
$$
 \Pr\left[\sum m_q B_q\ge3H_*/4\right]
 \le\exp\left(-\frac{H_*^2}{8\sum m_q^2}\right)
 \le\exp(-cM^{0.583})                                                \tag{25}
$$
con $c>0$ fijo, pues $m_q\le\lceil M^{0.417}\rceil$. Esto prueba 3 por unión. La familia de salidas de cualquier descodificador fijo con palabras de $M^{0.385+o(1)}$ bits cabe en esta prueba, aunque los datos y la partición se decidan una vez vistos los bits. Las garantías (1), (10) y (13) siguen siendo aplicables en este modelo porque en el cálculo solo intervienen encuentros de una opción en prueba con una fila verdadera. La prohibición de (25) atañe a recuperar el nombre de la celda original en masa $s-o(1)$.

Así la información de todas las ternas sí tiene una función en B-340 §5.2. Para la reducción del máximo a nuevas clases y para los grados ya he eliminado esa información. Para recuperar las clases originales en las filas de concentración alta habría que aprovechar, por ejemplo, el valor de los pasos en $I$. Tampoco basta el pequeño número de palabras para deducir una pérdida fija. En este contraste (11) es falsa pese a la misma cota para el número de palabras.

### 5.1. Desplazamientos arbitrariamente lentos en las filas elegibles

Hay un contraste más próximo a los saltos exactos si solo exigimos que las **dos opciones distinguidas** conserven la geometría de cada primo. Sea $H_0=H_0(M)\to\infty$ entero, $H_0=M^{o(1)}$, por ejemplo $\lceil\log\log\log M\rceil$ para $M$ grande. Se pueden mover todos sus sitios una distancia $\le H_0$, conservando la unicidad del encuentro entre opciones distinguidas y logrando a la vez unión $O(M/H_0)$ para **toda** selección. La segunda propiedad de §5 con esta nueva cota y la tercera siguen vigentes. Se pueden incluso completar todas las particiones con la primera propiedad, si se deja libre el desplazamiento de las opciones no distinguidas.

**Prueba.** Parto $I$ en intervalos consecutivos de $H_0$ sitios salvo un posible resto. Para cada primo tomo dos clases distintas uniformemente sin reposición entre las de la longitud más frecuente, con independencia entre primos. Presento el argumento para todo primo $q$ y todo intervalo $J$ a la vez. Una fila fija de $r\ne q$ puede coincidir con una fila fija de $q$ en dos intervalos distintos solo si
$$
      0<|j|\le M/q,\qquad k\ne0,\qquad |j q-k r|\le2H_0               \tag{26}
$$
para algunos enteros $j,k$, pues se restan los dos pares de sitios originales. Para cada $j$ y cada error entero en ese rango, el entero $jq$ menos el error es no nulo, de módulo $\le M+2H_0$. Tiene a lo sumo un divisor primo en $F$. Por ello hay $O(H_0 M^{0.417})$ etiquetas $r$ posibles para (26). Cada una tiene probabilidad $O(H_0 M^{-0.583})$ de presentar en $J$ al menos una clase elegida, pues hay $\ge r/2$ clases de la longitud más frecuente y a lo sumo $H_0$ restos presentes. Estas presencias son independientes entre $r$ para $q,J$ fijos.

La media de la cuenta es $O(H_0^2 M^{-0.166})$. La probabilidad de encontrar al menos 12 etiquetas es a lo sumo la potencia duodécima de esa media dividida por $12!$, sumando sobre subconjuntos de tamaño 12. La unión sobre $\le M^{1.590}$ parejas $q,J$ sigue siendo $o(1)$ porque $12\cdot0.166>1.590$. Fijo un sorteo en que hay como máximo once en cada caso.

Dentro de cada intervalo completo hago un grafo de las clases elegidas presentes. Uno entre sí las de un mismo primo, y dos de primos diferentes si cumplen (26) sus primos. El grado máximo es $\le1+2\cdot11=23$. Basta colorear codiciosamente con 24 colores. Muevo cada sitio al lugar de su color en su intervalo. En el resto, si existe, lo dejo intacto. Ninguna fila se repite en un intervalo. Las dos de un mismo primo siguen disjuntas. Dos filas de primos distintos con dos encuentros después del cambio forzarían (26), y al menos uno de los encuentros sería en un intervalo completo, en contra de la coloración. La unión se acota por $24M/H_0+H_0$. Como el desplazamiento es ahora menor, valen de nuevo los recuentos de ventanas, bloques y conflictos del §5.

**Completar las particiones.** En esta variante los desplazamientos pequeños se limitan a las dos opciones elegibles. Sobre los sitios enlazo dos distintos si los contiene una misma fila distinguida. El grado máximo $\Delta$ es $\le M^{0.417+o(1)}$. En efecto, en un intervalo dado el número de etiquetas presentes tiene media $O(H_0)$ por la suma de recíprocos. Con probabilidad $1-o(1)$ son $O(H_0+\log M)$ en todos los intervalos, por la misma cota exponencial usada en §3 y unión, condición que se impone al elegir el sorteo. Cada una aporta a lo sumo dos filas y cada fila a lo sumo $\lceil M^{0.417}\rceil$ sitios.

Para completar en $q$ las otras $q-2$ celdas, elijo una partición de los sitios restantes con las longitudes prescritas que minimice las aristas internas. Si $x$ toca otra posición de su celda, busco $y$ de otra celda tal que la celda de $y$ no contenga vecinos de $x$ y que $y$ no tenga vecinos en la de $x$. Se excluyen a lo sumo $(2\Delta+1)\lceil M^{0.417}\rceil=o(M)$ sitios, entre los $M-O(M^{0.417})$ restantes. Intercambiar $x,y$ disminuye las aristas internas. De aquí que cada otra celda sea independiente y se cumpla la primera propiedad de §5. El intercambio solo se usa para la existencia de las particiones auxiliares.

Con ello, incluso acercar los sitios individualmente a sus progresiones con un error entero que diverge tan despacio como se quiera permite saturar la cuota de los dos sentidos en el modelo. En cambio, un desplazamiento **constante en la fila** conservaría el paso y, salvo las cuestiones de extremos, solo cambiaría la clase. La libertad sitio a sitio es esencial al argumento.

### 5.2. Con las mismas clases de partida, el desplazamiento único deja una unión de densidad positiva

Para las **mismas parejas sorteadas** en §5.1 hay un contraste en los enteros sin deformar. Con probabilidad $1-o(1)$ se cumple lo siguiente a la vez para toda subfamilia $C\subset F$ y toda elección posterior, en cada $q\in C$, de una de las dos clases de partida más un desplazamiento entero $|z|\le H_0$ fijo en la fila. Usando las clases completas resultantes en $I$,
$$
              \frac{|U_C|}{M}=1-\exp\left(-\sum_{q\in C}1/q\right)+o(1).
                                                                         \tag{27}
$$
En particular la franja completa ocupa $7/590+o(1)$, frente a $o(1)$ en §5.1. Se pueden usar también solo los puntos trasladados que queden en $I$, pues cada extremo afecta a lo sumo un punto por fila. La idea de permitir elecciones en menús típicos tiene como contexto el trabajo contemporáneo B-343, en la franja de los cubos. Pruebo aquí (27) directamente, con independencia entre etiquetas y con las dos opciones base dependientes en cada etiqueta.

**Estimación uniforme para un pasado fijo.** Dado $W\subset I$, pongo $f=1_W-|W|/M$ y
$$
     Z(q,c)=\frac qM\sum_{x\in X_{qc}} f(x).
$$
Para $Q<q\le 2Q$ en $F$ y $c$ uniforme módulo $q$, se tiene
$$
          \sum_q \mathbb E_c |Z(q,c)|^2
             \ll 1+Q^2\log M/M.                                    \tag{28}
$$
En efecto, con $e(t)=\exp(2\pi\mathrm i t)$, por ortogonalidad el sumando es $M^{-2}\sum_{j=1}^{q-1}|\sum_x f(x)e(jx/q)|^2$. Las frecuencias son distintas y distan al menos $1/(4Q^2)$ en el círculo. Para la matriz de esos caracteres, el producto con su adjunta tiene en cada fila suma de módulos $\ll M+Q^2\log M$, por la serie geométrica y suma armónica en las distancias ordenadas por cada lado. Su forma cuadrática se acota por esa constante por la norma cuadrática al cuadrado, aplicando $2|uv|\le |u|^2+|v|^2$. Por dualidad la norma al cuadrado de la matriz tiene la misma cota, y $\sum |f|^2\le M$ da (28).

**Orden de revelación.** Divido la franja en bloques diádicos $(Q,2Q]$, recortados si procede. Sea $K$ el número de primos de un bloque y
$$
      \alpha=\left(\frac{\log(10+10H_0)}{\log M}\right)^{1/4}=o(1).
$$
Los bloques con $K<\alpha Q/\log M$ suman masa recíproca $O(\alpha)$. Para cada bloque restante revelo las clases por orden aleatorio uniforme sin reposición, independiente de los otros bloques y de las clases, procesando los bloques de menor a mayor. Fijo previamente, por nombre de primo y para todo el prefijo hasta $2Q$, las decisiones de omitirlo o de elegir una de las dos alternativas con su desplazamiento. La decisión codifica un índice y un desplazamiento, sin fijar el valor del residuo que se va a sortear.

Sea $W$ la unión de las elegidas hasta ahora. Hasta que queden menos de $\alpha K$ etiquetas, el próximo primo es uniforme entre al menos $\alpha K$ de ellos. Dado el pasado y el primo, cada clase ofrecida tiene probabilidad puntual $\le2/q$, también después de trasladarla. Por (28) y Markov, la probabilidad condicional de que alguna opción de ese primo tenga $|Z|>1/\log M$ está acotada por
$$
   \frac{O(H_0\log^2 M)}{\alpha K}(1+Q^2\log M/M)
                         \le M^{-0.410+o(1)} .                       \tag{29}
$$
Solo se usa (28) para el conjunto $W$ ya revelado. Se puede fijar la cota $M^{-0.4}$ eventualmente. Por iteración en cualquier conjunto de pasos y unión, la probabilidad de $\ge\alpha K$ fallos en estos pasos es $\le 2^K M^{-0.4\alpha K}$. El exponente logarítmico es $\le-0.3\alpha^2 Q$ eventualmente. El número de prefijos de decisiones es a lo sumo
$$
             (3+4H_0)^{O(Q/\log M)}=\exp(O(\alpha^4 Q)).
$$
Por unión en prefijos y bloques la conclusión vale con probabilidad $1-o(1)$ a la vez para todas las decisiones. Solo ahora puede elegirse cada clase en función de todas las demás. Incluyendo las últimas $\lceil\alpha K\rceil$ etiquetas de cada bloque, los primos con posible fallo tienen masa total $O(\alpha)+o(1)$ en cada ejecución.

Al añadir una clase sin fallo se multiplica la fracción todavía libre por $1-1/q$ con error aditivo $O(1/(q\log M)+1/M)$, por la definición de $Z$ y el redondeo en la longitud. En las excepciones el error es $O(1/q)$. Las omisiones no cambian la fracción. Los errores se pueden sumar pues los multiplicadores son $\le1$. Se llega a (27) usando $\sum_{q\in F}1/q^2=o(1)$. La conclusión no menciona el orden, luego también vale con probabilidad $1-o(1)$ en las parejas de clases solas. Se puede exigir a la vez el suceso favorable de §5.1.

Esto distingue dos pruebas de estabilidad con las mismas entradas y el mismo margen de movimiento. (27) requiere el sorteo de las parejas **antes** de las elecciones. Falta una cota para las entradas libres de (11). Una asignación extremal podría no resultar accesible desde ninguna de las parejas típicas.

## 6. Qué predice la palabra sobre las clases verdaderas. Un margen fijo para menús

La recuperación de §3 y la criba elemental (28) permiten probar una separación uniforme para familias de menús, incluso correlacionados dentro de grupos. Primero describo una consecuencia determinista para las clases libres del problema local.

### 6.1. Una lista de máscaras y conjuntos de opciones

Para cada $M$ suficientemente grande hay una familia explícita de
$\exp(O(M^{0.180}\log M))$ máscaras $S\subset I$, cada una de tamaño $\le M/100$, con la propiedad siguiente. Si $|U|\le10^{-5}M$, alguna de esas máscaras predice las clases verdaderas en masa recíproca $\ge0.0008$ en el sentido de
$$
      \mathcal C_q(S)=\{c:\ (q/M)|X_{qc}\cap S|\ge1/10\},\qquad
      \sum_{q:c_q\in\mathcal C_q(S)}\frac1q\ge0.0008 .                \tag{30}
$$
Para todo $S$ de ese tamaño, la lista tiene el coste
$$
       \sum_{Q<q\le 2Q,\ q\in F}\frac{|\mathcal C_q(S)|}{q}
         \ll \frac{|S|}{M}\left(1+\frac{Q^2\log M}{M}\right).         \tag{31}
$$

**Prueba.** La familia consiste en las máscaras de (10) de tamaño permitido obtenidas con $h=10^6$, permitiendo todas las palabras. Eventualmente $0.0119M\le E\le H\le0.012M$, por ejemplo por las cotas alternadas de $\log(1+7/583)$, y $R/M\le10^{-6}$. Fijo lados con $A\le\sqrt{|U|E}<0.000347M$. Usando $\log 2+1/2<1.2$ en (8) hay una palabra con
$$
 \frac{e_B}{M}\le 0.000349+
  \sqrt{4(0.012001)(0.000000024+1.2\cdot0.000348+0.000001+o(1))}
   <0.0049.
$$
Se admite el redondeo de §4.5. Por (10) y su prueba la máscara tiene $|S|/M<0.00001+0.0098<0.01$ y deja fuera $<0.0098M$ incidencias verdaderas. Los primos cuya opción verdadera no está en la lista contribuyen en $S$ a lo sumo $0.1M\sum 1/q\le0.0012M$. Quedan al menos $0.0009M$ incidencias en las opciones previstas, suficientes tras descontar $R$ de redondeos. Para (31) uso (28) con $W=S$, reteniendo el factor $|S|/M$ por $\sum f^2\le |S|$. Cada opción de la lista tiene $Z(q,c)\ge0.1-(1+q/M)/100>0.08$ eventualmente.

Hay una versión de (30) para unión $o(M)$. Con $h=l$ se puede tomar una máscara de tamaño $o(M)$ y exigir $(q/M)|X_{qc}\cap S|\ge1-\epsilon$ para cualquier $\epsilon>0$ fijo pequeño. La masa recíproca que pierde su opción verdadera es $o(1)$ porque fuera de $S$ hay $o(M)$ incidencias y el redondeo cuesta $R$. Por diagonalización se puede hacer $\epsilon\to0$. Se conserva (31). En particular, para cualquier $\zeta>0$ fijo, la lista contiene la opción verdadera y tiene tamaño $\le M^{0.180+\zeta}$ salvo masa recíproca $o(1)$, por suma de (31) y Markov en los primos. Aquí la palabra identifica conjuntos de alternativas en las propias etiquetas originales incluso cuando casi todos los grados son grandes.

### 6.2. Densidad positiva con grupos aleatorios

Fijo $\lambda<0.410$, $0.180<\sigma<0.583$, $0<\nu<\sigma$ y una constante $C_0>0$. Se dan hasta $\exp(M^\nu)$ sistemas de menús de clases en $F$. En cada sistema se parte $F$ de antemano en grupos $G$ con $\sum_{q\in G}1/q\le M^{-\sigma}$. Los menús son aleatorios. Para cada $q\in G$ y cada $c$ supongo
$$
   \Pr(c\text{ ofrecida en }q\mid\text{menús de los demás grupos})
                         \le C_0 M^\lambda/q                          \tag{32}
$$
casi seguramente, dentro de ese sistema. Se permiten dependencias arbitrarias dentro de cada grupo y entre sistemas. Con probabilidad $1-o(1)$ se cumple lo siguiente a la vez en **todos** ellos. Si una selección de una clase por primo tiene $|U|\le10^{-5}M$, al menos $0.0004$ de masa recíproca usa clases no ofrecidas en el sistema. En particular, si todas las clases escogidas están en los menús,
$$
                             |U|/M>10^{-5}.                           \tag{33}
$$
Se eligen el sistema y las clases después de observarlo todo.

**Prueba.** Para una máscara fija de §6.1 pongo $Y_G=\sum_{q\in G}q^{-1}1_{\{\text{menú de }q\text{ toca }\mathcal C_q(S)\}}$. La media condicional de $Y_G$ dados los demás grupos es a lo sumo $b_G=C_0 M^\lambda\sum_{q\in G}|\mathcal C_q(S)|/q^2$. Por (31),
$$
       \sum_G b_G\ll M^\lambda\sum_Q (1/Q+Q\log M/M)
              \ll M^{\lambda-0.583}+M^{\lambda-0.410}\log M=o(1)
$$
sumando en bloques diádicos. Como $0\le M^\sigma Y_G\le1$, la cuerda de la exponencial da una media condicional de $\exp(M^\sigma Y_G)$ a lo sumo $\exp(2M^\sigma b_G)$. Se quita un factor cada vez por esperanza condicionada. Markov acota la probabilidad de $\sum_G Y_G\ge0.0004$ por $\exp(-0.0002 M^\sigma)$ eventualmente. Esto permite la unión sobre todos los sistemas y todas las máscaras de (30). Ahora aplico (30) a la selección final. La máscara puede depender de ella. Quedan $\ge0.0004$ de masa fuera de las ofertas.

Por ejemplo, en §5.2 pueden ofrecerse los desplazamientos únicos $|z|\le M^{0.409}$ de las dos clases sorteadas por primo. Se aplica (32) con grupos unitarios por la cota $2/q$ por clase de partida y por unión. Incluso se pueden añadir, a todas las ofertas de cada primo, traslaciones prescritas por una palabra de §4 elegida al final. Para cada palabra esa traslación se calcula sin consultar los menús. Hay $\le\exp(M^{0.5})$ palabras posibles eventualmente, y se puede tomar $\sigma=0.55$. En otro régimen, con $\sigma=0.19$, se permite correlación arbitraria dentro de cada grupo de hasta $\lfloor M^{0.393}\rfloor$ etiquetas, suponiendo (32) entre grupos. La idea de quitar factores por grupos aparece en B-343 §8.2 para los cubos. Aquí la unión de sucesos se paga con la familia de máscaras de B-344 en la franja local.

### 6.3. Margen en el intervalo original con una sola franja restringida

Con los mismos $u,v$ de §3 y $d=10^{-5}$, pongo
$$
 c_*=\exp(-1-d\log(v/u)/2),\qquad
              F_n^*=\{q\text{ primo}:n^v<q\le n^{3/8}\}.              \tag{34}
$$
Considero una asignación de una clase por primo $n^{c_*}<q\le n$, sobre $[1,n]$. Solo en $F_n^*$ hay menús aleatorios, divididos de antemano en grupos de a lo sumo $n^{0.24}$ etiquetas. Para cada $q$ y cada clase de ese primo pido probabilidad de oferta $\le C_0 n^{0.258}/q$ condicionada a los menús de todos los otros grupos. Con probabilidad $1-o(1)$ vale simultáneamente para todas las asignaciones lo siguiente.

* Si las excepciones a los menús en $F_n^*$ tienen masa recíproca $<0.0004$, quedan más de $\tfrac14 d\log(v/u)n$ huecos.
* En consecuencia una cobertura al corte $c_*$ tendría que usar clases externas de masa recíproca $\ge0.0004$ en esa franja. Se permite elegir libremente en los demás primos.

**Prueba.** Fijo $n^u<p\le n^v$ y fijo cualquiera de sus orígenes $1\le c_p\le p$. Escribo sus sitios como $c_p+(j-1)p$, $1\le j\le M$ con $M=n/p+O(1)$. Entonces $F$ de §1 se incluye en $F_n^*$ por $a(1-v)>v$ y $b(1-u)<3/8$. El menú de $q\in F$ pasa a los índices $j$ aplicando a cada oferta $c$ la biyección
$$
                        c\mapsto 1+(c-c_p)p^{-1}\pmod q .
$$
Al olvidar las ofertas fuera de $F$ se mantiene la cota condicional por la propiedad de la esperanza iterada. Los grupos restringidos tienen masa $\le n^{0.24} M^{-0.583}\le M^{-0.19}$ y $n^{0.258}\le M^{0.409}$ eventualmente, pues $0.24<0.393(1-v)$ y $0.258<0.409(1-v)$. Se aplica §6.2 con $\lambda=0.409$ y $\sigma=0.19$. Para este $p,c_p$ la probabilidad de alguna infracción es $\le\exp(-c' M^{0.19})$ con $c'>0$ fijo por la prueba de (33). Hay a lo sumo $n^2$ elecciones de $p,c_p$ y $M\ge n^{1-v}/2$, luego se puede imponer la conclusión en todas a la vez. No se requiere independencia entre filas.

Fijo ahora la asignación completa tras observar los menús. En cada fila el coste recíproco de las excepciones entre los $q$ de $F$ es a lo sumo el global. Si este es $<0.0004$, la unión en índices de la fila tiene tamaño $>d M$, por la afirmación previa a (33). Estos sitios ya los ocuparon primos mayores que $p$ y se pagan con la incidencia de $p$ en la cuenta de $W$ de §3. La proporción de huecos es al menos $d\log(v/u)/2-o(1)$, como se quería.

El sorteo en (34) afecta a los menús antes de optimizar el perfil completo. Una mera traslación común al azar de una asignación extremal no suministra (32). Por ejemplo si se traduce por un solo entero entre $1$ y $n$ y se proporciona una oferta por primo, tres de esas ofertas en otros grupos ya determinan la traslación conocida la asignación, pues el producto de los tres primos es mayor que $n$. El condicional sería uno en la oferta trasladada.

**Qué queda.** (33) es un margen fijo bajo una hipótesis de oferta. La condición (32) no se ha deducido de ninguna elección extremal. En concreto, si las ofertas fueran las propias clases de una palabra fijada y nada más, su probabilidad puntual en esas clases sería uno. El paso a clases libres requiere información aritmética adicional. Una prueba posible sería acotar para una fracción positiva de calendarios, uniformemente en todas las clases de sus semillas, la masa recíproca de primos con $\mathcal C_q(S)\ne\varnothing$ para las máscaras pequeñas de (30). En la versión $o(M)$ bastaría un déficit fijo respecto a $s$ usando el umbral $1-\epsilon$ y máscaras de densidad suficientemente pequeña. En efecto el sorteo de (9) para un minimizador fijado antes del calendario produce con probabilidad $1-o(1)$ una máscara que alcanza masa $s-o(1)$ si $g_M\to0$. El primer ensayo sería aprovechar que todas las puntuaciones de una tanda se calculan con las mismas progresiones de muestra, y comparar las listas de dos tandas disjuntas por primo. (31) solo limita la suma de las longitudes de las listas y permite que todas sean no vacías.

## 7. Relevo, alcance y controles de autor

El 28 de diciembre de 2026 UTC, lote 238, ficha B-344, rama `r20/ternas_bidireccionales`. Base reservada `605f70b620a45ff9686237aba5742e82ea6626c8` y copia `b416a199ffb3f5db0628126240102a51476c251a`, estado, prioridad y catálogo 142/15/297. Solo cambia la reserva entre ambas. Sin remoto configurado. Cotejé también la referencia local `main` en `4684204fea0ca11989671146cba12869878c4c3b`, versiones 143/15/305. Allí figuran ya la integración condicional de la séptima parte y otros trabajos del mismo turno. Se mantienen B-344, su reserva, las fuentes de la ficha y los verificadores de partida. No incorporé cambios de esa rama a la copia. El reinicio interrumpió al primer productor antes de entregar los ficheros. Sus mensajes de autor sobre (1)–(10) y la dirección de las consultas cuadráticas se recibieron por el orquestador. Ambos productores forman parte de la misma autoría.

**Fuentes de la ficha cotejadas por SHA-256**

| Fichero | SHA-256 |
| --- | --- |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/ciclos_cubos/alcance.md` | `b7523ff8cdfe6c808782da74ed6c49f9cb315a5376a4d416b627c95466960495` |
| `research/packets/ciclos_cubos/informe.md` | `00f7143f57e5bd7be66e976d932cc5b372717268340cd2debc487a95b4993967` |
| `research/reviews/lectura_ciclos340/informe.md` | `d1db2c8f1ae6de9b28a325756341bfe93fd020942d06a0d46c725aad1870c295` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/umbral_filas/alcance.md` | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |

El antecedente directo es B-340 §§1 y 4–6 con el dictamen de `lectura_ciclos340`. De la recuperación por etiquetas **con** la lista dirigida se pasa a la predicción de ambos grados y de nuevas clases que sirven para el máximo **sin** la lista. Sigue sin obtenerse una identificación de todas las clases iniciales. En B-330 el ejemplo con muchas filas señaladas obliga a controlar también a los visitantes, y el máximo después del muestreo es un precedente de (11). Conservo de los relevos de B-333 y B-336 la distinción entre índices y sitios verdaderos y el cobro por orden de primos. No uso la hipótesis abierta de los cubos.

Como antecedente adicional consulté B-203, `research/packets/etapas_potencia/informe.md`, SHA-256 `a3ee959b41bf608ec7fdc31dd999c498d0dd4a626bc795d8dffad7ffd3326aaf`, en particular la atenuación por etapas de §§2–3. La prueba de §4.2 se incluye entera. Consulté parcialmente el diario, el catálogo general, los intentos y antecedentes contextuales, y las aportaciones concurrentes B-342, B-343, B-345 y el comienzo de B-346 en la referencia indicada. El uso del condicionamiento por grupos se inspira en B-343 §8.2, `research/packets/patrones_cubos/informe.md` con SHA-256 `4d60bfb75e7b79745148c75e7cd3a23f0258cb7c2ccea9715c677e0667608165`. El muestreo en el intervalo global de B-345 y B-346 tiene otro objetivo. Las demostraciones de §§2–6 no presuponen resultados nuevos de esas aportaciones.

### Reproducción del cálculo

Python 3.12.14, biblioteca estándar, sin archivos de entrada. Desde la raíz, para cada `archivo=research/packets/<carpeta>/verificar.py` de la tabla ejecuté

```sh
python3 -B "$archivo"
python3 -B -O "$archivo"
python3 -B "$archivo" --self-test
python3 -B -O "$archivo" --self-test
```

En los dieciséis procesos impuse por separado siete segundos de pared, siete de CPU y $2\cdot10^9$ bytes de espacio de direcciones. El mayor tiempo de la serie fue inferior a 2.5 s y el pico de memoria residente entre los procesos hijos fue de 20 460 KiB. Las dos ejecuciones ordinarias devuelven 0 con `CONTROL_OK`, las dos adversas 10 con `VIOLATION:`, sin salida de error. Coinciden los bytes con y sin optimización en cada caso. Las dos últimas columnas dan los primeros dieciséis dígitos hexadecimales del SHA-256 de la salida estándar.

| Carpeta | SHA-256 del verificador | Ordinario | Adverso |
| --- | --- | --- | --- |
| `ciclos_cubos` | `d8d0bf170906191395a8f275c1b39ebd8f5f11ce09a9b4f2cc6fce9a9e7b8970` | `6c8958432698508f` | `a5d6f2db3dd596c0` |
| `vecinos_fijos` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` | `3441b72c94807a1e` | `1ab22e14e88b034a` |
| `etapas_potencia` | `4b7c6640fc5091fca7132728fe8da68a5f5a789aec2df864da92f3eab25d1385` | `5ff2ebdd527523c6` | `44539418e00dd1fc` |
| `ternas_bidireccionales` | `8c19cb61706a7c686277ca3c8b69896256fa312cfabd6f66e2c9bedcd919eef4` | `8c086814db6f12fa` | `eed7543a6bbe45ca` |

La salida del [control propio](verificar.py) en los dos modos es

```text
CONTROL_OK ('697/5000000', '20239/362880000') (4, 709) (120, 16, 20) (11351, 2019, 4, 4) (576, 6) (1, '32/243') (116, '1/4') (81, 4161, 876, 4) (37356, 108880, 413, 20, 510, 519) (28, 80, 10, 1011, 2) (14, 2401) (361, '94121/79781') (1416, [157, 158, 186, 187])
VIOLATION: coste de la opción verdadera (13, 0, 1) 1/2
```

* Comparo las potencias por enteros, $1/e$ por suma parcial, $s$ por series alternadas y los logaritmos de la prueba de potencial por la serie de $2\operatorname{atanh}$ con una cola geométrica acotada. Los cálculos de probabilidades y costes se hacen con racionales. En $M=2^{18}$, los primos $1451,1447,1483,1487$ de la propia franja producen cuatro ternas con las mismas ocho incidencias entre ambos sentidos y defecto 709 en la subfamilia. En $M=20$, con $13,11,17,19$ fuera de la franja, el cuadrado de prueba tiene defecto cero. Intercambiar todos los lados da los mismos grados. Se comprueban las 120 opciones con las 16 tandas ordenadas de dos muestras. Con 24 pasos de un calendario concreto la media tiene error de 2019 milésimas truncadas frente a las 11351 del estado inicial y tanto la máscara como la unión producida tienen cuatro sitios.
* En otra subfamilia de seis primos se recorren 576 casos de estimación, con términos cruzados no nulos, y se comprueba (17) en un paso efectivo que deja peso $32/243$ en el primer sitio. En el cuadrado, con los grados exactos, las 116 opciones falsas tienen coste al menos $1/4$. El ensayo adverso deja intervenir al propio primo en (18) y convierte el cero de la opción verdadera en $1/2$. Se contrastan (21)–(23) y la elección por esperanzas condicionadas con las 81 posibilidades de un producto de cuatro leyes de tres opciones. El coste de (23) pasa de 4161 a 876 milésimas truncadas y en este caso se recuperan las cuatro opciones.
* En $M=2^{15}$ se construyen las particiones con los siete primos de la franja, 79 intervalos y cuerpo de orden 83. En el ejemplo finito se usan dos pendientes para forzar un ciclo, verificando el espacio disponible. Se comprueban 37 356 intersecciones, las 128 uniones y un cierre de índices unitarios que da suma **20** en los primos en lugar de cero. Para el segundo contraste añado 7001 y 8803, exteriores a la franja, y uso intervalos de longitud 32. Se observan 80 pares de filas de primos distintos presentes juntos en más de un intervalo y dos encuentros tras colorear.
* Compruebo la identidad de (28) por el núcleo entero de las frecuencias en 14 máscaras y la acumulación de errores de (27) para 2401 decisiones, incluidas omisiones. En el ensayo de (32) hay 361 resultados con dependencia positiva entre dos grupos. Se verifica por enumeración la eliminación de los factores lineales que mayoran las exponenciales. Para la transferencia de §6.3 se cotejan 1416 imágenes de clases bajo las biyecciones, incluidos los dos tamaños de fila posibles en cada primo de partida.

Estos controles comprueban identidades y casos finitos. La prueba asintótica es la escrita. El control de publicación local `python3 tools/check_public.py` dio `Control local OK`, y `git diff --check` y el contraste de espacios de los dos ficheros nuevos contra `/dev/null` no dieron diagnósticos. La comprobación `python3 tools/verification/packet_gate.py check --packet-dir research/packets/ternas_bidireccionales --allow-no-receipt --strict-warnings` dio `PASS` con cero errores y cero avisos para la inspección del verificador. Se omitieron recibo y manifiesto de constantes. Sin verificación Lean ni revisión matemática independiente de B-344.

**Siguiente ensayo.** Revisar (8), (17), (21) y el orden de los cuantificadores en §§5.2 y 6. Después, para las máscaras pequeñas del último párrafo de §6.3, comparar las opciones de alta ocupación producidas en dos tandas sin etiquetas comunes. La obstrucción es la posible persistencia de una opción por primo en todas las tandas con clases escogidas al final. No queda demostrada una mejora incondicional de $1/e$.
