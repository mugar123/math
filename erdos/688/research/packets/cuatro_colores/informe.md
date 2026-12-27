# B-265 · Cuatro colores en un solo cruce y todos los objetivos de un intervalo corto

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva `fc33b4b2024c8648ee3e5d7cc2c5fa41d27591b0`, copia `9b315e138a25ada6d8fcd966cd2f6fd1546adca8`, lote 124, versiones 88/13/159. Prueba de autor para revisión.

**Pregunta.** Suponiendo que se pierde una proporción $o(1)$ de incidencias, ¿puede faltar un objetivo de suma en el entorno de un cruce si se usan cuatro primos distintos de ese cruce, se exigen posiciones de color único y se borran además algunos términos a voluntad? Se intentó provocar el fallo en un objetivo común a muchas etiquetas. La obstrucción con tres términos desaparece al añadir el cuarto. Doy también la versión sin la hipótesis de pérdida, indicándola por separado.

## 1. Resultado

Fijemos
$$
 1/e<u<v\le3/8,\qquad
 a=3v-1/2,\qquad R=n^a,\qquad I=\{1,\ldots,n\}.
$$
Así $v<a\le1-v$ y $a<2u$. El ejemplo $u=0{,}368,\ v=0{,}370$ da $R=n^{0{,}610}$. Se toma una clase arbitraria por primo en $\mathcal P=(n^u,n^v]$. En cada sitio $x$ del intervalo escribimos $S_x$ para los primos de esa banda cuya clase contiene a $x$, y $D(x)=|S_x|$. Ponemos
$$
 w=\frac1n\sum_{x\in I}(D(x)-1)_+,\qquad
 Z=\sum_{x\in I}\binom{D(x)}2.
$$
Una **incidencia** es $(x,\{p,q\})$ con $p,q\in S_x$ distintos. Hay $Z\asymp n$ incidencias. Un sitio de color único $p$ tiene $S_x=\{p\}$. Se puede exigir en su lugar color único en una familia más amplia de clases que incluya a $\mathcal P$, usando para $w$ la pérdida de esa familia. El recuento $Z$ y las incidencias se mantienen solo en $\mathcal P$.

### 1.1. Palabras de color único y sumas exactas

Supongamos $w\to0$. Se fijan de antemano cualquier cota $F=F(n)\ge1$ con $F=n^{o(1)}$ y un entero $J\ge1$ con $Jw=o(1)$. Por ejemplo se puede tomar $J=\lfloor w^{-1/2}\rfloor$. Para cada primo $p$ se pueden elegir hasta $J$ multiplicadores enteros no nulos, distintos, de módulo a lo sumo $n^u$. Se eligen **por fila** y tras ver todas las clases. Se puede incluir el 1 sin cambiar la condición sobre $J$. En el ejemplo principal, se exige la lista completa $1\le |j|\le J$ contando $2J$ multiplicadores.

Después de ver las listas se pueden retirar $o(n)$ incidencias, de modo que se cumpla simultáneamente lo siguiente.

1. En cada incidencia conservada y para cada uno de sus dos primos $p$, hay $(2-o(1))R/p$ enteros $t$ con $0<|pt|\le R$ tales que **todos** los sitios $x+jpt$ de la lista son de color único $p$. Se llama $T_{x,p}$ al conjunto de estos $t$. Las posiciones se toman en el intervalo original, sin vuelta. El término $o(1)$ es uniforme.
2. En un mismo $x$ se toman dos incidencias conservadas, de parejas disjuntas, y se ordenan sus cuatro primos como se quiera. En cada $T_{x,p_i}$ se pueden borrar otros $o(R/p_i)$ términos a voluntad. Sean $T_i$ los conjuntos finales. Para todo $1\le m\le F$ y **todo entero** $|d|\le mR/2$ hay
$$
 \boxed{\quad
 \#\left\{(t_1,t_2,t_3,t_4)\in\prod_i T_i:
       p_1t_1+p_2t_2+m p_3t_3+m p_4t_4=d\right\}
     \asymp \frac{R^3}{m p_1p_2p_3p_4} .\quad}                       \tag{1}
