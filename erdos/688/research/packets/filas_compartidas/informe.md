# B-350 · Coincidencia de los restos verdaderos en muchas filas

Codex, producción `filas_compartidas`, lote 249, 28 de diciembre de 2026 UTC. Prueba escrita de autor. La comprobación de la propuesta de `lectura_ternas344` se separa de los resultados nuevos.

**Resultado.** En el anexo A de la [lectura de B-344](../../reviews/lectura_ternas344/informe.md), al suprimir las ofertas, la selección puede detenerse con masa $M^{-0.166+o(1)}$ y señalar el mismo resto verdadero en casi todas las filas, para casi todos los visitantes. Puede incluso identificarlo por el máximo estricto en todas ellas. Pruebo una inversa en los enteros para las selecciones completas o con multiplicadores a lo sumo $n^{0.04}$. Hasta masa media $n^{-0.056889+o(1)}$ de auxiliares, si las listas admiten un mismo resto por visitante en casi todas las consultas, **un solo entero** concentra casi todas esas clases y casi todos los orígenes. Para las clases verdaderas esto obliga a que la unión en la fila media sea asintóticamente máxima.

Añado una segunda selección que pide sitios distintos y conservo el coste de las listas. En un régimen de muestras compartidas, incluso eligiendo todos los restos después, la contribución de los centros a la prueba conjunta es **menor del 5 %** de la masa disponible. Para las muestras breves, si la unión en la fila media tendiese a cero, los aciertos resistirían una poda por las dos etiquetas. Se necesitan más de $M_p^{0.0865}$ auxiliares por fila superviviente y cada auxiliar debe aparecer en más de $n^{0.05185}$ filas. Si se usa un lote común, el segundo exponente sube a $0.311011$ salvo un factor logarítmico. La asignación verdadera se fija antes de repartir las etiquetas para garantizar esta supervivencia. Pruebo también una versión para elecciones posteriores, promediando muestras breves con un mismo resto por visitante.

Una segunda restricción afecta a la posición de los cruces. Si la unión media tendiese a cero, los aciertos resistirían incluso borrar, **por cada pareja de fila y auxiliar**, una ventana de $\lfloor n^{0.145314}\rfloor$ posiciones sucesivas de su progresión común. Las ventanas pueden elegirse por separado después de ver las clases y los lotes. La prueba cubre también uniones de ventanas y particiones previas arbitrarias de las posiciones.

**Consecuencia para las clases libres.** En §7 se cuentan pares de visitas a posiciones alejadas de una misma progresión de paso $pr$. Se limita el uso de cada primera consulta, se excluyen los centros y se retira la cola de parejas excepcionales. Si la unión media $\mathcal U$ tiende a cero, la cuenta normalizada (30) tiene que crecer al menos como una constante por $1/\mathcal U$. Una cota uniforme bastaría para mejorar $1/e$. **Queda abierto ese margen de primer orden.**

**Pregunta, ensayo y falsación.** En el intervalo $[1,n]$ hay una clase por primo. Intenté impedir que las predicciones locales acertaran los mismos residuos originales en una masa fija de filas. Primero conté pares de sitios de filas distintas. Dos sitios distintos que predicen un mismo resto de $q$ tienen diferencia divisible por $q$, pero un sitio común puede predecir simultáneamente todos los restos. Por eso retuve los pasos $pr$ de los testigos, varié el umbral en el argumento por determinantes de [B-241](../curvatura/informe.md) y comprobé separadamente la contribución de los puntos comunes. El criterio de parada era obtener el margen o una obstrucción cuantitativa en los enteros para este procedimiento, distinguiendo las palabras de las opciones verdaderas.

## 1. Escalas y cotejo del anexo A

Tomo
$$
 u=0.3679,\quad v=0.3682,\quad a=0.583,\quad b=0.590,\quad L=\log n.
$$
Los decimales designan racionales exactos. Escribo $s_E=\sum_{q\in E}1/q$ para conjuntos de primos. Uso $\pi(T)\ll T/\log T$ y $s_{(T^\alpha,T^\beta]}=\log(\beta/\alpha)+O(1/\log T)$ para exponentes en un compacto de $(0,1]$. En efecto, los primos de $(m,2m]$ dividen $\binom{2m}m\le4^m$. Por escalas se obtiene $\sum_{p\le T}\log p\ll T$ y separando en $\sqrt T$ sale la cota de $\pi$. En $\log(\lfloor T\rfloor!)$ quitar los suelos de las primeras potencias cuesta $O(T)$ y las demás potencias cuestan $O(T\sum_{j\ge2}\log(j)/(j(j-1)))$. Comparando con la integral del logaritmo queda $\sum_{p\le T}\log(p)/p=\log T+O(1)$. La suma por partes contra $1/\log T$ da la estimación de franjas. También hay $\gg X/\log X$ primos en $(X,C X]$ para una constante $C$ suficientemente grande, restando los valores de $\sum_{p\le T}\log(p)/p$ en $X,CX$ con $\log C$ mayor que el doble del error acotado.

### 1.1. Listas y selección en una sola fila

**Dictamen favorable** a (A1)–(A3) del anexo A con los parámetros y la hipótesis (32) de [B-344](../ternas_bidireccionales/informe.md). Reconstruyo el argumento. En $[1,M]$ sean $F=(M^a,M^b]\cap\mathbb P$, $R=|F|$, $s=\log(b/a)$ y $X_{qc}$ la clase completa de $c\bmod q$. Entonces
$$
 R\ll M^b/\log M,\qquad
 s_F=s+o(1),\qquad 0.0119<s<0.012 .
$$
Cada clase tiene longitud $M/q+O(1)$ con error menor que uno y dos clases de primos distintos se encuentran a lo sumo una vez. Para $A\subset F$ con una clase por primo escribo $D_A$ para el grado y $\mu_A=M^{-1}\sum D_A$. Defino
$$
 y_{qc}(A)=\frac qM\sum_{x\in X_{qc}} D_{A\setminus\{q\}}(x).
 \tag{1}
$$
Siempre se omite la etiqueta que se prueba, incluso al probar otra clase.

Fijados $0<\epsilon<1$ y $\delta=\epsilon/16$, registro $\mu_0=\delta\lfloor\mu_A/\delta\rfloor$ y la muestra del anexo. En cada lectura se sortea un primo uniforme en $F$ con reposición. Se guarda un blanco si no pertenece a $A$. Si pertenece se registra el primo y su clase. Su aportación a (1) es $Rq/M$ por encuentro con un primo ajeno y cero en los demás casos. Tiene media $y=y_{qc}(A)$ y está en $[0,H]$, $H=\max(1,R M^{b-1})$. Para una variable $V$ en ese rango, la cuerda de la exponencial da
$$
 \mathbb E e^{t(V-\mathbb EV)/H}
 \le \exp\big((e^t-1-t)\mathbb EV/H\big)
 \le \exp(t^2\mathbb EV/H)\qquad (|t|\le1/2).
$$
Con $K=\lceil 40H\delta^{-2}\log(2M)\rceil$ lecturas y $t=\pm\delta/2$, el fallo de $|\widehat y-y|\le\delta(1+y)$ cuesta a lo sumo $2e^{-K\delta^2/(2H)}$ por entrada. Hay a lo sumo $M^2$ entradas. Existe una palabra con todos los aciertos y el logaritmo del número de palabras es $O_\epsilon(M^{2b-1}\log M)$.

Se retienen las palabras que tienen una realización con esas estimaciones, ese nivel de media y $\sum D_A^2\le M$. Esta operación es previa a las ofertas. Como $\mu_A\le1$ y $0\le\mu_A-\mu_0<\delta$, en toda realización admisible
$$
 y>\mu_A+\epsilon
 \ \Longrightarrow\ \widehat y>\mu_0+\epsilon/2
 \ \Longrightarrow\ y>\mu_A+\epsilon/4 .
 \tag{2}
$$
Para la ida uso $(1-\delta)(\mu_A+\epsilon)-\delta>\mu_A+\epsilon/2$. Para la vuelta $(1+\delta)(\mu_A+\epsilon/4)+\delta<\mu_A-\delta+\epsilon/2$. Así, en cada clase marcada por el test central, la suma de $f=D_A-\mu_A$, multiplicada por $q/M$, es $>\epsilon/4-q/M>\epsilon/8$ eventualmente. Reponer el primo propio no disminuye la suma del grado.

Si $\mathcal C_q$ es la lista marcada, para todo bloque $(Q,2Q]$ vale
$$
 \sum_{Q<q\le2Q,\ q\in F}\frac{|\mathcal C_q|}{q}
   \ll_\epsilon 1+ Q^2\log M/M .                                    \tag{3}
$$
En efecto, la media en $c$ del cuadrado de la suma normalizada de $f$ es $M^{-2}\sum_{h=1}^{q-1}|\sum_x f(x)e^{2\pi i h x/q}|^2$ por ortogonalidad. Las frecuencias en el bloque tienen separación circular $\ge1/(4Q^2)$. En la matriz de Gram de caracteres sin normalizar, la diagonal vale $M$ y la suma de módulos fuera de ella es $O(Q^2\log M)$ por la serie geométrica y el orden de las distancias. Aplicar $2|uv|\le |u|^2+|v|^2$ y dualidad, con $\sum |f|^2\le M$, da (3). Basta una realización admisible por palabra.

### 1.2. Dónde intervienen las ofertas

En cada uno de hasta $\exp(M^\nu)$ sistemas se tiene una partición previa de $F$ en grupos $G$ con $s_G\le M^{-\sigma}$. La probabilidad de ofrecer una clase dada de $q\in G$, condicionada por las ofertas de todos los demás grupos del sistema, es a lo sumo $C_0 M^\lambda/q$, donde $C_0$ es fijo, $\lambda<0.410$, $0.180<\sigma<0.583$ y $0<\nu<\sigma$. Para una palabra fija sea $Y_G$ la masa de los primos de $G$ con alguna oferta marcada. Su media condicional no supera $b_G=C_0 M^\lambda\sum_{q\in G}|\mathcal C_q|/q^2$. Por (3) y suma geométrica,
$$
 \sum_G b_G\ll_\epsilon M^{\lambda-a}+M^{\lambda+b-1}\log M=o(1).
$$
La cuerda en $[0,1]$ da $\mathbb E[\exp(M^\sigma Y_G)\mid\text{otros grupos}]\le\exp(2M^\sigma b_G)$. Se retiran los factores uno a uno por condicionamiento. El fallo de $\sum Y_G<\epsilon$ cuesta $\le\exp(-\epsilon M^\sigma/2)$ eventualmente. La unión sobre sistemas y palabras cuesta $\exp(o_\epsilon(M^\sigma))$. No hay que condicionar dentro de un grupo.