$$
   Las constantes de (1) son uniformes. Los borrados adicionales se pueden elegir **incluso después de conocer la cuaterna, sus coeficientes y el objetivo**, siempre dentro de un presupuesto relativo que tiende a cero. No se hace una nueva retirada de incidencias al variar el objetivo o los pesos.
3. En los sitios $x$ que suman $Z-o(n)$ incidencias, el grado tiende uniformemente a infinito y una proporción $1-o(1)$ de las parejas del sitio se conserva. Por ello, en esos mismos sitios, una proporción $1-o(1)$ de las cuaternas ordenadas de etiquetas distintas satisface (1). También se puede elegir en cada uno una sola pareja conservada y usarla con todas las demás parejas conservadas disjuntas de ella.

Por ejemplo, para $m=1$ se puede imponer que la suma de cuatro sitios de color único sea $4x+d$ para **cada** $|d|\le R/2$. Los mismos cuatro pasos producen las palabras completas. En particular los sitios $x+jp_it_i$ de todas las palabras con un $j$ común suman $4x+jd$ sin nuevas elecciones. Los cuatro representantes de $j=1$ son distintos, ya que el mínimo producto de dos primos de la banda excede $R$ y los desplazamientos no son nulos. Para un $j$ común distinto de cero sigue siendo así por inyectividad. El número de soluciones garantizado crece como mínimo a la escala $n^{5v-3/2-o(1)}$.

### 1.2. Alcance y por qué hacen falta cuatro términos

* El argumento de suma no necesita $w\to0$. Para cualesquiera clases hay una retirada de $o(n)$ incidencias tal que (1) vale con cualesquiera conjuntos que omitan una fracción $o(1)$ de los índices completos $|p_it_i|\le R$, sin pedir las palabras. También hay una constante $\epsilon_0>0$ que permite, en cada término, una fracción omitida de hasta $\epsilon_0$ en (1). Para tres primos se obtiene una fórmula local sin borrados.
* Con **tres** primos y un objetivo fijado, incluso en las ternas que mezclan puntualmente, se pueden suprimir todos los testigos quitando solo $O(R/(qr))=o(1)$ en proporción de la primera fila, donde $q,r$ son los otros dos primos. Es una obstrucción para borrados arbitrarios. No prueba el mismo fallo para los términos que excluye por sí sola la condición de color único.
* La ley en (1) es local en una raíz y uniforme en cada entero objetivo. En [B-260](../segmentos_crt/informe.md) se suman dos segmentos de pasos que son productos de dos primos, y se obtiene una cota para su unión al variar la raíz. Aquí cada paso usa **un** primo, y se fuerza un recuento en cada objetivo para cada elección admisible en la raíz. Las [palabras de B-261](../proceso_colores/informe.md) motivan la prueba del §3. Doy el argumento necesario sin suponer los resultados de ninguna de las dos fichas.
* Queda por ver si la aritmética de las demás clases impide alguna de estas sumas en una cantidad suficiente de cruces. No se obtiene aquí una mejora de $1/e$.

## 2. Parejas que no admiten una relación corta en su sitio

Sea $s=\sum_{p\in\mathcal P}1/p=\log(v/u)+o(1)$ por Mertens. Para dos primos distintos el número de sitios donde aciertan ambos es $n/(pq)+O(1)$ por el teorema chino de los restos. Como $\sum p^{-2}\le n^{-u}s$, se obtiene
$$
 Z=\tfrac12 n s^2+O(n^{2v}+n^{1-u})\asymp n.
$$
Para un intervalo $I'\subseteq I$ vale la misma fórmula con $n$ en el término principal sustituido por $|I'|$ y los mismos errores. Para tres primos distintos hay a lo sumo un sitio común, porque el producto excede $n$.

Se necesita una cota muy débil sobre la velocidad con la que se podría anular $w$. Tomando $g=(D-1)_+$, la identidad $g^2+g=D(D-1)$ da $\mathbb E g^2\gg1$ cuando la pérdida de la banda tiende a cero. La unicidad de la terna da $\mathbb E g^3\le\mathbb E D^3\ll1+n^{3v-1}$. Para todo perfil, si la pérdida de la banda es al menos la mitad de $\mathbb E D(D-1)$ no hay nada que estimar. En caso contrario, por $(\mathbb E g^2)^2\le\mathbb E g\cdot\mathbb E g^3$,
$$
                     w\gg n^{1-3v}.                                    \tag{2}
$$
También vale si se usa la pérdida mayor enunciada en §1.

Definimos $B=\max(F,\log n)$, $H=10 B^4 n^{1/2-v}$. Llamaremos mala a una incidencia $(x,\{p,q\})$ si para algún $r\in S_x\setminus\{p,q\}$ existen enteros $\ell_1,\ell_2,\ell_3$ no todos nulos con
$$
 \ell_1 p+\ell_2 q+\ell_3 r=0,\qquad
                   \max_i|\ell_i|\le H.                               \tag{3}
$$
Se tiene $H<n^u$ eventualmente. Ningún coeficiente puede ser cero, pues de lo contrario la coprimalidad de dos primos obligaría a que los dos coeficientes restantes fuesen cero.

**Retirada.** Podemos quitar todas las incidencias malas a coste $o(n)$. Primero se retiran todos los pares con algún primo mayor que $n^v/B^{10}$. Cuestan $o(n)$ por la fórmula de parejas y Mertens, pues $10\log B=o(\log n)$. Después, fijados $p,q,\ell_1,\ell_2$, el entero $\ell_1p+\ell_2q$ no se anula y tiene módulo $\le2H n^v=n^{1/2+o(1)}$. Solo $O(1)$ primos $r>n^u$ pueden dividirlo. Cada terna permite a lo sumo un $x$. El número de incidencias que se retiran después del primer paso es por tanto
$$
         \ll (n^v/B^{10})^2 H^2 \ll n/B^{12}.                          \tag{4}
$$
Esto excluye **cualquier** tercer primo de $S_x$ con (3) para una pareja que quede. No se restringe el tamaño del tercer primo dentro de la banda, ni se toma un promedio sobre él. Basta haber retirado la franja estrecha de los extremos de la pareja. Esta retirada permite trabajar en la escala exacta $a=3v-1/2$ y permitir $F=n^{o(1)}$.

## 3. Qué proporción de las palabras sobrevive

Esta demostración se inspira en la media sobre desplazamientos de [B-261 §2](../proceso_colores/informe.md). Aquí se gana el coste $O(w)$ por letra en vez de utilizar solo una cota de raíz cuadrada, al trabajar con intervalos más largos de índices. Las letras pueden variar por fila.

Retiro los $x$ a distancia $\le n^u R+1$ del borde de $I$. Como $a+u<1$, esta retirada cuesta $o(n)$ por §2. Los demás $x$ no tienen salidas del intervalo para ninguna letra permitida. Añadimos el multiplicador uno a todas las listas si hace falta.

### 3.1. Promedio sobre los índices de una letra

Para $p$ fijo parametrizo su fila por $b_p+pz$, $z\in I_p$ intervalo de $N_p+O(1)$ enteros, $N_p=n/p$. Sea $B_p(z)$ el indicador de que allí acierta además alguna otra etiqueta, de la familia que se usa para la pérdida. Se extiende por cero. Escribimos
$$
 \theta_p=\frac{1}{N_p}\sum_z B_p(z),\qquad
              \sum_{p\in\mathcal P}\frac{\theta_p}p\le 2w.
$$
La segunda desigualdad cuenta incidencias en sitios múltiples, donde el grado total es a lo sumo dos veces el exceso. Para $q\ne p$ de la banda escribimos $c_{p,q}$ para la clase **del índice** $z$ en la que se acierta también en $q$. Definimos en todos los enteros
$$
 d_p(z)=\sum_{q\in\mathcal P\setminus\{p\}}1_{z\equiv c_{p,q}\bmod q},\quad
 L_p=\lfloor R/p\rfloor,\quad
 d_{p,j}(z)=\frac{1}{2L_p+1}\sum_{|t|\le L_p}d_p(z-jt).
$$
Para toda letra permitida $j$,
$$
 \frac1{N_p}\sum_{z\in I_p}|d_{p,j}(z)-(s-1/p)|^2
       \ll n^{4v-1-a}\ll w .                                          \tag{5}