Ahora se toma cualquier $C\subseteq F$ con clases ofrecidas elegidas al final. Desde $A=\varnothing$ se añade un $q\in C\setminus A$ con $y_{q c_q}(A)\le\mu_A+\epsilon$ mientras se pueda. La media del cuadrado del grado aumenta en $\le(1+2\mu_A+2\epsilon)/q+1/M$. Como $\mu_A\le s_F+R/M<0.012$ eventualmente, en **cada prefijo** la media del cuadrado queda por debajo de uno. Al parar, (2) implica $s_C-s_A<\epsilon$ en el suceso favorable. El incremento de la unión normalizada es $\ge(1-s_{\rm previo}-\epsilon)/q-O(1/M+R/(Mq))$ pues (1) cuenta con multiplicidad. La suma de $s_{\rm previo}/q$ vale $(s_A^2-\sum_{q\in A}q^{-2})/2$. Así
$$
 |U_C|/M\ge s_C-s_C^2/2-2\epsilon-o(1).
$$
Tomar tolerancias fijas arbitrariamente pequeñas prueba (A1) en probabilidad uniforme. Para cada tolerancia fija se conserva el fallo exponencial.

En la aplicación (34) de B-344 se ofrecen clases solo en $(n^v,n^{3/8}]$, grupos de hasta $n^{0.24}$ etiquetas y cota condicional $C_0 n^{0.258}/q$ dados los demás grupos. La inclusión de franjas y la biyección de §2 permiten restringir a la fila fijando antes $p,r_p$. Al olvidar ofertas fuera de la franja se usa la esperanza iterada respecto de los demás grupos. Valen $\sigma=0.19$, $\lambda=0.409$ porque $0.393(1-v)>0.24$ y $0.409(1-v)>0.258$. Se pueden unir hasta $n^2$ filas y orígenes. Si las excepciones tienen masa $<0.0004$, la parte ofrecida en la fila tiene masa al menos $0.0115$ eventualmente. Su cota límite inferior $0.0115-0.0115^2/2=0.011433875$ permite $0.0114$ y el corte $\exp(-1-0.0114\log(v/u)/2)$ por el cobro de §2. **Esta conclusión conserva las ofertas.** Sin ellas queda la señal de (2) en las etiquetas rechazadas, pero desaparece el límite de masa obtenido con los $Y_G$.

## 2. Qué exige una unión pequeña sin ofertas

Sea $P=(n^u,n^v]\cap\mathbb P$. Para cada $p\in P$ se fija un origen $1\le r_p\le p$ y su clase completa $L_p$ en $[1,n]$. Pongo
$$
 M_p=1+\lfloor(n-r_p)/p\rfloor,\quad F_p=(M_p^a,M_p^b]\cap\mathbb P,\quad
 \ell=a(1-v)=0.3683394,\quad h=b(1-u)=0.372939 .
$$
Como $M_p=n/p+O(1)$, para $n$ grande
$$
 Q_0=(n^{0.3686},n^{0.3726}]\cap\mathbb P
 \ \subset F_p\subset R_0=(n^\ell/2,2 n^h]\cap\mathbb P
 \subset (n^v,n^{3/8}].
$$
En efecto $a(1-u)=0.3685143$ y $b(1-v)=0.372762$. Escribo $\tau=\log(h/\ell)<0.0125$, de modo que $s_{R_0}=\tau+o(1)$. Un **mismo** origen $z_q$ módulo $q$ para todo $p$ induce en los índices $1\le i\le M_p$ de $x=r_p+(i-1)p$ la opción
$$
             c_{p,q}(z_q)=1+(z_q-r_p)p^{-1}\pmod q.                  \tag{4}
$$
La transformación es biyectiva para cada $p,q$. En los índices de la fila la clase de $r$ usa también (4) con $r$ en lugar de $q$. En esta sección todas las etiquetas de $R_0$ tienen clases verdaderas. Denoto la clase en $[1,n]$ por $X_q$ y, para un residuo candidato, por $X_{q,z}$. Uso $U_p=L_p\cap\bigcup_{q\in F_p}X_q$ y
$$
       \mathcal U=\frac1n\sum_{p\in P}|U_p|
       =\sum_{p\in P}\frac{|U_p|}{pM_p}+o(1).
$$
Recorriendo los primos en orden decreciente, cada sitio de $U_p$ ya está ocupado al llegar a $p$. Por tanto $\mathcal U\le W/n$ donde $W$ es la pérdida total de [la ficha de partida](../../../docs/research/bottleneck-brief.md), en todo corte $c<u$. El número de huecos dividido por $n$ vale $1+\log c+W/n+o(1)$ para $c$ fijo, pues los redondeos cuestan como máximo $\pi(n)/n$. Una cota uniforme eventual $\mathcal U\ge d_*>0$ daría $\limsup\varepsilon_n\le \exp(-1-d_*/2)<1/e$ al haber al menos $(d_*/2-o(1))n$ huecos en ese corte. Se usa $1/e<u$ y la monotonía de los cortes, sin suponer alcanzado el supremo.

### 2.1. Dos selecciones y una prueba común

Fijo $\epsilon=1/16$, $\delta=\epsilon/16$. En $F_p$ ejecuto la selección de §1.2 con $C=F_p$ y las clases verdaderas. Llamo $A_p$ al conjunto terminal. Hago además otra selección desde el vacío, con las mismas clases. A $B_p$ añado un $q$ ajeno mientras
$$
     \frac q{M_p}\left|L_p\cap X_q\cap\bigcup_{r\in B_p} X_r\right|\le 1/2.
$$
Esta segunda selección cuenta sitios distintos. Ambas pueden desempatar por el menor primo. Se tiene eventualmente
$$
 s_{A_p}\le2|U_p|/M_p,\qquad s_{B_p}\le3|U_p|/M_p .                 \tag{5}
$$
En la primera selección el segundo momento medio es $\le(1+0.024+2\epsilon+M_p^{b-1})s_{A_p}$ y la media es $\ge(1-M_p^{b-1})s_{A_p}$. Aplico Cauchy en el soporte, incluido el caso vacío por separado. En la segunda, cada nuevo primo aporta al menos $M_p/(2q)-1\ge M_p/(3q)$ sitios nuevos.