$$
Para probar la primera cota desarrollamos los indicadores en frecuencias $h/q$, $1\le h<q$. Para cada $q$ la suma de cuadrados de los coeficientes después de promediar es
$$
 \frac1{q^2}\sum_{h=1}^{q-1}
 \left|\frac{1}{2L_p+1}\sum_{|t|\le L_p}e(hjt/q)\right|^2
 \le\frac{1}{q(2L_p+1)},\qquad e(y)=e^{2\pi i y}.
$$
En efecto $0<|j|<q$ y $2L_p+1<q$ eventualmente, ya que $a<2u$. Basta añadir $h=0$ y aplicar ortogonalidad. Los coeficientes tienen por tanto suma de cuadrados $O(1/L_p)$.

Para frecuencias separadas por $\Delta$ en el círculo, la norma al cuadrado de la síntesis en $m$ enteros consecutivos es a lo sumo $\Delta^{-1}+4\pi m$. Por dualidad se comprueba sobre $T(y)=\sum_{k=0}^{m-1}a_k e(ky)$, pues desplazar el intervalo solo cambia fases. En el arco de longitud $\Delta$ de cada frecuencia se acota su valor de $|T|^2$ por la media del arco más la integral de $2|TT'|$. Los arcos tienen interiores disjuntos y la suma se acota por Parseval y Cauchy. En (5) las fracciones son distintas y distan al menos $n^{-2v}$. La cota es entonces
$$
  \ll (1+n^{2v}/N_p)/L_p\ll n^{4v-1-a}.
$$
Aquí $3v>1$. La segunda desigualdad de (5) resulta de $4v-1-a=v-1/2\le1-3v$ porque $v\le3/8$, y de (2).

### 3.2. Volver a los cruces

Elijamos una letra $j_p$ por fila. Sumamos en cada incidencia orientada $(x,p,q)$ la fracción de índices $|t|\le L_p$ que llevan a un sitio múltiple por esa letra. Normalizada por $n$ y restringida a los $x$ interiores, esta suma está acotada por
$$
 \sum_{p\in\mathcal P}\frac1p\,
       \frac1{N_p}\sum_{z\in I_p} B_p(z)d_{p,j_p}(z)
 \ll \sum_p\frac{\theta_p+\sqrt{\theta_p w}}p\ll w.                   \tag{6}
$$
Se ha hecho el cambio del índice de $x$ al de $x+j_ppt$ y se ha extendido la cuenta de compañeros $d_p$ sin restringir el origen. Las desigualdades usan (5) y dos aplicaciones de Cauchy. En la lista de cada fila podemos añadir repeticiones de uno hasta tener $J+1$ entradas. La fracción de índices que fallan alguna letra suma, sobre las incidencias orientadas, $O(n(J+1)w)$. El índice cero está incluido entre los que fallan, puesto que la raíz es múltiple.

Marcamos una incidencia si en alguno de sus dos primos esta fracción supera $\sqrt{(J+1)w}$. Por Markov se retiran $O(n\sqrt{(J+1)w})=o(n)$ incidencias además de las ya retiradas. Queda probado el primer punto del §1.1.

Para comprobar el tercero, los sitios de grado menor de $T$ aportan a lo sumo $Tnw/2$ incidencias, por $\binom d2\le T(d-1)_+/2$ si $d<T$. Tomamos $T\to\infty$ con $Tw\to0$. Si se ha retirado una fracción total $\eta=o(1)$ de incidencias, los sitios en que se retiró una proporción mayor que $\sqrt\eta$ tienen masa a lo sumo $\sqrt\eta$ respecto de $Z$. En los restantes, cada una de las dos parejas de una cuaterna orientada uniforme sin reemplazo es uniforme entre las parejas de la raíz. La proporción que ha de descartarse es a lo sumo $2\sqrt\eta$.

## 4. Recuento de tres términos con una sola pareja conservada

Sean $p_1,p_2,p_3$ distintos en un mismo $S_x$. Basta que **una de las tres parejas** se haya conservado en el §2. Por tanto no existe relación (3), con cualquier orden de los tres. Tomo coeficientes enteros positivos $c_i\le F$ de máximo $m$ y con $\gcd(c_1,c_2,c_3)=1$. Podemos reordenar para que $c_3=m$. Sea
$$
      P_i=c_i p_i,\qquad T_i^*=R/p_i.
$$
Los $P_i$ no necesitan ser coprimos dos a dos. Su máximo común divisor es uno, pues los primos $p_i$ son distintos y mayores que $F$ para $n$ grande.