Para cada fila doy dos conjuntos de auxiliares $A'_p,B'_p\subseteq F_p$ con los orígenes $z_r$ de los auxiliares compartidos entre todas las filas. Pueden ser las selecciones completas, sus partes muestreadas o subconjuntos posteriores. Con un multiplicador $J_p\ge1$ por fila defino la predicción para el **residuo original** $z\bmod q$ por
$$
 \begin{split}
 Y_{pq}(z)&=\frac{J_p q}{M_p}
       \sum_{r\in A'_p\setminus\{q\}} |L_p\cap X_{q,z}\cap X_r|,\\
 V_{pq}(z)&=\frac{J_p q}{M_p}
       \left|L_p\cap X_{q,z}\cap\bigcup_{r\in B'_p\setminus\{q\}}X_r\right|,\\
 \mathcal L_{pq}&=\{z:Y_{pq}(z)>\mu_{0,p}+\epsilon/2,\quad V_{pq}(z)>1/4\}.
 \end{split}                                                       \tag{6}
$$
El nivel $\mu_{0,p}$ se guarda con el $A_p$ original y se mantiene fijo. En la primera prueba uso (1) y (4). Cada sumando es cero o uno ya que $prq>n$. En la segunda se paga una sola vez cada sitio.

Para $J_p=1$, $A'_p=A_p$ y $B'_p=B_p$ pasan todos los $q\notin A_p\cup B_p$ en su clase verdadera. Las listas cumplen (3) por la primera prueba. Para $Q=Q_0$ o para el conjunto de todos los pares permitidos, abreviado $Q=R_0$, defino
$$
 \mathcal M_Q=\sum_{q\in Q}\frac1q
    \max_{z\bmod q}\sum_{p\in P:\ q\in F_p}\frac{1_{z\in\mathcal L_{pq}}}p ,
 \qquad T_Q=\sum_{p\in P}s_{Q\cap F_p}/p .
$$
La masa acertada usando las propias $z_q$, sin maximizar, es al menos $T_Q-5\mathcal U-o(1)$ por (5). En particular, si $\mathcal U=o(1)$ se exige un acierto conjunto de $T_Q-o(1)$. La prueba en $V$ permite descartar una predicción sustentada en un único sitio de la pareja. En §5 se verá por qué hace falta.

### 2.2. Un cálculo aritmético que se usará repetidamente

Dos sitios distintos de $[1,n]$ comparten a lo sumo dos etiquetas de $P\cup R_0$ con clases fijas, porque cada primo compartido divide la diferencia y $3u>1$. Fijo para cada $q$ un residuo de prueba $w_q$ que puede ser el verdadero o cualquier maximización simultánea. Para $H$ tomo los sitios con más de $n^{0.190}$ etiquetas de $R_0$ en las clases $w_q$. Escribo $m=|H|$ y $D$ para la suma de esos grados en $H$. Contando las repeticiones por etiqueta,
$$
             D^2/|R_0|\le D+2m^2,\qquad
             D\le2|R_0|,\quad m\ll n^{h-0.190}=n^{0.182939}.         \tag{7}
$$
En efecto $m\le D n^{-0.190}$ y $2|R_0|n^{-0.380}=o(1)$. Esta poda por pares de sitios es del tipo usado en [B-229 §2.2](../brecha_parejas/informe.md). Los $p$ o $q$ que pasan por más de un sitio de $H$ tienen masa recíproca $O(m^2n^{-u})=O(n^{-0.002022})=o(1)$. Al descartarlos, las parejas que usan un sitio de $H$ quedan en rectángulos $P_x\times Q_x$, $x\in H$, disjuntos en filas y en columnas. Aquí $P_x$ son los $p$ restantes que pasan por $x$, y $Q_x$ las etiquetas de prueba restantes que pasan por él. Se intersecta siempre con el dominio $q\in F_p$.

Si $w_q=z_q$ son las clases verdaderas, suprimir **todas** esas parejas cuesta masa a lo sumo $\mathcal U+o(1)$. En una fila con un solo sitio $x$ de $H$, las clases de $F_p$ que pasan por $x$ son disjuntas fuera de él por $q q'>M_p$. Por ello su masa recíproca es $\le |U_p|/M_p+2|F_p|/M_p$. Los descartes de (7) cubren las demás excepciones.

## 3. Cola de coincidencias para subfamilias arbitrarias de parejas

Este es el paso que aprovecha los **mismos** $w_q$ en las filas. Parto $p,r$ en bloques diádicos $P_1<p\le2P_1$, $R_1<r\le2R_1$, con $p\in P$, $r\in F_p$. El número de bloques dobles es $O(L^2)$. Para una pareja $e=(p,r)$ sea
$$
 m_e=\sum_{q\in F_p\setminus\{r\}}
        |(L_p\cap X_r\cap X_{q,w_q})\setminus H|.
$$
En cada bloque pongo
$$
 K=\left\lceil\frac n{P_1R_1}\right\rceil,\qquad
 B^2=C_1 K(n/P_1)^b/L .
$$
Elijo $C_1$ fijo suficientemente grande para que $B^2$ domine el número de etiquetas posibles $(q,t)$ con $q$ en alguna $F_p$ de ese bloque y $0\le t<K$. Esto se deduce de $\pi(T)\ll T/\log T$ y $M_p\le n/P_1+1$. Uniformemente $K\ll n^{0.2637606}$ y
$$
           n^{0.3136002}/\sqrt L\ll B
                \ll n^{0.31826235}/\sqrt L .                         \tag{8}
$$
La inferior usa $(1+\ell-v-h)/2$. Para la superior uso $R_1\gg(n/P_1)^a$ en bloques no vacíos y $(1-u)(1+b-a)/2$.

**Lema.** Con una constante fija $C_2$ y en todo bloque,
$$
 \#\{e:m_e>T\}\ll B^4/T^2\quad(T\ge C_2 B),\qquad
 \sum_{e:\,m_e>C_2 B}m_e\ll B^3 .                                  \tag{9}
$$
Así, salvo una contribución total $O(n^{0.95478705}/L^{3/2})$, el número de coincidencias por pareja es $O(B)$. El recorte en $H$ se hace antes de la cuenta. Se admiten **todas** las parejas del bloque, se pueden retener subconjuntos al final, y el origen de $r$ como auxiliar puede diferir de $w_r$ como visitante. En B-241 se acota la media en una ventana de una sola escala. Aquí se necesita una cola que permita concentrar toda la selección en las parejas más cargadas.

La suma sobre los bloques en esa contribución usa
$$
 \sum_{P_1,R_1}B^3
 \ll L^{-3/2}\sum_{P_1\ge n^u/2}
 (n/P_1)^{3(1+b)/2}\sum_{R_1\gg(n/P_1)^a}R_1^{-3/2}
 \ll n^{3(1-u)(1+b-a)/2}/L^{3/2},
$$
por dos progresiones geométricas sobre las potencias de dos. No se pagan $L^2$ bloques del tamaño máximo.

### 3.1. Determinante y componentes

Doy la prueba para no extender sin justificación los dominios de [B-241 §§2–5](../curvatura/informe.md) y su [lectura §§1–4](../../reviews/lectura_curvatura/informe.md). Para cada $e$ hay un único $1\le z_e\le pr$ en la clase simultánea de $p,r$. Los puntos $(X,Y)=(pr,z_e)$ son distintos por factorización única y la separación de $P,R_0$. Cada marca de $m_e$ en la posición $z_e+tpr$ da la recta modular
$$
                    Y+tX-w_q\equiv0\bmod q.                         \tag{10}
$$
El mismo $q$ marca a lo sumo una vez el punto y $0\le t<K$. Usaré grados $l$ con $1\le l\le B$ y $H_2(l)=\binom{l+2}2$, extendida por cero a índices negativos.

En el plano, o sobre un factor entero primitivo $G$ irreducible sobre $\mathbb Q$ de grado $d\le l$, el rango máximo de las evaluaciones de los monomios hasta grado $l$ y el incremento máximo por nivel son respectivamente
$$
 (J,D_0)=(H_2(l),l+1),\qquad
 (J,D_0)=(H_2(l)-H_2(l-d),d).
$$
Para el segundo par se restan los múltiplos de $G$. Si el rango sobre el factor es menor que $J$, hay otra ecuación de grado $\le l$ no divisible por $G$ y quedan a lo sumo $dl$ puntos. En efecto dos polinomios coprimos de grados $d,k$ no tienen más de $dk$ puntos racionales comunes. Para $dk+1$ presuntos puntos, un cambio $X'=X+cY$ separa sus abscisas y hace constantes no nulos los coeficientes principales en $Y$, evitando finitos $c$. La matriz de Sylvester tiene determinante no nulo por coprimalidad sobre $\mathbb Q(X')$ y su grado es $\le 2dk+\binom d2+\binom k2-\binom{d+k}2=dk$ sumando los grados máximos de cada producto. Se anularía en todas esas abscisas. Una constante no nula no tiene ceros.

Si hay $J$ puntos independientes, tomo un menor monomial entero no nulo $\Delta$ de ese orden. Las coordenadas están acotadas por $n$, por lo que $\log_n|\Delta|\ll lJ$ por expansión. En el caso de la curva retiro primero las marcas de rectas (10) que dividen la reducción de $G$. Sea $v_{qt}$ el número de las restantes en esos puntos con etiqueta $(q,t)$ y $\bar m=J^{-1}\sum_{q,t}v_{qt}$. Entonces
$$
 \sum_{q,t}\left(\frac{v_{qt}^2}{2D_0}-\frac{v_{qt}}2\right)
          \ll lJ,\qquad
 \bar m\ll B+B^2/l.                                                 \tag{11}
$$
Para la primera cota se homogeneiza con $Z=1$. Módulo $q$, las imágenes divisibles por $(Y+tX-w_qZ)^j$ forman subespacios encajados de dimensión la del grado $l-j$, en el plano o en el cociente por el homogeneizado de $G$. En el cociente la multiplicación es inyectiva por la ausencia de ese factor. La reducción del homogeneizado es no nula por primitividad, aunque gane un factor $Z$. Se pierden a lo sumo $D_0$ dimensiones por nivel. Una base adaptada se levanta con formas enteras divisibles por esas potencias. En la curva se completa con múltiplos del homogeneizado original, que se anulan exactamente. El cambio de base tiene determinante primo a $q$. Por tanto todo menor de orden $v=v_{qt}$ en las filas de la etiqueta, también al deshacer el cambio con denominadores primos a $q$, tiene valoración por lo menos $\sum_{j=0}^{v-1}\lfloor j/D_0\rfloor\ge v^2/(2D_0)-v/2$. Los grupos de filas para un mismo $q$ son disjuntos, así que la expansión por Laplace suma los exponentes. Se usa $\log_n q>u$ con las sumas de suelos no negativas. Esto prueba la primera cota. Como $\sum v_{qt}^2\ge(J\bar m)^2/B^2$ y $D_0/J\le2/l$, se obtiene $\bar m^2\ll B^2(1+\bar m/l)$ y la segunda cota.

### 3.2. El coste de las rectas retiradas

Para $d\ge2$ y más de $32d^2$ puntos en el factor se tiene $\|G\|_\infty\le n^{O(d)}$ con constante absoluta. En efecto, a grado $32d$ hay $J'=H_2(32d)$ columnas y rango $m'\le J'-H_2(31d)$, de modo que $m'/(J'-m')\le63/961$. Los polinomios con coeficientes enteros entre cero y $T_0=n^{10d}$ dan en $m'$ filas independientes a lo sumo $(3J'T_0 n^{32d})^{m'}<(T_0+1)^{J'}$ imágenes para $n$ grande, usando $3J'\le n^d$. La diferencia de dos produce un múltiplo entero $GC$ no nulo de altura $\le T_0$, por el recuento de puntos comunes y el lema de Gauss.

Para el paso a factores, en una variable la medida $|c|\prod\max(1,|\alpha|)$ de $f=c\prod(X-\alpha)$ es multiplicativa, vale al menos uno para polinomios enteros no nulos y domina cada coeficiente tras multiplicarla por $2^{\deg f}$. No excede el máximo sobre el círculo unidad, pues reemplazar cada factor exterior por $|\alpha|(X-1/\bar\alpha)$ conserva el módulo allí y el coeficiente principal queda de ese módulo. Se acota este coeficiente por la media de Fourier correspondiente. Para $|X|=1$, aplicándolo en $Y$ se obtiene $|G_i(X) C_j(X)|\le 2^{32d}J'T_0$ para los coeficientes de $Y^i,Y^j$. Las especializaciones nulas también lo cumplen. Con $C_j\ne0$, aplicándolo ahora en $X$ a cada producto se obtiene $\|G\|_\infty\le 2^{33d}J'T_0$.

El polinomio
$$
 \mathcal K=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}
$$
no es múltiplo de $G$. Como hay puntos racionales, $G$ no puede depender solo de $X$. A lo sumo $d(d-1)$ puntos anulan $G_Y$. En cualquiera de los demás hay una gráfica local $Y=f(X)$ con $-G_Y^3 f''=\mathcal K$. Si la curvatura se anulara idénticamente sobre la gráfica, su recta tangente racional sería factor. Así se apartan a lo sumo $3d^2$ puntos con $\mathcal K=0$. En cada punto restante $\mathcal K$ es entero no nulo de módulo $\le n^{O(d)}$. Si $G=(Y+tX-w_q)C_1'$ módulo $q$, en el punto sus derivadas primeras son $(t C_1',C_1')$ y $(\partial_X-t\partial_Y)^2G=0$ módulo $q$. Por tanto $q\mid\mathcal K$, incluso en una singularidad modular. Se retiran $O(d)$ marcas por punto pues cada primo aparece una vez.

Para $G=A X+C Y+E$ con al menos dos puntos se usan coeficientes primitivos de tamaño $n^{O(1)}$ por el producto vectorial. Para retirar una marca debe ser $C\not\equiv0\bmod q$ y $q\mid C(z_e+tpr)+E$. Por cada $t$ con entero no nulo se retiran $O(1)$ marcas. En el único $t$ posible de igualdad se retiran a lo sumo $n^{0.190}$ por (7) y la definición de $m_e$. El coste es $O(K+n^{0.190})=o(B)$ por (8).

### 3.3. Variar el grado con el umbral

Considero solo los puntos con $m_e>T$. Si hubiese alguno, $T\le B^2/K$ por el número de primos de prueba. Tomo
$$
                   l=\lceil C_3 B^2/T\rceil .
$$
Elijo $C_3$ suficientemente grande en función de la constante de (11), y luego $C_2$ suficientemente grande en función de ambas y de §3.2. Entonces $l\le B$ eventualmente, $B^2/l\le T/C_3$, y (11) limita a $<T/3$ la media de marcas restantes en cualquier grupo completo. Las retiradas de §3.2 cuestan $O(l)+o(B)<T/3$ por punto no apartado. Esto fija las constantes en ese orden, sin que dependan del umbral.