### 4.1. Fórmula local suave

Sean $\psi_i$ funciones $C^\infty$ fijas de soporte compacto en la recta. Para cualquier entero $d$ y cualquier $A>0$ fijo se tiene
$$
 \boxed{\quad
 \frac1{\prod_{i=1}^3 T_i^*}
 \sum_{\substack{t_i\in\mathbb Z\\ \sum P_i t_i=d}}
             \prod_{i=1}^3 \psi_i(t_i/T_i^*)
 =
 \frac{1}{mR}\left(
   \int_{\mathbb R^2} G_d(y,z)\,dy\,dz+O_{\psi,A}(B^{-A})\right)
 \quad}                                                               \tag{7}
$$
con
$$
 G_d(y,z)=\psi_1(y)\psi_2(z)
     \psi_3\!\left(\frac{d}{mR}-\frac{c_1}{m}y-\frac{c_2}{m}z\right).
$$
El error es uniforme en $x,d$ y en todos los primos y coeficientes admisibles. El uso del máximo en la variable eliminada da cotas uniformes de todas las derivadas de $G_d$ y de su soporte.

Eliminamos $t_3$. Solo se exige $P_1t_1+P_2t_2\equiv d\bmod P_3$. Desarrollamos la congruencia en frecuencias $0\le h<P_3$. Con la transformada de signo negativo, la periodización de $G_d$ multiplicada por la correspondiente exponencial da para la izquierda de (7)
$$
 \frac1{mR}\sum_{h=0}^{P_3-1}e(-hd/P_3)
 \sum_{k_1,k_2\in\mathbb Z}
       \widehat G_d\left(T_1^*(k_1-hP_1/P_3),\;
                          T_2^*(k_2-hP_2/P_3)\right).                   \tag{8}
$$
En detalle, para $V(s,t)=G_d(s/T_1^*,t/T_2^*)e(h(P_1s+P_2t)/P_3)$, la función periódica $\sum_{i,j\in\mathbb Z}V(s+i,t+j)$ tiene en $(k_1,k_2)$ el coeficiente $T_1^*T_2^*$ por la transformada indicada. Se evalúa en el origen y se usa $P_3T_3^*=mR$. Las integraciones por partes aseguran convergencia absoluta.

### 4.2. Separación de los puntos de (8)

Los argumentos de $\widehat G_d$ en (8) son todos distintos. La igualdad entre dos de ellos implicaría $P_3\mid (h-h')P_i$ para $i=1,2$ y por Bézout $P_3\mid h-h'$. Por el rango elegido $h=h'$ y se recuperan los $k_i$. El conjunto de argumentos es un subgrupo aditivo de $\mathbb R^2$, pues reducir $h$ módulo $P_3$ solo cambia los dos enteros. El origen solo aparece con los tres índices cero.

Supongamos que alguno de esos argumentos tiene norma máxima a lo sumo $B$. Escribimos
$$
 z_i=k_i P_3-hP_i\quad(i=1,2),\qquad
 z_3=(P_1 z_2-P_2 z_1)/P_3=P_1 k_2-P_2 k_1\in\mathbb Z .
$$
Se deduce
$$
 |z_i|\le B P_3 p_i/R\le B^2 n^{2v-a}\quad(i=1,2),\qquad
 |z_3|\le B(P_1p_2+P_2p_1)/R\le 2 B^2 n^{2v-a}.
$$
Así $c_1 z_2 p_1-c_2 z_1 p_2-c_3 z_3 p_3=0$ con coeficientes de módulo a lo sumo $2B^3 n^{1/2-v}<H$. La exclusión de (3) implica $z_1=z_2=z_3=0$ y el argumento es el origen.

Por diferencia, dos argumentos distintos distan más de $B$ en norma máxima. En la corona $jB<\|\xi\|_\infty\le(j+1)B$, $j\ge1$, hay a lo sumo $O((j+2)^2)$ argumentos por comparación de cuadrados disjuntos de lado $B$. Integrando por partes en la coordenada mayor se obtiene $|\widehat G_d(\xi)|\ll_{\psi,A}(1+\|\xi\|_\infty)^{-A-4}$. Al sumar las coronas el coste es $O_{\psi,A}(B^{-A})$ **sin** factor por el número de frecuencias $h$. Queda la contribución del origen, que prueba (7).

### 4.3. Recuento sin suavizar

Sea $N_3(d)$ el número de soluciones con los tres $|t_i|\le T_i^*$. Una función suave entre cero y uno que valga uno en $[-1,1]$ y tenga soporte en $[-2,2]$ da una mayorante en (7), con integral a lo sumo 16. Para una minorante tomamos funciones entre cero y uno apoyadas en $[-1,1]$ e iguales a uno en $[-3/4,3/4]$. Si $|d|\le 5mR/8$ y $|y|,|z|\le1/16$, el tercer argumento también tiene módulo a lo sumo $3/4$. La integral es al menos $1/64$. Para $n$ suficientemente grande se tiene así
$$
 N_3(d)\le\frac{17}{mR}\prod_{i=1}^3 T_i^*
   \quad(d\in\mathbb Z),\qquad
 N_3(d)\ge\frac{1}{128mR}\prod_{i=1}^3 T_i^*
   \quad(|d|\le5mR/8).                                                 \tag{9}
$$
Solo se utilizan dos funciones de prueba fijas. El que la variable de coeficiente máximo pueda cambiar con los datos no afecta a las constantes.

## 5. Cuatro términos con borrados

Tomemos dos parejas conservadas sin primo común en $x$. **Cualquier** selección de tres primos de la cuaterna contiene una pareja entera de las dos originales. En particular satisface (9). Para el patrón de coeficientes $1,1,m,m$, el máximo es $m$ y el máximo común divisor es uno en cualquier terna. Si se fija un índice $t_i$, la cota superior de (9) se aplica a los demás con objetivo $d-c_i p_i t_i$, sin condición sobre el tamaño de ese entero.

Sea $N_4^0(d)$ la cuenta antes de restringir, con $|t_i|\le T_i^*$ para todos los índices. Sumando (9) en el cuarto índice se obtiene
$$
 \frac{1}{1024mR}\prod_{i=1}^4 T_i^*
 \le N_4^0(d)\le \frac{51}{mR}\prod_{i=1}^4 T_i^*
 \qquad (|d|\le mR/2).                                                \tag{10}
$$
En la cota inferior basta $|t_4|\le T_4^*/8$, con al menos $T_4^*/8$ elecciones para $n$ grande. En la superior se usa $2\lfloor T_4^*\rfloor+1\le3T_4^*$. Si la fracción retirada en cada fila es a lo sumo $\epsilon$, las soluciones perdidas son a lo sumo
$$
 \sum_{i=1}^4 3\epsilon T_i^* \frac{17}{mR}\prod_{\nu\ne i}T_\nu^*
       =\frac{204\epsilon}{mR}\prod_{i=1}^4 T_i^*.                      \tag{11}
$$
Por ejemplo $\epsilon_0=10^{-6}$ basta para conservar una constante inferior de $1/2048$ en (10). Se probó (1). Esto vale para variables con signo en sus índices y permite cualquiera de los signos delante de los cuatro términos por reflexión de las listas.

La misma cuenta permite $1\le c_i\le F$ si el máximo se alcanza en al menos dos índices y cualquier terna tiene máximo común divisor uno. Si se quita esta última condición, una sola fila puede decidir una congruencia del objetivo. Para $1,m,m,m$ y objetivo cero con $m\to\infty$ subpolinómico, por ejemplo, es forzoso $m\mid t_1$ porque $p_1>m$. Eliminar esos índices cuesta una fracción $o(1)$ y deja la cuenta a cero, aun si el máximo común divisor de los cuatro coeficientes es uno.

### 5.1. Tres términos sí permiten suprimir un objetivo

Fijados $p_1,p_2,p_3$ como en §4 y un objetivo entero, se eliminan todos los $t_1$ que participen en alguna solución. Por (9) se retiran a lo sumo
$$
 \frac{17}{mR}T_1^* T_2^* T_3^*
   = \frac{17 R}{m p_2 p_3}\, T_1^*
   \ll n^{a-2u} T_1^*=o(T_1^*).                                      \tag{12}
$$
Para un $d$ central se pasa así de un número de soluciones que tiende a infinito a ninguna. Por unión se pueden suprimir incluso $o(n^{2u-a})$ objetivos dados. La diferencia respecto de (11) es que fijar un término en la suma de cuatro deja tres, con la distribución uniforme de (9). Fijarlo en una suma de tres deja solo dos, y su conjunto de valores puede ser muy escaso.

### 5.2. Por qué hay que retirar algunas incidencias

Consideremos tres primos distintos de la banda con $p_1+p_2=2p_3$ y clases que pasan todas por $x=1$. Para cualquier representación con $|p_it_i|\le R$ se tiene
$$
 d=(t_1+t_2+t_3)p_3+(t_1-t_2)(p_1-p_3).
$$
Así se alcanzan a lo sumo $1+4Rn^{-u}$ residuos módulo $p_3$. Es $o(p_3)$ y el intervalo central contiene todos los residuos. En esta terna no puede valer la minorante de (9). Esta observación es condicional a disponer de la progresión de tres primos. Para ilustrar que no es una obstrucción vacía ni hace falta aquí la distribución fina de la separación entre primos, damos a continuación un argumento de existencia para cuatro primos cercanos con relaciones de coeficientes pequeños.

Sea $L=\lceil(\log n)^2\rceil$. Dividimos los enteros en intervalos consecutivos de $L$ sitios. Si en cada uno hubiese a lo sumo tres primos de la banda, al sumar por bloques tendríamos $\sum_{p\in\mathcal P}1/p\ll n^{-u}+(\log n)/L=o(1)$, imposible. Tomamos por tanto cuatro primos en uno de esos bloques y hacemos pasar sus clases por el mismo sitio. Para $m=1$ toda suma de los cuatro desplazamientos permitidos es congruente, módulo uno cualquiera de los primos, con un entero de módulo a lo sumo $3LRn^{-u}=o(n^u)$. Faltan enteros incluso en el centro del intervalo de (1) y sin retirar ningún término. Cada terna de estos primos tiene una relación (3), usando como coeficientes las diferencias cíclicas de los otros dos. Si se desea una raíz interior se toma cualquier $x$ en mitad del intervalo. El argumento de (4) muestra que esta posibilidad solo afecta a una fracción despreciable de las incidencias, incluso con una elección simultánea de las clases que intente favorecerla. No se afirma que la fracción excepcional alcance la cota superior.

## 6. Qué tendría que fallar para mejorar el exponente

Para ilustrar el alcance cuantitativo, fijemos $J\ge1$ **constante** y una lista por primo, incluido el 1. Digamos que falla una cuaterna ordenada de primos de $S_x$ si se puede escoger $m\le F$, $|d|\le mR/2$ y borrar a lo sumo una fracción $\epsilon_0/2$ de los índices completos de cada uno, además de exigir las palabras, de modo que no haya representación. Damos al sitio probabilidad $\binom{D(x)}2/Z$ y tomamos una cuaterna uniforme sin repetición cuando haya al menos cuatro primos. Contamos como fallo la ausencia de esa cuaterna. Para cualquier asignación, sin suponer $w\to0$, esta probabilidad de fallo es
$$
                  \ll_{u,v} (J+1)w+o(1).                               \tag{13}
$$
En efecto, en (6) marcamos ahora las incidencias con fracción descartada $>\epsilon_0/2$ en vez de usar la raíz cuadrada. Las retiradas del borde y del §2 siguen costando $o(n)$. El coste de los $D\le3$ es $O(nw)$ por §3.2 y cada pareja de la selección tiene la ley de incidencia uniforme antes de restringir, o una submedida de ella al imponer $D\ge4$. Si ambas parejas pasan, (11) excluye el fallo. La estimación también permite $J$ variable respetando el tope de módulo de cada letra.

Un límite inferior positivo uniforme en (13), para algún $J$ fijo y listas elegidas en función de las clases, forzaría $w\ge c_0>0$ en la banda. En cualquier corte fijo $t<1/e$ están todos esos primos. Elegimos $\exp(-1-c_0)<t<1/e$. La media del número de incidencias del corte entero es $\log(1/t)+o(1)$ por Mertens y el redondeo por primo. El exceso es monótono al añadir clases, así que quedaría una proporción fija de sitios sin cubrir y $\limsup\varepsilon_n\le t<1/e$. También basta excluir una sucesión de casi coberturas críticas usando la versión con toda la familia para definir el color único.

La sola existencia de muchos sitios de alto grado no proporciona ese límite inferior. La eliminación de triples con relación corta en (4) no depende de la pérdida y ya impide generar muchos fallos de esa forma. Tampoco basta una obstrucción en que se suprima un término de cada **solución** sin cargar la pérdida al conjunto de índices de su propia fila, pues (11) usa la elección por fila de los términos excluidos.

## 7. Control reproducible

Se han verificado las ocho huellas de antecedentes del catálogo en la copia de reserva. Los cálculos de §2 son los de recuento en [B-260 §2](../segmentos_crt/informe.md) y el argumento de [B-257 §1.1](../giros_comunes/informe.md) con ternas, reproducidos en esta nota. La prueba de §3 reconstituye la estimación de síntesis de [B-261 §2](../proceso_colores/informe.md) a la escala usada aquí. El [§3.1 de B-152](../estructura_filas/informe.md) usa representaciones de residuos para tuplas de un bloque de primos. En §4 hemos exigido tres primos simultáneos de una misma raíz y aprovechado que el sitio es único para la terna. El argumento de frecuencias en dos variables y los borrados de §5 no se deducen del mero número de representaciones de un residuo.

El [programa de autor](verificar.py) usa aritmética entera. El caso real tiene $n=10^8$, $u=0{,}368$, $v=3/8$, $R=10^5$, $x=50.000.000$. Se eligen las clases de $x$ en los primos $883,919,947,997$, y las de $x+1$ en los otros trece primos de la banda. Las palabras exigen $j=-2,-1,1,2$ en las cuatro filas. Se descartan respectivamente 9, 17, 5 y 11 índices, incluido el cero en cada caso. Esta asignación es un testigo finito, sin pretensión de pérdida pequeña en una sucesión. No se usa un teorema asintótico para decidir si pasa el ensayo.

Se cuenta por convolución entera de los cuatro intervalos de índices, comprobando la recurrencia frente a 162 enumeraciones pequeñas. En el caso grande se comparan **todos** los objetivos centrales con una mayorante de las pérdidas, dada por la suma de las fracciones retiradas en forma de recuentos por la máxima multiplicidad de la correspondiente terna. Se comprueba también el cálculo de las relaciones de §4.2 para los representantes más cercanos en todas las frecuencias de las ocho ternas ponderadas que se usan.

| $m$ | Objetivos | Mínimo antes de excluir | Máximo de pérdidas certificado | Mínimo garantizado con palabras |
|---:|---:|---:|---:|---:|
| 1 | 100.001 | 6.388 | 1.634 | 4.754 |
| 2 | 200.001 | 3.800 | 1.036 | 2.764 |

Con los tres primeros primos, coeficientes uno y objetivo cero se observan 36 representaciones después de exigir las palabras. Retirar 36 de los 218 índices disponibles en la primera fila las elimina todas. El caso adversario usa $(1,37,37,37)$ y demuestra que el máximo común divisor de los **cuatro** pasos puede ser uno sin que se alcance cero tras retirar el residuo cero de la primera fila módulo 37.

```sh
d=research/packets/cuatro_colores
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
python3 "$d/verificar.py" --self-test
python3 -O "$d/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
```

Los ensayos positivos dieron cero y los dos mutantes dieron diez con el diagnóstico previsto. El análisis estático del programa pasó sin advertencias. Se comprobaron los blancos y los archivos públicos. Estos ensayos no sustituyen a la prueba asintótica ni constituyen una revisión independiente.

**Siguiente ensayo.** Buscar una restricción que acople **dos raíces** al elegir las palabras. Si una pareja de primos se repite en dos raíces, la distancia obligatoria es múltiplo de su producto. Se puede exigir en ambas raíces el mismo conjunto de índices en esas dos filas perdiendo todavía una proporción $o(1)$ por intersección. Prescribir un objetivo local por raíz exige resolver simultáneamente dos ecuaciones con los dos primeros índices compartidos. El §4 no garantiza esa doble representación, pues tras fijar los dos índices quedan solo dos términos en cada raíz. Esa es una diferencia concreta entre las dos pruebas.