No hay rango completo en el plano, luego todos los puntos satisfacen una ecuación racional de grado $\le l$. Asigno cada punto a un solo factor irreducible primitivo, con suma de grados $\le l$. En cada factor aparto hasta $32d^2$ puntos si no hay más, y si hay más aplico §3.2 antes de tomar el rango en los restantes. Tampoco puede haber un grupo completo sobre la curva. Quedan a lo sumo $dl$ puntos allí. En total hay a lo sumo $35\sum d^2+l\sum d\le36l^2\ll B^4/T^2$. El redondeo de $l$ es admisible pues $B^2/T\ge K$. Sumar por niveles diádicos de $T$ da la segunda parte de (9).

### 3.4. Consecuencia para los orígenes verdaderos o predichos

Pongo
$$
 \gamma=(b-1/2)(1-u)=0.056889,\qquad
 \Sigma_A=\sum_{p\in P}\frac{J_p}{p}\sum_{r\in A'_p}\frac1r ,
 \qquad J_{\max}=\max_p J_p .
$$
Para todo perfil, toda elección de los auxiliares y cada $w_q$ común a las filas, la parte $Y^{\rm baja}$ de (6) que solo cuenta sitios fuera de $H$ satisface
$$
 \sum_{p\in P}\sum_{q\in F_p}\frac{Y^{\rm baja}_{pq}(w_q)}{p q}
 \ll \frac{n^\gamma}{\sqrt L}\Sigma_A+
                    J_{\max} n^{-0.04521295}/L^{3/2}.                    \tag{12}
$$
En efecto, la suma es $\sum_{p\in P}\sum_{r\in A'_p} J_p m_{pr}/(p M_p)$, sumando primero en $p$. El segundo término paga la cola (9) por $pM_p\sim n$. Para el resto uso en cada bloque
$$
 B\ll \frac1{\sqrt L}\sqrt{\frac{M_p^{1+b}}r},\qquad
 \frac{rB}{M_p}\ll\frac{M_p^{b-1/2}}{\sqrt L}
            \ll\frac{n^\gamma}{\sqrt L}.                             \tag{13}
$$
Todas las cotas son uniformes, por lo que los $w_q$ pueden elegirse al ver los datos. Permitir $w_{p,q}$ distintos para un mismo $q$ destruiría (10) como recta común y el presupuesto $B^2$ de etiquetas en (11).

## 4. Inversa para la prueba de segundo momento

Tomo primero solo la prueba $Y>\mu_{0,p}+\epsilon/2$ en (6), admitiendo cualquier nivel no negativo. Supongo $J_{\max}\le n^{0.04}$ y $\Sigma_A\le n^{-\gamma+o(1)}$. **Salvo masa $o(1)$ de parejas predichas**, con los pesos $1/(pq)$, los aciertos del mismo $w_q$ en las distintas filas se producen en los rectángulos de (7). La afirmación vale simultáneamente para todas las elecciones coherentes de los $w_q$, con sus respectivos rectángulos.

Para $\Sigma_A\le n^{-\gamma}$ basta (12) y Markov, pues si no se usa un sitio de $H$ se necesita $Y^{\rm baja}>\epsilon/2$. Para el margen subpolinómico fijo $\eta\in(0,b-a)$ y cuento primero solo $q\le M_p^{b-\eta}$. Repito (9) con $B^2=C_1 K(n/P_1)^{b-\eta}/L$ y el mismo $H$. La cota inferior de exponente en (8) se reduce a lo sumo en $(b-a)(1-u)/2$, quedando por encima de $0.190$. En (13) el exponente de $M_p$ en la segunda cota baja a $b-1/2-\eta/2$, ya que los auxiliares aún llegan hasta $M_p^b$. Así la parte baja cuesta $o(1)$ para cada $\eta$ fijo. La masa de las parejas omitidas es $\le s_P\log(b/(b-\eta))+o(1)$. Hacer tender $\eta$ a cero prueba la afirmación.

Si se acierta en masa $T_{R_0}-o(1)$, **hay un único centro dominante** $x_*$ con
$$
 \sum_{p:\,x_*\notin L_p}\frac1p=o(1),\qquad
 \sum_{p\in P}\frac1p\sum_{q\in F_p:\,x_*\notin X_{q,w_q}}\frac1q=o(1).
 \tag{14}
$$
En efecto, restrinjo primero a $P\times Q_0$. Tras (7) la suma $\sum_x s_{P_x}s_{Q_x\cap Q_0}$ es al menos $s_P s_{Q_0}-o(1)$. Por la disjunción de los $Q_x$, el mayor $s_{P_x}$ vale $s_P-o(1)$. Dos sitios distintos no pueden compartir esa masa. Vuelvo a todas las parejas. Las filas fuera de ese $P_x$ ya pesan $o(1)$ y en las restantes casi toda la masa acertada tiene que usar ese sitio. Esto prueba (14). Si los $w_q$ son los verdaderos, el último párrafo de §2.2 aplicado al solo $x_*$ da
$$
                \mathcal U=s_P s+o(1).
$$
La desigualdad superior es la suma de longitudes. En particular una selección terminal $A_p$ de §2.1 con masa media $\sum_p s_{A_p}/p\le n^{-\gamma+o(1)}$ fuerza esta **unión máxima a primer orden**, incluso sin suponer de antemano pérdida pequeña. Las únicas parejas que se dejan sin marcar por el criterio de parada pesan a lo sumo esa masa media.

### 4.1. Falsación en los enteros

Fijo cualquier $x_*\in[1,n]$ y elijo todas las clases por ese sitio. En cada fila de longitud $M=M_p$ toda pareja de visitantes se encuentra exactamente allí. Tras aceptar $m$ auxiliares, cualquier $q$ no aceptado tiene $y_{q c_q}=qm/M$. En **cualquier orden** de la selección de §1 se termina con
$$
              m\asymp_\epsilon M^{1-a},\qquad
              s_{A_p}\asymp_\epsilon M^{1-2a}.                      \tag{15}
$$
La última aceptación da $m\le1+(\epsilon+0.012)M^{1-a}$. Quedan primos no aceptados en $(M^a,C M^a]$ por §1, lo que da $m>\epsilon M^{1-a}/C$. Para el $i$-ésimo aceptado, $1/r_i\ge(i-1)/((\epsilon+0.012)M)$ por la condición de entrada. Sumar esto y usar $1/r_i<M^{-a}$ da la segunda estimación. En particular el segundo momento medio es $o(1)$ y la masa aceptada es de orden $M^{-0.166}$.

La primera prueba acierta toda la masa salvo $o(1)$, incluso con las estimaciones del anexo A. Este ejemplo se refiere a $Y$ calculado sin multiplicador y a esas estimaciones. Más aún, para $q>M^a\log M$ el valor verdadero crece al menos como una constante por $\log M$, por (15) y la omisión de a lo sumo una etiqueta. Para cualquier resto falso el valor es $\le1+q/M$ pues fuera del centro $D_{A_p}\le1$. Por (2) y la precisión previa a (2), maximizar la estimación identifica únicamente la clase verdadera en esos primos, de masa $s-o(1)$. Esta distinción persiste en cuantas muestras válidas se tomen. La segunda selección acepta todo $F_p$ para $M$ grande y la puntuación verdadera $V$ vale a lo sumo $J_p q/M$. Así la predicción acertada de la primera prueba puede coexistir con la máxima unión y con un único sitio útil por pareja.

## 5. Qué ocurre si los demás visitantes tienen orígenes libres

Para separar este último ejemplo de un centro rodeado de otras clases arbitrarias, tomo cualquier entero $1\le J\le n^{0.04}$ y una partición de $R_0$ en $J$ lotes $C_j$ tales que
$$
         \max_j J s_{C_j}\le \tau+o(1).
 \tag{16}
$$
Por ejemplo, colocar cada primo en el lote de menor masa deja diferencia máxima $\le2 n^{-\ell}$. Cada $p$ escoge un lote $j(p)$ y usa $A'_p,B'_p\subseteq F_p\cap C_{j(p)}$, $J_p=J$. A diferencia de la estimación por sorteo de §6, **todo** puede elegirse al ver la partición, incluidos los orígenes $r_p,z_r$ y las opciones de prueba $w_q$. Se exige un solo $z_r$ por auxiliar y un mismo $w_q$ por visitante en todas sus pruebas, aun permitiendo $z_q\ne w_q$. Entonces
$$
 \boxed{\quad
 \mathcal M_{Q_0}\le 4\tau\, T_{Q_0}
           + O\big(n^\gamma\Sigma_A/\sqrt L\big)+o(1).
 \quad}                                                             \tag{17}
$$
Para $\Sigma_A\le n^{-\gamma+o(1)}$ se puede quitar el término $O$ por §4. La primera constante es estrictamente menor que $1/20$. Interesan las dos pruebas conjuntamente. Usar solo la longitud de las listas no daría la separación, por §4.1.

### 5.1. Cuenta desde un centro

Fijo $x$, un auxiliar $r\in R_0$ y $d=z_r-x\not\equiv0\bmod r$. Sean $S\subset P$ y $T\subset Q_0$ conjuntos cualesquiera de primos. Contaré las soluciones
$$
 p\in S,\quad q\in T,\quad q\ne r,\quad
 0\ne k\in\mathbb Z,\quad 1\le x+kpq\le n,\quad kpq\equiv d\bmod r .
$$
Su número es a lo sumo
$$
  (1+o(1))\frac n r s_S s_T+
       O\big(L^5\sqrt{r(1+2n^h/r)|S||T|}\big).                     \tag{18}
$$
Si $d=0$ no hay tales soluciones pues $0<|k|\le n/(pq)<r$.

Para probar (18), divido cada franja en $O(L^2)$ intervalos de razón $1+1/L$ y considero un par de intervalos con extremos inferiores $P',Q'$. Quito $q=r$. Para cada signo permito hasta $\lfloor(n-x)/(P'Q')\rfloor$ o $\lfloor(x-1)/(P'Q')\rfloor$ valores de $|k|$, siempre menores que $r$. La ortogonalidad de caracteres multiplicativos módulo $r$ da para cada caja una media sobre caracteres del producto de las tres sumas sobre $p,q,|k|$ con el factor de fase correspondiente. La contribución del carácter principal en ambos signos es a lo sumo $(1+O(1/L))n/r$ multiplicado por el producto de las masas recíprocas en esa caja.

Para un carácter no principal su suma sobre un intervalo es $O(\sqrt r\log r)$. En efecto, extendido por cero, su transformada aditiva no normalizada se anula en cero y tiene el mismo módulo $\sqrt r$ en todas las demás frecuencias por cambio de variable y Parseval. Inversión y la cota geométrica $O(r/\min(j,r-j))$ para la suma aditiva dan el resultado. La ortogonalidad multiplicativa usada aquí se obtiene también diagonalizando las traslaciones unitarias que conmutan en el grupo de unidades. Cada vector propio común es proporcional a un carácter por evaluación en el neutro. Es el inicio de la cuenta de [B-330 §2.2](../vecinos_fijos/informe.md).

La media del cuadrado del módulo de la primera suma sobre caracteres es a lo sumo $|S|$, pues $p<r$ eventualmente. Para la segunda es a lo sumo $(1+2n^h/r)|T|$, contando los residuos iguales. Cauchy y la suma en las cajas prueban (18). La cota es uniforme incluso para conjuntos escogidos al final.

### 5.2. Combinar (12) y (18)

Fijo un $w_q$ que realiza cada máximo. Por (12) el coste de los aciertos sin sitio de $H$ está cubierto por el término $O$ de (17) y un $o(1)$. Uso ahora los rectángulos disjuntos de §2.2, recortados a $Q_0$. En cada pareja de uno de ellos el punto $x$ aporta a $V$ a lo sumo $Jq/M_p=o(1)$. Para pasar la prueba se necesita $>1/4-o(1)$ por otros sitios, todos de la forma $x+kpq$. Suprimo la restricción de pertenecer a $B'_p$, permitiendo todos los auxiliares $r\ne q$ del lote, y cuento con multiplicidad. La suma de esa puntuación con pesos $1/(pq)$ se acota usando (18) con factor $(1+o(1))J/n$, pues $p M_p\sim n$. Para cada $x,j$ uso $S=P_x\cap\{p:j(p)=j\}$ y $T=Q_x\cap Q_0$.

Por (16) el término principal sumado es a lo sumo
$$
 (\tau+o(1))\sum_x s_{P_x}s_{Q_x\cap Q_0}
             \le(\tau+o(1)) T_{Q_0}.
$$
Para cada $r$ se usa su único lote. La suma sobre $x$ de $\sqrt{|S||T|}$ cuesta a lo sumo $\sqrt{|P||Q_0|}$ por Cauchy y la disjunción. Sumando sobre todos los $r$, el error total es
$$
       \ll L^5 J n^{-1+h+(v+2h)/2}=o(1).
$$
Aquí $r(1+2n^h/r)\le4 n^h$ y $h+(v+2h)/2=0.929978$. Dividir por $1/4-o(1)$ y reintegrar las excepciones de (7) prueba (17). Se han usado clases libres incluso en todas las pruebas de las restantes etiquetas. La multiplicidad de visitantes en el sitio central habría invalidado el paso si se hubiera sustituido $V$ por otra suma de grados.

## 6. Muestras comunes o disjuntas y poda de los auxiliares

Considero dos tamaños de lote. El primero permite usar directamente (17). El segundo conserva la potencia de datos de B-344 por fila.

1. Puedo tomar $J_p=J$ común con $1\le J\le n^{0.04}$. A cada etiqueta $r$ de $R_0$ le doy un color uniforme de $0$ a $J-1$, con independencia entre etiquetas.
2. En la variante breve, $J_p$ es la mayor potencia de dos $\le M_p^{1-b}/L^4$. Es eventualmente positiva y el mínimo $J_{\min}$ es $\gg n^{0.259038}/L^4$. Doy a cada etiqueta $r$ un color entero independiente uniforme de $0$ a $J_{\max}-1$. El lote $j$ en la fila $p$ usa los colores congruentes a $j$ módulo $J_p$. Se comparte el lote usando un mismo entero $t$ y su reducción en cada fila. Dos filas que escogen enteros distintos en $[0,J_{\min})$ tienen lotes disjuntos.

**Orden de elección.** Fijo las clases verdaderas y las dos selecciones antes de sortear. En ambas variantes se cumple lo siguiente con probabilidad $1-o(1)$, simultáneamente para todas las funciones $j(p)$ de elección de un lote por fila. Estas funciones pueden usar todo el sorteo. Tomo $A'_p,B'_p$ como las intersecciones de $A_p,B_p$ con el lote elegido, y luego hago la poda de §6.2. Con o sin esa poda las listas de (6) conservan (3) y
$$
  \boxed{\quad
  \sum_{p\in P}\frac1p\sum_{q\in F_p}\frac{1_{z_q\notin\mathcal L_{pq}}}q
                         \le 6\mathcal U+o(1).
  \quad}                                                            \tag{19}
$$
Hay una sola clase verdadera de cada visitante en toda la suma. El error y la probabilidad de fallo tienen cotas uniformes en el perfil previo. No se toma la intersección de sucesos sobre perfiles.

### 6.1. Precisión de la lectura

Usaré esta forma de la cuenta exponencial de §1. Para una suma de variables independientes en $[0,H]$ de media total $y$, el fallo de la tolerancia $(1+y)/L$ cuesta $\le 2\exp(-1/(2H L^2))$ por la misma prueba con $t=\pm1/(2L)$. Basta $H\ll L^{-4}$ al unir una cantidad polinómica de pruebas.

Para cada $p,q,z$ y lote, $Y$ antes de la poda es una suma de aportaciones independientes de media total $y_{q c_{p,q}(z)}(A_p)$, cada una acotada por $J_p q/M_p\ll L^{-4}$. Obtengo la precisión en todas esas entradas, y por tanto (2) y (3) para $n$ grande. Para la prueba $V$, en cada sitio alcanzado por $B_p\setminus\{q\}$ escojo antes del sorteo un solo testigo de ese conjunto. Los testigos son distintos pues $prq>n$. Si cuento solo los que caen en el lote, la estimación es insesgada para la puntuación inicial de sitios distintos y minorante de $V$. Se aplica la misma concentración. Por tanto antes de podar, para $q\notin A_p\cup B_p$ en el residuo verdadero,
$$
             Y>\mu_{0,p}+3\epsilon/4,\qquad V>3/8                    \tag{20}
$$
eventualmente, usando $y>\mu_{A_p}+\epsilon$ y la condición de parada de $B_p$. La concentración solo se aplica a los testigos elegidos antes de repartir los primos.

Los colores cumplen también las siguientes cotas. En la primera variante vale (16) y en ambas, para cada módulo $J'$ usado y cada color $j\bmod J'$,
$$
           J'\sum_{r\in R_0:\ \mathrm{color}(r)\equiv j\bmod J'}
                     1/r\le\tau+o(1).
 \tag{21}
$$
Cada aporte está acotado por $2J_{\max}n^{-\ell}\ll L^{-4}$. Lo mismo vale al estimar $s_{A_p}$ y $s_{B_p}$ por filas con sus propios lotes. En particular $\Sigma_A\le2\mathcal U+o(1)$ para las partes muestreadas, también después de borrar. En la variante breve hay $O(M_p^{2b-1} L^3)$ etiquetas por lote en la fila, pues la media de la cuenta es $|F_p|/J_p\ll M_p^{2b-1}L^3$ y se aplica la concentración a la cuenta dividida por esa cota superior. El registro de etiquetas, clases, pertenencias, nivel, origen de fila y decisiones de poda usa $M_p^{0.180+o(1)}$ bits **por fila**. La cota (3) usa la realización original, incluso si después se ocultan algunas marcas de la muestra. Para un solo $t$ todos los nombres leídos pertenecen al mismo lote módulo $J_{\min}$. Las pertenencias a $A_p,B_p$ pueden seguir cambiando por fila. No se estima el coste del registro global por el número de nombres distintos.

### 6.2. Supervivencia de la puntuación tras la poda

En cada uno de los dos grafos bipartitos con aristas $(p,r)$, $r\in A'_p$ o $r\in B'_p$, quito repetidamente las aristas de cualquier vértice de grado positivo que no supere su umbral. Se actualizan los grados después de cada retirada. En la variante breve los umbrales son
$$
 \begin{array}{c|c}
  \text{fila }p & M_p^{(a+b-1)/2}=M_p^{0.0865}\\
  \text{auxiliar }r\text{ con lotes arbitrarios} & n^{(3u-1)/2}=n^{0.05185}\\
  \text{auxiliar }r\text{ con un solo }t & n^{u-\gamma}/L=n^{0.311011}/L .
 \end{array}                                                       \tag{22}
$$
Se usa una de las dos reglas para $r$. En la primera variante las cotas correspondientes son $M_p^{(1+a-b)/2}/J$, $n^{u-\gamma}/J$ y $n^{u-\gamma}$ respectivamente. Los restos de los supervivientes no se cambian. La pérdida de puntuación admisible a continuación vale para cualquier orden de la poda.

Fijo los $w_q=z_q$ verdaderos en (7)–(9). Una arista retirada disminuye la suma ponderada de $Y$ fuera de $H$ a lo sumo en $J_p m_{pr}/(p M_p)$. Lo mismo vale en $V$, pues la unión que se pierde está contenida en los encuentros retirados. Para la parte con $m_{pr}\le C_2 B$ uso (13). Si se elimina por el vértice $p$ en la variante breve, cada arista cuesta a lo sumo
$$
  \frac{C}{pL^{9/2}}\sqrt{\frac{M_p^{1-b}}{r}}
     \le \frac{C}{p L^{9/2}} M_p^{-(a+b-1)/2}.
$$
Si se elimina por $r$, reescribo la primera cota como
$$
       \frac{C}{r L^{9/2}}\frac{\sqrt{r M_p^{1-b}}}{p}
       \le \frac{C}{r L^{9/2}} n^{-(3u-1)/2}.
$$
Pagar el umbral por cada vértice y sumar los recíprocos cuesta $o(1)$. Si se usa un solo $t$, la otra cota de (13) da por arista $C J_p n^{\gamma-u}/(r\sqrt L)$. La suma en $r$ de $\max_{p:r\ \mathrm{usado}} J_p/r$ es $O(L)$ sumando (21) sobre los $O(L)$ módulos posibles, con máximo vacío cero. El tercer umbral de (22) cuesta pues $O(1/\sqrt L)$. En la primera variante el coste por arista al eliminar por $p$ es $\le C J M_p^{-(1+a-b)/2}/(p\sqrt L)$. Al eliminar por $r$ se usa $C J n^{\gamma-u}/(r\sqrt L)$, sumando sobre todo $R_0$ o sobre un solo lote en (16). Se obtiene $O(1/\sqrt L)$ en los tres casos.

**La cola tras el sorteo.** Con $J\le n^{0.04}$ basta el segundo término de (12). Sería incorrecto multiplicar por $J_{\max}$ la cota sin muestreo en la variante breve. En su lugar considero, antes de sortear,
$$
 g_p=\frac1{M_p}\sum_{r\in F_p:\,m_{pr}>C_2B}m_{pr},\qquad
           \sum_{p\in P}g_p/p\ll n^{-0.04521295}/L^{3/2} .
$$
En cada fila y lote estimo $g_p$ con peso $J_p$ en los auxiliares de ese lote. Cada sumando es $\le J_p|F_p|/M_p\ll L^{-5}$, por la intersección única de la pareja con cada visitante y la cota de primos. La estimación simultánea de §6.1 deja una cota superior $g_p+(1+g_p)/L$ para todos los lotes. Al sumar en $p$ cuesta $o(1)$, aun eligiendo el lote después. Se cobra toda la cola del lote, sin condicionar el sorteo en que una arista sea eliminada. Este paso es donde se necesita haber fijado las clases verdaderas.

Por tanto fuera de $H$ el descenso total ponderado de ambas pruebas es $o(1)$. Las parejas que tocan $H$ cuestan $\le\mathcal U+o(1)$ por §2.2. Las excepciones de (20) cuestan $\le5\mathcal U+o(1)$ por (5). En el resto, perder más de $\epsilon/4$ de $Y$ o más de $1/8$ de $V$ solo es posible en masa $o(1)$ por Markov. Esto demuestra (19) con las listas tras la poda. Ninguna de sus longitudes ha aumentado. En particular si $\mathcal U=o(1)$ las filas que se vacían tienen masa $o(1)$, pues cada una perdería al menos la masa de $Q_0$ en (19). La afirmación vale en los dos grafos.

**Versión posterior al sorteo.** En la primera variante, para cualquier registro coherente con (16), incluso si se elige entero al final, sea $\mathcal M^-_{Q_0}$ el máximo tras la poda usando umbrales $\mu_{0,p}+\epsilon/4$ y $1/8$ en (6). Entonces para la lista inicial de ese registro
$$
                 \mathcal M_{Q_0}
                  \le 4\tau T_{Q_0}+\mathcal M^-_{Q_0}+o(1).         \tag{23}
$$
Fijo los $w_q$ que realizan el máximo inicial. Los aciertos en $H$ cuestan el primer término por §5.2, sin hipótesis de masa de auxiliares. Fuera de allí la pérdida por la poda es $o(1)$ por la parte determinista de la prueba anterior. Basta conservar los mismos $w_q$ para la cota inferior del nuevo máximo. Por tanto, si se vacía uno de los grafos salvo filas de masa $o(1)$, ni siquiera optimizar después los orígenes y los restos en toda la franja permite acercarse a la masa completa. Esta es una restricción sobre el mecanismo sin una hipótesis de ofertas.

### 6.3. Coincidencias en muestras sin etiquetas comunes

En la variante breve se puede imponer lo siguiente si $\mathcal U=o(1)$. Asigno previamente a cada $p$ un entero en $[0,J_{\min})$ repartiendo la masa $1/p$ cada vez en la parte de menor masa acumulada. Cada parte pesa $\le s_P/J_{\min}+n^{-u}$. Uso esos lotes y la segunda línea de (22), con la misma asignación en los dos grafos. Si $\xi_n=o(1)$ es el defecto en (19) para esta realización, tomo $k\to\infty$ con $k\le L^4/16$ y $k\xi_n=o(1)$. Al sortear $k$ filas de modo independiente con pesos $1/(p s_P)$, la probabilidad de repetir lote es $O(k^2(1/J_{\min}+n^{-u}/s_P))=o(1)$. La masa esperada de $q\in Q_0$ que pierden su clase verdadera en alguna de ellas es $\le k\xi_n/s_P=o(1)$. Hay pues $k$ filas con muestras disjuntas que admiten simultáneamente **los mismos** $z_q$ salvo masa recíproca $o(1)$ de visitantes.

En cada una de esas filas y para cada uno de los $q$ admitidos hay más de $M_p/(4J_p q)\ge L^4/4$ sitios distintos testigos de $V$. Las clases de dos filas distintas y la de $q$ tienen a lo sumo un punto común ya que $p p' q>n$. Aun retirando todos esos puntos entre las $k$ filas, quedan más de $L^4/8$ sitios por fila para cada $q$ admitido, distintos también entre las filas. Los auxiliares pueden elegirse distintos por la unicidad del encuentro dentro de la fila y la disjunción de lotes entre las filas. Se habla aquí de cada $q$ por separado. El mismo auxiliar puede intervenir en otra consulta. El tamaño $k$ depende de la tasa de la pérdida y no se afirma que todas las filas tengan lotes disjuntos.

### 6.4. Elegir los orígenes después de ver las muestras breves

Hay una forma de recuperar (23) para estas muestras. Se puede elegir al final **todo** el registro, incluso los colores equilibrados de (21), manteniendo el origen de cada fila, de cada auxiliar y el residuo de cada visitante entre las distintas lecturas. Una lectura $i$ elige un lote $j_i(p)$ en cada fila. Sus subconjuntos $A'_{p,i},B'_{p,i}$ de ese lote y niveles no negativos son arbitrarios. Se dan pesos $\pi_i\ge0$ de suma uno en un número finito de lecturas. Impongo una sola restricción de frecuencia, con
$$
 \rho=1-3(1-u)(1+b-a)/2=0.04521295,\qquad
   J_p\sum_{i:\,j_i(p)=j}\pi_i\le n^\rho
               \quad(\text{para cada }p,j).                         \tag{24}
$$
La lista $\mathcal L_{pq,i}$ de cada lectura usa (6). Escribo
$$
 \mathcal N=\sum_{q\in Q_0}\frac1q
          \max_{z\bmod q}\sum_i\pi_i\sum_{p\in P}
                     \frac{1_{z\in\mathcal L_{pq,i}}}p .
$$
Importa que el máximo se toma **fuera de la suma** en $i$. Defino $\mathcal N^-$ igual tras podar separadamente cada lectura según (22) y bajar los umbrales como en (23). En una lectura con un solo $t$ se permite el umbral mayor en las columnas. Sea $\bar\Sigma_A$ la media ponderada de las $\Sigma_A$ antes de podar. Entonces
$$
 \begin{split}
 \mathcal N&\le 4\tau T_{Q_0}+\mathcal N^-+o(1),\\
 \mathcal N&\le 4\tau T_{Q_0}+O(n^\gamma\bar\Sigma_A/\sqrt L)+o(1).
 \end{split}                                                       \tag{25}
$$
Como antes, con $\bar\Sigma_A\le n^{-\gamma+o(1)}$ se puede quitar el término $O$.

En efecto, fijo una elección común de los máximos $w_q$, completando arbitrariamente fuera de $Q_0$. Para cada $p,r$ sea $a_{pr}$ la frecuencia ponderada de que $r$ pertenezca al lote leído en $p$, multiplicada por $J_p$. Se toma cero si $r\notin F_p$. Se tiene
$$
  a_{pr}\le n^\rho,\qquad \sum_r a_{pr}/r\le\tau+o(1)
$$
por (24) y (21). La cola de (9) después de promediar cuesta $O(n^{\rho-0.04521295}/L^{3/2})=o(1)$ por la suma geométrica de §3 y la primera desigualdad. No hay que conocer de antemano qué parejas están en la cola. Las aristas de poca carga se pagan por (13) lectura a lectura, por el coste de poda de §6.2 para la primera línea de (25) y por la masa media para la segunda.

Para el centro $x$ aplico (18) con $S=P_x$, $T=Q_x\cap Q_0$ y peso $a_{pr}$ en $p$ para cada $r$. Esto se justifica integrando en $0\le t\le n^\rho$ con $S$ restringido por $a_{pr}>t$. El término principal sumado con factor $1/n$ lo paga $\tau+o(1)$ por la segunda desigualdad. En el error se pierde a lo sumo $n^\rho$ y basta
$$
                  \rho+h+(v+2h)/2=0.97519095<1 .
$$
El propio punto $x$ aporta a $V$ solo $O(L^{-4})$ en cada lectura. Siguiendo §5.2, los aciertos en estos rectángulos cuestan $\le4\tau T_{Q_0}+o(1)$. Fuera de ellos no interviene el recorte, salvo las filas y columnas excepcionales de (7). Esto completa la prueba de (25). Para el margen subpolinómico se vuelve a restringir a $q\le M_p^{b-\eta}$ como en §4.

**Tamaño del ensayo.** Basta tomar
$$
       D=\lceil J_{\max} n^{-\rho}\rceil
       \ll n^{0.21394805}/L^4
$$
lecturas de pesos iguales con lotes distintos en cada fila, pues $J_{\max}\le 2n^{0.259161}/L^4$ y $D<J_{\min}$ eventualmente. Por ejemplo se pueden escoger cualesquiera $D$ enteros distintos en $[0,J_{\min})$ y compartir el entero de cada lectura entre todas las filas. Otra opción es permutarlos de forma diferente en cada fila. En particular con un entero común se poda **cada** grafo con el mayor umbral de columna de (22), sin agrupar primero las aristas de las distintas lecturas. Para las clases verdaderas del sorteo de §6, (19) obliga a $\mathcal N\ge T_{Q_0}-6\mathcal U-o(1)$ incluso si las lecturas y sus pesos se escogen después. Por contra, (25) no da la versión posterior para una única muestra breve y libre.


### 6.5. Borrado de ventanas de cruces elegidas por pareja

La siguiente restricción afecta a los sitios y permite emplear **todos** los auxiliares del lote. Defino
$$
      \omega=(2-3b)(1-v)=0.145314,\qquad
      0.020\le \alpha\le\omega,\quad
      H_0=\lfloor n^\alpha\rfloor,\quad
      h_0=\lfloor n^{(\omega-\alpha)/2}\rfloor .
$$
Fijo $\alpha$ antes del sorteo de §6. En cada pareja $e=(p,r)$ elijo hasta $h_0$ intervalos de $H_0$ índices consecutivos $t$ de $z_e+tpr$. Borro las incidencias de esa pareja en esos índices. Se puede escoger de nuevo para la otra prueba o para otra lectura. Se decide por pareja, **sin variar en $q$**. Se puede ver el registro completo al decidir, incluso los restos que se desea ensayar.

* En (19) se admite además este borrado en los dos grafos para toda elección de las ventanas. Se puede podar antes o después del borrado, contando en el grafo las aristas que se conserven. Se permite eliminar las que ya no tienen sitios.
* En (23) y la primera línea de (25) se puede efectuar el mismo borrado en la parte derecha, conservando el lado izquierdo intacto. En particular, si toda la puntuación de una prueba solo se apoya en esas ventanas, el máximo inicial cuesta como mucho $4\tau T_{Q_0}+o(1)$ en esas condiciones.
* Valen incluso $2h_0$ grupos de cualquier partición de $[0,K)$ en $O(K/H_0)$ grupos de tamaño $\le H_0$, **la misma partición en cada bloque doble** de §3. La partición se fija antes de los colores para (19) y antes de escoger los grupos para cada pareja. Para las cotas deterministas puede elegirse al ver el registro, con una sola partición por bloque para todas las lecturas. El caso de intervalos se obtiene dividiendo regularmente en partes de tamaño $H_0$, con la última eventualmente más corta.

Así, por ejemplo, cabe una ventana de $n^{0.145314}$ posiciones o hasta $n^{0.062657}$ de tamaño $n^{0.020}$, con los redondeos indicados. Una ventana en el entero original de longitud $\lfloor n^{0.881}\rfloor$, elegida **por pareja**, también cabe en el primer caso, por $pr> n^{u+\ell}/2$ y $u+\ell+\omega=0.8815534$. No hay una ventana común cuya longitud se pueda comparar directamente con $n$.

**Prueba.** Fijo un bloque doble y una de las partes de la partición. Restrinjo $m_e$ de §3 a esa parte y llamo $m_e'$ a la cuenta. Sustituyo $B$ por
$$
          B_0^2=C_1 H_0 (n/P_1)^b/L .
$$
Aquí $B_0\gg n^{(0.020+\ell)/2}/\sqrt L=n^{0.1941697}/\sqrt L$. En (11) hay a lo sumo $B_0^2$ etiquetas disponibles. En §3.2, para una recta solo se pagan $O(H_0+n^{0.190})=o(B_0)$ marcas, sin importar la posición de los índices. En §3.3, si hay puntos por encima del umbral $T$, se tiene $B_0^2/T\ge H_0$. Se mantienen las demás cotas, incluida la altura, por $B_0\le B$ para $n$ grande, pues $K\gg n^{1-v-h}$. Se obtiene (9) con $B_0,m'_e$.

Cobro todas las parejas por encima de $C_2B_0$ **en cada parte**, no solo en las partes elegidas para borrar. En suma sobre bloques y partes el coste en marcas es
$$
 \ll \sum_{P_1,R_1} (K/H_0) B_0^3
 \ll L^2 n^{1-u-\ell+3h/2+\omega/2}
 =L^2 O(n^{0.8958261}).                                             \tag{26}
$$
He usado la cota más tosca de $O(L^2)$ bloques. Para una arista, todas estas partidas juntas cuestan a lo sumo $|F_p|$, pues las partes son disjuntas y cada $q$ marca una sola vez. Por tanto en (19) se les aplica la concentración de la cola de §6.2, ahora con (26) dividida por $n$ para la media global. Las partidas se fijan **antes del sorteo**. En (23) y (25) se puede pagar directamente hasta $n^\rho$ después de promediar, pues $0.8958261+\rho=0.94103905<1$.

En las demás partidas la cuenta por arista borrada es a lo sumo $2h_0 C_2 B_0$. Incluso sumando sobre todos los auxiliares del lote basta (21) y
$$
     \frac{r h_0 B_0}{M_p}
       \ll \frac{ n^{\omega/2} M_p^{3b/2-1}}{\sqrt L}
       \ll \frac1{\sqrt L} ,                                         \tag{27}
$$
por $r\le M_p^b$ y $M_p\gg n^{1-v}$. En efecto (27) se multiplica por $J_p/(pr)$ al pagar la puntuación. El descenso de $V$ está dominado por la suma de las incidencias retiradas, incluso si un sitio tenía más de un testigo. Esto acota la pérdida fuera de $H$ por $o(1)$ simultáneamente para todas las decisiones de borrado y de poda. Si se retiran también aristas sin sitios, no causan pérdida adicional. Una arista retirada por grado se paga con las cotas de §6.2, con independencia de los huecos que tenga. En $H$ se emplea §2.2 para las clases verdaderas o §5.2 y (24) para los máximos posteriores. Usando una sola vez la holgura de los umbrales para la pérdida combinada se obtienen las tres afirmaciones.

El recorte de (7) importa aquí. Con las clases de §4.1 una sola posición de la progresión de cada pareja puede explicar la puntuación de $Y$ en casi todos los visitantes. El exponente $0.190$ de ese recorte permite tratar también las ventanas cortas en (26). La cota elemental que pagaría $h_0 H_0 n^{0.190}$ marcas por arista después del recorte no basta en el extremo $\alpha=\omega$.


## 7. Una condición necesaria de divergencia para las clases verdaderas

Hay una consecuencia que no usa sorteo, registros ni la segunda selección. Solo entran las **clases verdaderas completas** de $P,R_0$ y el origen de cada una. En (7)–(10) fijo $w_q=z_q$ y tomo $J_p=1$. Escribo
$$
   K_e^*=M_p/r,\qquad
   \mathcal T_e=\{(q,t):q\in F_p\setminus\{r\},\
     z_e+tpr\in [1,n]\cap X_q\setminus H\},\qquad m_e=|\mathcal T_e|
$$
para $e=(p,r)$, $p\in P$, $r\in F_p$. Se toma $t\ge0$. Hay a lo sumo una marca por $q$ en cada $\mathcal T_e$. Para un $Z\ge1$ fijo solo uso las parejas con
$$
                 ZK_e^* < m_e\le C_2 B .                              \tag{28}
$$
La escala $B$ es la del bloque de $e$. Para cada pareja de (28) se permite señalar un subconjunto $S_e\subseteq\mathcal T_e$ de **primeras marcas**. Se exige el siguiente límite compartido por los distintos $r$,
$$
      \forall p,q\qquad \sum_{r:\,(p,r)\text{ cumple (28)}}
            \sum_{t} 1_{(q,t)\in S_{pr}}
                          \le \lfloor\epsilon M_p/q\rfloor .
                                                                    \tag{29}
$$
Por tanto el total de primeras marcas dividido por $n$ es $\le\epsilon T_{R_0}+o(1)$. Pongo $h_*=\lfloor(\lfloor n^\omega\rfloor-1)/2\rfloor$ con $\omega=0.145314$. Para esa asignación sea
$$
 \mathcal D_n(Z)=
 \max_{(S_e)\text{ según (29)}}\frac1n
 \sum_{e\text{ de (28)}}\frac1{K_e^*}
 \sum_{(q,t)\in S_e}
 \#\{(q',t')\in\mathcal T_e: |t'-t|>h_*\} .
                                                                    \tag{30}
$$
Las cuatro etiquetas $p,r,q,q'$ son distintas. El segundo sitio está separado del primero por más de $h_*pr$. El máximo es explícito. Para cada $p,q$ se ordenan sus marcas por el pago individual en (30) y se toman las primeras hasta el presupuesto (29). Si se quiere evitar toda constante implícita en el cálculo, se puede sustituir el tope $C_2B$ de (28) por $\sqrt{K(n/P_1)^b}$ en cada bloque diádico. El tope nuevo es mayor para $L>C_1 C_2^2$, de modo que aumenta o conserva (30) y sigue valiendo la conclusión siguiente.

**Proposición.** Uniformemente en las asignaciones libres y para $Z$ fijo,
$$
 \boxed{\quad
   \big(\epsilon T_{R_0}-(3\epsilon+2Z)\mathcal U-o(1)\big)_+^2
               \le 2\mathcal U\,\mathcal D_n(Z).
 \quad}                                                             \tag{31}
$$
El término $o(1)$ de la izquierda se puede tomar no negativo. En particular, a lo largo de cualquier sucesión con $\mathcal U=o(1)$ se necesitaría, para **cada** $Z$ fijo,
$$
       \liminf \mathcal U\,\mathcal D_n(Z)
             \ \ge\ \tfrac12\epsilon^2\big(s\log(v/u)\big)^2>0 .
$$
Se impone la divergencia incluso tras excluir los centros, todos los valores de la cola (9), las progresiones con a lo sumo $Z$ marcas por posición en media y los segundos encuentros próximos al primero. La cuenta sin (29) podría crecer simplemente por el número de primeras marcas.

**Prueba.** Tomo $A_p$ de la primera selección de §2.1. En cada $q\notin A_p$ el criterio de parada proporciona más de $\epsilon M_p/q$ auxiliares de $A_p$ que encuentran a $q$. Señalo exactamente $\lfloor\epsilon M_p/q\rfloor$ de ellos como primeras marcas. Excluyo las parejas $p,q$ que tocan $H$. Por (5) y §2.2 la masa de las parejas sin señalar por estas dos razones es $\le3\mathcal U+o(1)$. Las primeras marcas restantes están fuera de $H$. Su número dividido por $n$ es al menos
$$
              \epsilon(T_{R_0}-3\mathcal U)-o(1),
$$
por $pM_p\sim n$ y $\sum_p |F_p|\ll n^{v+h}=o(n)$. Elimino las parejas $e$ fuera de (28). La cola cuesta $o(1)$ por (9). La parte baja cuesta a lo sumo $2Z\mathcal U$ ya que
$$
    \frac1n\sum_{p\in P}\sum_{r\in A_p} K_e^*
       =\frac1n\sum_p M_p s_{A_p}\le2\mathcal U .                     \tag{32}
$$
Llamo $S_e$ a lo que queda. En cada $e$ sea $b_e$ el mínimo de primeras marcas restantes después de borrar un intervalo de $\lfloor n^\omega\rfloor$ posiciones. Se admite recortarlo en los extremos. Por (26)–(27) con $J=1$, el coste de borrar los peores intervalos simultáneamente es $o(n)$ en marcas. Esto vale para cualquier selección de primeras marcas, al pagar todas las marcas retiradas de $\mathcal T_e$. Resulta
$$
    \frac1n\sum_e b_e
      \ \ge\ \big(\epsilon T_{R_0}-(3\epsilon+2Z)\mathcal U-o(1)\big)_+ .
$$
Para cada primera marca de $S_e$ hay al menos $b_e$ primeras marcas fuera de la ventana centrada en ella de radio $h_*$. Cuentan también como segundas marcas. Así la suma interior de (30) da por lo menos $|S_e|b_e\ge b_e^2$. Cauchy con pesos $K_e^*$ sobre los $e$ con primeras marcas y (32) prueban (31). El uso de la ventana centrada en una primera marca no requiere elegir ventanas distintas en la estimación de la pérdida. Se ha cobrado antes una sola, la peor de cada pareja.

**Aplicación de primer orden.** Bastaría que para algún $Z$ fijo y $C\ge1$ se probase $\mathcal D_n(Z)\le C$ para todas las asignaciones y todo $n$ grande. Con $T_*=s\log(v/u)$ se tendría entonces
$$
   \mathcal U\ge d_*=
       \min\left(\frac{\epsilon T_*}{2(3\epsilon+2Z)},
                       \frac{\epsilon^2T_*^2}{18 C}\right)>0
$$
eventualmente. En efecto, por debajo del primer umbral el paréntesis de (31) vale al menos $\epsilon T_*/3$ para $n$ grande, de donde el segundo umbral. El cobro de §2 daría $\limsup\varepsilon_n\le \exp(-1-d_*/2)$. **La cota uniforme de (30) está abierta.**

### 7.1. Primer término que no queda acotado

Para una primera marca con $x=z_e+tpr$, defino
$$
 E_{e,t}=\{d\in\mathbb Z: |d|>h_*,\quad x+dpr\in[1,n]\setminus H\}.
$$
El pago antes del factor $1/K_e^*$ se descompone exactamente como
$$
 \begin{split}
 &|E_{e,t}|s_{F_p\setminus\{q,r\}}\\
 &\quad +\sum_{q'\in F_p\setminus\{q,r\}}
     \left(
       \sum_{d\in E_{e,t}}
         1_{\,d\equiv(z_{q'}-x)(pr)^{-1}\bmod q'}
       -\frac{|E_{e,t}|}{q'}\right).
 \end{split}                                                       \tag{33}
$$
En efecto $t+d$ recorre los segundos índices admisibles y $q$ no se repite. Como $|E_{e,t}|\le K_e^*+1$, la primera línea aporta $\le(s+o(1))\epsilon T_{R_0}+o(1)$ a (30) por (29). El hecho de que $H$ se calcule con las mismas clases no cambia esta identidad. No se interpreta el suceso de la segunda línea como independiente de $H$.

**Primer ensayo siguiente.** Para cada $p,q$ ordenar las discrepancias de la segunda línea de (33) divididas por $K_e^*$ y sumar solo las positivas hasta (29), compartiendo el presupuesto entre los bloques de $r$. Ensayaría primero una cota por el segundo momento en **dos índices de partida distintos**, separando los términos en que se repite la segunda etiqueta $q'$. Para esa etiqueta los dos desplazamientos deben satisfacer
$$
            x+dpr \equiv \widetilde x+\widetilde d\,\widetilde p
                  \widetilde r\pmod{q'} .
$$
Si los enteros son distintos, a lo sumo dos primos de la banda dividen su diferencia. Si son iguales esa restricción desaparece y hay que pagar el sitio repetido aparte. El primer control que falta es sumar esas repeticiones en los subconjuntos de mayor discrepancia, manteniendo (29). Estimar las frecuencias por fila con el valor absoluto antes de sumar en $q'$ deja el factor $B/K_e^*$ de (13), que puede crecer como una potencia. Ni (3) ni el presupuesto de primeros encuentros eliminan ese factor.

### 7.2. Alcance frente a los antecedentes

El anexo A proporciona el test de grado y el descuento con ofertas. El centro de §4.1 discrimina su primer fallo al suprimirlas incluso con la mejor opción por primo. La inversa de §4 requiere el peso pequeño indicado, que (5) no proporciona con una tasa de potencia. La aplicación de (18) a los grupos de (7) ya permite dejar libres las demás opciones al estimar la prueba conjunta. La poda y el borrado dejan abierta la contribución de muchos auxiliares en muchas posiciones fuera de esos grupos.

En [B-342 §3](../filas_desiguales/informe.md) se ensayan grupos de etiquetas en otras franjas. En §6.5 se agrupan posiciones de una progresión de paso $pr$ y se cobra incluso la multiplicidad de los visitantes fuera de los centros. En [B-324](../descuento_general/alcance.md) las condiciones de masa y de coste de las listas tienen otro dominio. Las reconstrucciones de [B-345](../semilla_global/informe.md) y [B-346](../etiquetas_previas/informe.md) ya estudian listas globales y perfiles de pérdida pequeña con pocas entradas. Aquí no se pretende reducir esa cantidad de datos globales. La restricción nueva afecta a qué aciertos de las listas inducidas por (4) pueden sostenerse en común después de retirar auxiliares y posiciones. Las comparaciones no se usan como lemas.


## 8. Relevo, versiones y reproducción

Copia local de producción `r20/filas_compartidas` en `dfcdcfe3eb7a9d2411788e97eb74251429b1cd0e`, reserva `8d56bb31916c805110083c77064e430eab134f73`. Las versiones de estado, prioridad y catálogo son 148/15/310. El SHA-256 de `docs/research/priority-state.json` en la copia es `4bfe01c7e75100c01d15e31e1539041c3c2e324a070e89a6d8cfad60e0338b82`. En la comprobación de las 03:10 UTC la referencia local `main` estaba en `acbd1176267810e49672d2297939ba6dee33d913` con 148/15/314. Se conservaron la ficha y reserva de B-350, las fuentes y los diez controles antecedentes contrastados. Sin remoto configurado.

### 8.1. Fuentes y alcance de la lectura

Leí las instrucciones de entrada, el procedimiento, el estado, la ficha, los relevos y su evidencia pertinente. Cotejé los ocho SHA-256 fijados en la ficha. Las rutas que empiezan por `packets/` o `reviews/` son relativas a `research/`.

| Fuente fijada | SHA-256 |
| --- | --- |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `packets/ternas_bidireccionales/alcance.md` | `4cdc4ae0d88dbabe335ee366fbbeb11ad0d385cbdd44d3be41035421d1864005` |
| `packets/ternas_bidireccionales/informe.md` | `0bc4b49db31b381a82ba25b5f5c3d7a526fa2f17d75893c538a5c0ef5912ad7d` |
| `reviews/lectura_ternas344/informe.md` | `804c2e86c3f204d85f92b5c2d92088394bd8dbe6db1cee96653f451d266ff5d8` |
| `packets/patrones_cubos/alcance.md` | `f9be4b39b3e4d0e0fcb14a0c52c062387f6202cc00b68a515a30aecb5d2872f5` |
| `packets/filas_desiguales/alcance.md` | `fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897` |
| `packets/descuento_general/alcance.md` | `c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed` |
| `packets/poisson_altos/alcance.md` | `7c93fb698e767679f5ac6887ac1b690f19baf652d9d739d578cad4d83aaf9185` |

Informes complementarios, con lectura limitada a las secciones pertinentes y pasajes de comparación. Las demostraciones utilizadas se han reconstruido en este informe. El dictamen de §1 se refiere al anexo A, sin extender el dictamen de los antecedentes a los resultados nuevos.

| Directorio de `informe.md` y secciones de interés | SHA-256 |
| --- | --- |
| `packets/curvatura` §§1–5 | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |
| `reviews/lectura_curvatura` §§1–4 | `24c30ab53861012353f361935f6d0af88c0f350988f29383af2622fb0deb495c` |
| `packets/brecha_parejas` §2.2 | `ebe9e6f295751374ca8c0e15def8889d3c91c46b92230a90c788487c5bdedaf3` |
| `packets/vecinos_fijos` §§2.2 y 7 | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |
| `packets/marcas_exactas` §5.2 | `e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d` |
| `packets/poisson_altos` §4.1 | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| `packets/patrones_cubos` §8.2 | `4d60bfb75e7b79745148c75e7cd3a23f0258cb7c2ccea9715c677e0667608165` |
| `packets/filas_desiguales` §§1–3 | `c7dd1c713f0f8d1df3308ee5283a77c9daa33a00d8ead0dff81294edb6cc0db8` |
| `packets/semilla_global` §§1–7 | `38e0da39773461a4211e630dbd5eca7643c7b69d8d22198a8076680c8f072d02` |
| `packets/etiquetas_previas` §§6–9 | `fb0a9ba79268a44099650767059fcedd39232e7741ee4616274d6e69dc7acda0` |

### 8.2. Controles

En Python 3.12.14, desde la raíz, ejecuté las cuatro modalidades siguientes, también con `-B` para evitar la caché. El control de autor tiene SHA-256 `215187ca898cd364aa0303ad3e7a66b5cb4bb64e79ec520122501be8fc517122`.

```sh
python3 research/packets/filas_compartidas/verificar.py
python3 -O research/packets/filas_compartidas/verificar.py
python3 research/packets/filas_compartidas/verificar.py --self-test
python3 -O research/packets/filas_compartidas/verificar.py --self-test
```

El positivo sale con código 0 y el negativo con 10. En cada pareja coinciden las salidas byte a byte. Sin salida de error. Con límites por ejecución de siete segundos y 2 000 000 000 bytes de espacio de direcciones, las cuatro ejecuciones terminaron en menos de un segundo cada una y el máximo de memoria residente de los hijos quedó por debajo de 20 000 KiB. Las dos salidas son

```text
CONTROL_OK potencias 25 determinantes (8720, ((17, 2, 3), (19, 8, 10), (7, 16, 38))) cajas_lotes_podas_saltos ((1000, 9), (40960, 7680), (1225, 24, 4), (39, 4, '867932/1786151325')) filas (((489527, 26, 16, 5838), (487154, 24, 16, 5385)), 7)
VIOLATION: orígenes incompatibles (2053, 2063) 2207 (1718, 1574)
```

* Se comparan exponentes racionales y márgenes de las bandas. Se verifican los costes de rango, tres valoraciones de menores no nulos, una curva de Vandermonde y reducciones singulares con factor doble.
* Para $n=6901$ el ejemplo de dos centros usa otras franjas. Se cuentan las cajas de (18) con una cota finita por autocorrelación en las unidades. Se enumeran los $2^{10}$ repartos de etiquetas en dos lotes para cada una de 40 consultas. Se comprueban las marcas modulares contra conjuntos de sitios, la partición de las ventanas y todas las decisiones de una poda que elimina vértices en ambos lados. En (28)–(33) se ensayan los cortes finitos $K_e^*/8<m_e\le5$, el cupo $\lfloor M_p/(4q)\rfloor$ y la ventana de tres índices. Se coteja el máximo por enumeración y la identidad de desplazamientos.
* Para $n=1005000000$ se calculan **las bandas exactas** por raíces enteras. Hay dos filas y 23 visitantes interiores. La selección de grado se detiene en 16 auxiliares en cada una. En siete consultas interiores rechazadas en ambas, las puntuaciones tienen el mismo máximo estricto en el residuo original. La prueba negativa desplaza el centro de la segunda fila en un paso de esa fila. Se conservan las comprobaciones locales, incluidos los máximos. Falla al invertir conjuntamente (4).
* Ejecuté las cuatro modalidades también sobre los `verificar.py` de `ternas_bidireccionales`, `patrones_cubos`, `filas_desiguales`, `descuento_general`, `poisson_altos`, `curvatura`, `brecha_parejas` y `vecinos_fijos` y los `control.py` de `lectura_ternas344` y `lectura_curvatura`. En los diez casos obtuve `CONTROL_OK` con 0 y `VIOLATION:` con 10, salidas idénticas con y sin optimización en cada caso, dentro de los mismos límites.
* Pasaron `git diff --check`, `python3 tools/check_public.py` y `python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/filas_compartidas --allow-no-receipt --strict-warnings`. Este último solo inspecciona el verificador, sin generar recibo. La prueba escrita queda pendiente de revisión independiente. El cálculo finito no certifica el paso asintótico. No hubo cambios ni ejecución de Lean.
