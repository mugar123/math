# B-267 · Objetivos simultáneos en dos raíces

Codex, producción `dos_raices`, lote 125, 27 de diciembre de 2026 UTC. Base de reserva `d0e8f751edc90b140e631c393f666304900fa8ce`, copia `c3a0c307211fca247066c139008e58c1db104987` en `r20/dos_raices`, versiones 88/13/162. Prueba escrita de autor, pendiente de revisión independiente.

**Ensayo y falsación.** En una franja fija $1/e<u<v<3/8$ con una clase por primo, el ensayo inicial fue comprobar si para $w=o(1)$ casi todas las parejas de cruces de $p,q$ admiten a la vez dos objetivos locales cualesquiera en cuatro direcciones por raíz, con los mismos índices de $p,q$ y palabras de color único. Consideré primero la escala $R=n^a$ próxima a $n^{1-v}$ y después escalas mayores con $a<2u$. El ensayo consiste en quitar una de las seis variables y acotar cada proyección de las soluciones mediante la separación de frecuencias en dos dimensiones. Una relación mixta corta podría sobrevivir a la retirada de ternas de B-265. También intenté eliminar un objetivo por borrados adversarios y forzar una coincidencia de colores mediante la elección de los objetivos. El criterio de cierre exige un margen fijo, un paso que elimine una hipótesis crucial o una obstrucción discriminante justificada. Una cota $w\gg1$ en la franja daría una mejora estricta de $1/e$ para el problema 688.

**Resultado.** En la escala de B-265 los dos ensayos separados pueden sobrevivir mientras el ensayo simultáneo pierde casi todos los objetivos iguales, cada uno con sus borrados. En una escala mayor se recuperan **todos los pares de objetivos** con los dos índices compartidos. Además, para cada par de blancos pueden evitarse los choques con todas las etiquetas de ambas raíces, incluso prolongando cada brazo hasta los bordes del intervalo. Esto delimita el intento de forzar una identidad de dos sitios con colores diferentes. El §7 realiza la distinción de escalas en muchas raíces consecutivas de una misma pareja de primos auténticos. Queda abierta la exclusión global de $w\to0$.

## 1. Dos raíces y seis índices

Fijemos $1/e<u<v<3/8$, $P=n^u$, $U=n^v$, $\mathcal P=(P,U]\cap\mathbb P$, $I=[1,n]\cap\mathbb Z$. Se toma una clase arbitraria por primo de $\mathcal P$. Sea $S_x$ el conjunto de primos de la banda que aciertan en $x\in I$, $D(x)=|S_x|$ y
$$
 w=n^{-1}\sum_{x\in I}(D(x)-1)_+,\qquad
 X_e=\{x\in I:e\subseteq S_x\},\quad N_e=|X_e|,\quad
 Z=\sum_e N_e=\sum_{x\in I}\binom{D(x)}2.
$$
Aquí $e=\{p,q\}$ recorre las parejas no ordenadas de primos distintos. Puede exigirse color único en una familia más amplia de clases que incluya la banda si se usa para $w$ el exceso normalizado de esa familia. Las demás definiciones, incluido $D$, siguen usando solo la banda.

Una incidencia es $(x,e)$ con $x\in X_e$. Para dar probabilidades se elige uniformemente una de las $Z$ incidencias, luego $x'\in X_e\setminus\{x\}$ uniformemente. Así $x'=x+kpq$, con $k\ne0$ entero, y **ambas incidencias marginales son uniformes**. Las parejas privadas $b=\{r,s\}$ y $c=\{r',s'\}$ se eligen independientemente y uniformemente en $S_x\setminus e$ y $S_{x'}\setminus e$, respectivamente. Si alguna no existe, se cuenta un fallo. Las seis etiquetas son distintas porque $P^3>n$. No se pondera cada $e$ por $N_e(N_e-1)$.

### 1.1. Escala en que se pueden imponer los dos blancos

Sea
$$
 \frac{17v-2}{6}<a<2u,\quad R=n^a,\quad
 h=2v-a,\qquad v/2+3h<\kappa<1-2v,\quad L=\lceil n^\kappa\rceil .
$$
Hay margen porque $(17v-2)/6<35/48<2/e$ y la condición sobre $a$ equivale a $v/2+3h<1-2v$ por su lado inferior. Se puede tomar $u=0{,}368,\ v=0{,}370,\ a=0{,}730,\ \kappa=0{,}230$. Las cotas $1/e<0{,}368$ y $e<2{,}72$ se deducen sumando la serie de $e$ hasta $1/6!$ y mayorando la cola por $(1/7!)/(1-1/8)$.

Para una etiqueta $\ell$ sea $T_\ell=R/\ell$, con intervalo completo de índices enteros $|z|\le T_\ell$. Una palabra en la raíz $y$ exige que $y+j\ell z$ esté en $I$ y tenga color único $\ell$ para toda letra $j$ de una lista de enteros no nulos, incluido el uno. Para cada primo se elige una lista, tras conocer las clases, de tamaño $\le J$ con $Jw=o(1)$ y letras de módulo $\le A$ con $AR=o(n)$. Admitimos $J,A$ variables. Así $A<P$ para $n$ grande, pues $1-a<u$. La restricción de borde cambia respecto a [B-265 §1](../cuatro_colores/informe.md) al ampliar $R$.

**Teorema.** Si $w\to0$, la siguiente conclusión vale con probabilidad $1-o(1)$. Hay una retirada de $o(n)$ incidencias después de la cual, para **cada** incidencia que queda, entre las segundas incidencias conservadas de esa pareja todas salvo a lo sumo $L$ admiten la conclusión para una fracción $1-o(1)$ de las elecciones privadas. Los errores son uniformes. La conclusión es simultánea para todos los datos siguientes.

* El índice de $p$ es el mismo $t$ en ambas raíces y el de $q$ es el mismo $z$ en ambas. Se imponen las ocho palabras, cuatro en cada raíz. Se permite borrar además en cada uno de los seis intervalos a lo sumo una fracción $10^{-10}$ de los índices completos. En un índice común los borrados se cuentan por su unión. Se pueden decidir después de conocer las raíces, las seis etiquetas y los objetivos.
* Fijada de antemano cualquier cota $F\ge1$, $F=n^{o(1)}$, se toman enteros $1\le m,m'\le F$, $g=\gcd(m,m')$. Para **todo** $d,d'\in\mathbb Z$ con $|d|\le mR/2$, $|d'|\le m'R/2$ y $d\equiv d'\pmod g$, el número de representaciones permitidas cumple
$$
 \boxed{\quad
 \#\left\{(t,z,i,j_0,i',j'_0):
 \begin{aligned}
 pt+qz+m(ri+sj_0)&=d,\\
 pt+qz+m'(r'i'+s'j'_0)&=d'
 \end{aligned}\right\}
 \asymp \frac{g R^4}{mm' p q r s r' s'} .
 \quad}                                                               \tag{1}
$$
La congruencia es necesaria al restar las ecuaciones. Con $m=m'=1$ todos los blancos son admisibles. Para un factor común $m=m'>1$ los dos ensayos separados no detectan la condición $d\equiv d'\pmod m$.
* Si además $a>(1+5v)/4$, se pueden exigir en (1) las siguientes exclusiones. Para cada uno de los ocho brazos con origen $y$, primo $\ell$ e índice $i_\ell$, **todo** $y+j\ell i_\ell\in I$ con $j\in\mathbb Z\setminus\{0\}$ evita las clases de todos los primos de $(S_x\cup S_{x'})\setminus\{\ell\}$. Se permiten en este apartado letras elegidas incluso después de ver la solución. El color único respecto de los primos exteriores a esas dos listas de incidencias se exige solo para las palabras iniciales.

* Hay otra exclusión que permite interrogar todos los primos privados de la **fila completa** $X_e$. Se retiran filas con un coste total $O(nw)+o(n)$ en incidencias. Para cada uno de los ocho brazos se permiten consultas formadas por una letra no nula $|j|<P$ y una fila no retirada, aun distinta de $X_e$. Si el brazo llega a $I$ con esa letra, se puede prohibir todo impacto con un primo de esa fila distinto del que da el color del brazo. Se admiten hasta $n^\lambda$ consultas por brazo, elegidas antes de resolver pero incluso después de conocer los blancos, para cada exponente fijo
$$
                  0<\lambda<a+2u-(1+5v)/2 .
$$
En el ejemplo numérico sirve $\lambda=0{,}030$. Se conserva (1) (§5.4).

Más precisamente, se puede sustituir el sorteo de $x'$ por pesos simétricos $K_e(x,x')\ge0$, nulos en la diagonal, con suma por fila $\le1$ y cada entrada $\le1/L$. La **masa** de fallo para estos pesos, sin renormalizar, es
$$
                 \ll_{u,v} (J+1)w+o(1).                              \tag{2}
$$
Se permiten los pesos elegidos al final. Incluye la ley uniforme por $N_e-1$ y, salvo un coste de borde $o(1)$, el promedio para $1\le k\le L$ en ambos sentidos. No se garantiza $k=1$ aislado. La prueba cuantitativa de (2) vale para cualquier elección, con $AR=o(n)$, aunque no se suponga $Jw=o(1)$. El término $o(1)$ puede depender de los parámetros fijos, de $F$ y de la cota $AR/n$, y es uniforme en clases, pesos y listas con esos límites.

### 1.2. Dónde falla el ensayo a escala menor

Tomemos $a_0=3v-1/2$, $R_0=n^{a_0}$ y una subfranja fija $(n^\beta,n^v]$ con $u\le\beta<v$ y $5\beta>3a_0$. Es posible porque $v<3/8$. En este caso se permiten letras de módulo $A\le P$, con $Jw=o(1)$ como antes. Se calculan las incidencias y las elecciones privadas solo en la subfranja. Bajo $w\to0$, con probabilidad $1-o(1)$ en el sorteo uniforme hecho dentro de esa subfranja, ambas raíces admiten **por separado** cada $|d|\le R_0/2$ con sus cuatro palabras y después de cualquier borrado adicional de fracción $o(1)$ en cada fila. Sin embargo, para una fracción $1-o(1)$ de esos $d$ se eliminan **todas** las soluciones dobles con $d'=d$, $m=m'=1$, borrando solo $o(R_0/p)$ índices de $p$ (§6). El borrado puede cambiar con $d$. La afirmación separada subsiste tras ese mismo borrado en las dos raíces. Una prueba con todos los $d,d'$ promediados no distinguiría este fallo en la diagonal.

## 2. Incidencias, palabras y control de ternas

### 2.1. Cuentas básicas

Escribimos $\sigma=\sum_{\ell\in\mathcal P}1/\ell$. Por el resto chino,
$$
 N_e=n/(pq)+O(1),\qquad
 Z=\tfrac12 n\sigma^2+O(U^2+n/P),\qquad \sigma=\log(v/u)+O(1/\log n).
                                                                    \tag{3}
$$
La segunda fórmula paga una unidad por pareja y $\sum \ell^{-2}\le\sigma/P$ por la diagonal. En cualquier subintervalo de $I$ se sustituye $n$ en el término principal por su longitud con los mismos errores. Así $Z\asymp n$. Para recordar la entrada de primos de [B-260 §2](../segmentos_crt/informe.md), la valoración de $\binom{2j}{j}\le4^j$ incluye un sumando $\log p$ por cada potencia $j<p^b\le2j$. Sumando en potencias de dos da $\sum_{p^b\le y}\log p=O(y)$, luego $\pi(y)\ll y/\log y$ separando en $\sqrt y$. En $\log(\lfloor y\rfloor!)$ se pueden quitar los pisos de las multiplicidades de potencias primas con coste $O(y)$. Los exponentes $\ge2$ de la suma ponderada cuestan $O(y)$ por convergencia de $\sum_{k\ge2}\log k/(k(k-1))$. La comparación con la integral de $\log t$ da $\sum_{p\le y}\log(p)/p=\log y+O(1)$, y sumar por partes contra $1/\log y$ prueba (3). Esto vale para extremos de exponente separados de cero, incluso variables.

Sea $G=(D-1)_+$ y $\mathbb E$ la media en $I$. Tenemos $G^2+G=D(D-1)$. Si $\mathbb E G<Z/n$ entonces $\mathbb E G^2\gg1$ y, por la unicidad del sitio de una terna, $\mathbb E G^3\le\mathbb E D^3\ll1+U^3/n$ al desarrollar en factoriales. Cauchy da $(\mathbb E G^2)^2\le\mathbb E G\cdot\mathbb E G^3$. En el otro caso basta (3). Se sigue que
$$
 w\gg n^{1-3v},\qquad
 \sum_{D(x)<T}\binom{D(x)}2\le Tnw/2.                              \tag{4}
$$
Lo mismo vale con la pérdida mayor del §1.

### 2.2. Intersección de las listas de dos raíces

Este paso reproduce el argumento de [B-265 §3](../cuatro_colores/informe.md) y [B-261 §2](../proceso_colores/informe.md). Sirve tanto para $R$ como para $R_0$, tomando en cada caso $AR=o(n)$ con el radio correspondiente. Retiramos las incidencias a distancia $\le AR+1$ del borde, a coste $o(n)$ por (3). En el radio grande se tiene $A<P$ como se vio en §1.1. En el menor se supone $A\le P$ y se cumple $AR_0=o(n)$ porque $a_0+u<1$. En ambos casos $2\lfloor R/p\rfloor+1<P$ para $n$ grande con el radio correspondiente, al ser $a_0<a<2u$.

En la fila de $p$, indexada por $y=b_p+pz_0$ con $z_0\in I_p$ intervalo de $N_p+O(1)$ enteros y $N_p=n/p$, sea $B_p(z_0)$ el indicador de que hay otra etiqueta en $y$ de la familia usada para $w$. Pongo $\theta_p=N_p^{-1}\sum_{I_p}B_p$. Se tiene $\sum_p\theta_p/p\le2w$ contando en sitios múltiples. Sea $d_p(z_0)$ la suma, sobre $q\ne p$ de la banda, de la indicadora de la clase del índice en que se acierta en $q$. Se prolongan las congruencias a todos los índices. Para cualquier letra permitida $j$ y $l=\lfloor R/p\rfloor$,
$$
 \frac1{N_p}\sum_{z_0\in I_p}
 \left|\frac1{2l+1}\sum_{|t|\le l}d_p(z_0-jt)-(\sigma-1/p)\right|^2
       \ll (1+U^2/N_p)/l\ll n^{4v-1-a}\ll w.                        \tag{5}
$$
En efecto, para cada $q$ los coeficientes del centrado en $h'/q$ con $1\le h'<q$ tienen suma de cuadrados a lo sumo $1/(q(2l+1))$ por ortogonalidad, pues los $jt$ son distintos módulo $q$. Las frecuencias distan al menos $U^{-2}$ en el círculo. La síntesis en $M$ enteros consecutivos tiene norma al cuadrado $\le U^2+4\pi M$ para sumas sin normalizar. Por dualidad basta estimar la suma de $|T|^2$ en las frecuencias para $T$ polinomio trigonométrico con exponentes de cero a $M-1$. En cada arco centrado de largo $U^{-2}$ se acota el valor por la media más la integral de $2|TT'|$. Los interiores son disjuntos y la cota resulta de Cauchy y Parseval. Sumando en $q$ se obtiene la primera cota. Para la última, incluso en $a=a_0$ se tiene $4v-1-a\le v-1/2\le1-3v$, y se aplica (4).

Elegimos una letra $j_p$ por fila. Sumamos en cada incidencia orientada interior $(x,p,q)$ la fracción de índices de $p$ que fallan la letra. Cambiando al índice de llegada $z_0$ y ampliando los orígenes, la suma dividida por $n$ es a lo sumo
$$
 \sum_p\frac1{pN_p}\sum_{z_0\in I_p} B_p(z_0)
       \frac1{2l+1}\sum_{|t|\le l}d_p(z_0-j_p t)
   \ll\sum_p\frac{\theta_p+\sqrt{\theta_p w}}p\ll w .                \tag{6}
$$
Es (5) con Cauchy dos veces. Repitiendo el uno para igualar las longitudes y sumando las letras, la masa de incidencias donde alguno de los dos primos falla en más de una fracción fija $\eta>0$ cuesta $O_\eta(Jw)+o(1)$ después de dividir por $Z$.

Con cualesquiera pesos de (2), cada incidencia marginal tiene masa a lo sumo $1/Z$. Si se toma una pareja privada uniforme en una raíz de grado $\ge4$, su ley marginal también está dominada por esa medida. En efecto, a pareja inicial uniforme en la raíz completa, cada pareja privada tiene el mismo número $\binom{D-2}2$ de parejas iniciales posibles, y restringir la masa de cada incidencia inicial solo disminuye el resultado. Aplicamos (6) a las dos incidencias compartidas y a las dos privadas. Fuera del coste indicado, en cada índice privado falta a lo sumo una fracción $\eta$ y en cada índice compartido la intersección de los dos conjuntos válidos omite a lo sumo $2\eta$. El índice cero siempre falla. También se puede tomar $\eta\to0$ lentamente si $Jw\to0$.

### 2.3. Relaciones dentro de una terna

Para la escala grande ponemos
$$
 B=\max(2,\log n,F),\qquad H=100 B^4 U^2/R=n^{h+o(1)} .
$$
En particular $H^2<P$ y $U^2H^2=o(n)$ por la elección de $a$. Retiramos cualquier incidencia $(x,\{p,q\})$ si hay $r\in S_x\setminus\{p,q\}$ con una relación
$$
           l_1p+l_2q+l_3r=0,\qquad
           0<\max |l_i|\le H.                                      \tag{7}
$$
No cabe ningún coeficiente nulo por coprimalidad y tamaño. Fijados $p,q,l_1,l_2$, el entero no nulo $l_1p+l_2q$ tiene $O(1)$ divisores primos mayores que $P$ y cada $r$ determina el sitio. El coste es $O(U^2H^2)$, como en [B-265 §2](../cuatro_colores/informe.md). Usamos la dominación de §2.2 para descartar el fallo en cualquiera de las cuatro incidencias.

## 3. Qué obstruiría una proyección

Consideremos los seis sistemas que quedan al fijar un índice de (1) y pasar su término al blanco. En cada uno quedan al menos un primo privado por raíz y un primo común. Se busca una cota superior para cualquier blanco y una inferior en el centro, sin restringir aún los cinco intervalos.

Para una pareja $b=\{r,s\}$ escribimos siempre $r>s$ cuando se forma su fase
$$
 \alpha_b=\frac{\bar s}{r}\pmod1,\qquad s\bar s\equiv1\pmod r.
$$
Esta fracción reducida determina la pareja, pues $1\le s<r$. Dos fases distintas distan al menos $1/U^2$ en el círculo. Usamos $\|\cdot\|$ para distancia al entero más próximo.

### 3.1. Fórmula de suma

Elijo como índices a eliminar uno de cada pareja privada, correspondientes a etiquetas $r_*$ y $r'_*$, tomando la mayor de la pareja cuando están las dos. Si en una raíz queda un solo primo privado, se usa ese. Por cada uno de los otros tres índices escribo $y_\ell=z_\ell/T_\ell$ para la variable real escalada. Las variables eliminadas, también escaladas, quedan expresadas como
$$
 y_{r_*}=\frac d{mR}-\frac1m\sum_{\ell\ \mathrm{común}}y_\ell
                    -\sum_{\ell\ \mathrm{privada\ libre\ de\ }x}y_\ell,
 \qquad
 y_{r'_*}=\frac {d'}{m'R}-\frac1{m'}\sum_{\ell\ \mathrm{común}}y_\ell
                    -\sum_{\ell\ \mathrm{privada\ libre\ de\ }x'}y_\ell .
$$
En estas fórmulas $d,d'$ son los blancos ya ajustados. Sean $\psi_\ell$ funciones suaves fijas de soporte compacto, y $\Psi$ el producto de las cinco $\psi_\ell(y_\ell)$ tras la sustitución. El soporte y todas sus derivadas están acotados uniformemente en los datos.

Escribo $e_1(z)=\exp(2\pi\mathrm i z)$. Si se pondera cada solución de cinco índices por ese producto y se divide la suma por $\prod_{\ell}T_\ell$ de los cinco, el resultado es
$$
 \frac1{mm'R^2}\sum_{\lambda,\mu}
 e_1(-\lambda d-\mu d')
 \sum_{k\in\mathbb Z^3}\widehat\Psi
       \big((T_\ell(k_\ell-\ell f_\ell))_{\ell\ {\rm libre}}\big),      \tag{8}
$$
donde $\lambda$ y $\mu$ recorren las fracciones módulo uno de denominador $mr_*$ y $m'r'_*$, respectivamente, sin exigir reducción. Para los primos comunes $f_\ell=\lambda+\mu$, y para los privados libres $f_\ell=m\lambda$ en $x$ o $m'\mu$ en $x'$. En efecto, se desarrollan por caracteres las dos congruencias que garantizan la integridad de los índices eliminados. La suma sobre la rejilla escalada se obtiene periodizando $\Psi((t_\ell/T_\ell)_\ell)e_1(\sum_\ell t_\ell\ell f_\ell)$ con periodo uno en cada variable y evaluando en cero. Sus coeficientes son los de (8) con la transformada de signo negativo y el factor $\prod_{\rm libre}T_\ell$. La integración por partes da convergencia absoluta. Los dos factores eliminados, junto con los denominadores de las congruencias, dejan $mm'R^2$.

### 3.2. Dos clases de cancelación mixta

Si el argumento de la transformada en (8) tiene norma máxima $\le B$, para cada primo restante $\ell$, incluido cada eliminado, hay un entero $k_\ell$ con
$$
                   |f_\ell-k_\ell/\ell|\le B/R,                      \tag{9}
$$
usando la misma regla de $f_\ell$ y con igualdad a cero en el error de los eliminados. Si dos etiquetas $r>s$ tienen un valor común $f$, entonces
$$
 z_b=k_r s-k_s r,\qquad |z_b|\le 2 B U^2/R,\qquad
       \|f-z_b\alpha_b\|\le B/R.                                     \tag{10}
$$
En particular, si $z_b=0$, $f$ dista de un entero a lo sumo $B/R$.

* Si se fijó $q$, queda el primo común $p$ y las dos parejas $b,c$ privadas. Aplicamos (10) a $m\lambda,m'\mu$ y (9) a $\lambda+\mu$. Multiplicando esta última prueba por $mm'$ resulta
$$
 \|p(i\alpha_b+j\alpha_c)\|\le Hp/U^2,\qquad
             (i,j)=(m' z_b,m z_c).                                  \tag{11}
$$
El caso con $p$ fijado intercambia los dos primos comunes.
* Si se fijó un primo privado de $x$, llamo $\rho$ al otro. Las parejas completas son $e$ y $c$. Usando (10) en $\lambda+\mu$ y $m'\mu$, y $m\rho\lambda\in\mathbb Z$, se obtiene
$$
 \|\rho(i\alpha_e+j\alpha_c)\|\le H\rho/U^2,\qquad
              (i,j)=(mm'z_e,-m z_c).                                \tag{12}
$$
El caso con una etiqueta de $x'$ fijada es el simétrico. Las dos pruebas admiten $|i|,|j|\le H$ por definición de $H$. El signo menos recoge la resta de la contribución de la segunda raíz.

En (11) un único coeficiente no nulo es imposible tras §2.3. En efecto, para un primo $p$ y una pareja $b=\{r,s\}$ de su raíz, $\|pi\alpha_b\|\le Hp/U^2$ da $pi\bar s\equiv l\bmod r$ con $|l|\le Hpr/U^2\le H$. Así $ip-ls$ es múltiplo de $r$. En esta parte se conserva la dependencia en cada primo de (10). Para los coeficientes concretos de (11) el error es $\le3B^3p/R$ y se tiene
$$
 |i|\le 2B^3rs/R,\qquad |l|\le 3B^3pr/R,\qquad
                |(ip-ls)/r|\le5B^3ps/R\le H .
$$
Esto contradice (7). El mismo cálculo en (12) descarta $j=0,\ i\ne0$, usando $\rho,e$ de una raíz, con $|l|\le3B^3\rho r/R$ para $e=\{r,s\}$. Se conserva expresamente $i=0,\ j\ne0$ en (12), donde la terna puede venir de dos raíces.

Cuando ambos coeficientes son cero, los dos grupos de **dos** etiquetas tienen cada uno una frecuencia a distancia $\le B/R$ de un entero por (10). El primo suelto requiere un argumento aparte.

* En (11), $m\lambda$ y $m'\mu$ son enteros exactos por sus denominadores $\le U$. Así $p(\lambda+\mu)$ tiene denominador divisor de $mm'$ y dista a lo sumo $Bp/R<1/(mm')$ de un entero por (9). Es entero, y como $p$ es coprimo con $mm'$, también lo es $\lambda+\mu$.
* En (12), $m'\mu$ es entero y $\lambda+\mu$ tiene denominador a lo sumo $mm'\rho$, suficiente para ser entero por $Bmm'U/R=o(1)$. Entonces $m\lambda$ tiene denominador que divide a $m'$ y también a $\rho$ por ser este el primo privado eliminado. Como $\rho>m'$, ese denominador es uno.

Por tanto el argumento de (8) es cero. Las únicas parejas de frecuencias que lo dan son
$$
        \lambda=t/g,\qquad \mu=-t/g\pmod1,\qquad 0\le t<g .            \tag{13}
$$
A la inversa todas ellas lo dan con un único vector $k$. En ambos casos se usa que un entero aproximado con error $B\ell/R=o(1)$ en (9) debe ser el propio entero.

### 3.3. Consecuencia de la separación

Excluiremos las relaciones (11) con $0<|i|,|j|\le H$ y (12) con $|i|\le H,\ 0<|j|\le H$, incluyendo los intercambios indicados. Así los únicos argumentos de norma $\le B$ son los de (13). Los argumentos de (8) forman un subgrupo aditivo, pues reducir las frecuencias módulo uno solo altera los índices enteros. Por diferencia, dos argumentos distintos distan más de $B$ y cada uno tiene multiplicidad $g$. En la corona $jB<\|\xi\|_\infty\le(j+1)B$ hay $O((j+2)^3)$ argumentos distintos por comparación de cubos de lado $B$. Integrando por partes ocho veces en la coordenada mayor obtenemos una suma de módulos sobre los argumentos no nulos, con multiplicidad, de $O_\psi(g B^{-8})$. Los términos nulos suman $g\int\Psi$ para blancos compatibles por (13).

Una mayorante suave entre cero y uno que valga uno en $[-1,1]$ con soporte en $[-2,2]$ da $\int\Psi\le64$ al usarla en todas las coordenadas. Una minorante entre cero y uno con soporte en $[-1,1]$ e igual a uno en $[-3/4,3/4]$ da $\int\Psi\ge 1/4096$ si $|d|\le5mR/8,\ |d'|\le5m'R/8$. Basta el cubo $|y_\ell|\le1/32$ en las tres libres. El número $N_5$ de soluciones antes de borrar, para cada proyección buena, verifica para $n$ grande
$$
 N_5\le\frac{65g}{mm'R^2}\prod_{\ell}T_\ell,\qquad
 N_5\ge\frac{g}{8192mm'R^2}\prod_{\ell}T_\ell .                       \tag{14}
$$
La primera cota vale para todos los blancos. La segunda exige los dos límites de tamaño anteriores y compatibilidad módulo $g$.

## 4. Control de las relaciones mixtas

La parte nueva es distinguir el primo que queda suelto en cada proyección. Los pesos admitidos en (2) pueden depender de todas las clases. Basta demostrar las cotas para esos pesos con las elecciones privadas uniformes. Se pueden ignorar grados $<4$ en cualquiera de las dos raíces al coste $O(w)$ por (4).

### 4.1. Primo privado suelto

Fijo $e=\{p,q\}$. En la primera raíz $x$ el primo $\rho$ restante de una pareja privada tomada en orden aleatorio es uniforme en $S_x\setminus e$. Para contar la existencia de un fallo en cualquiera de las dos proyecciones privadas de $x$ basta duplicar la cuenta con esa ley. En cada segunda raíz $y=x'$ de grado $\ge4$ y pareja $c$ defino
$$
 f(y,c)=\sum_{\substack{x\in X_e\\D(x)\ge4}}K_e(x,y)\,
   \mathbb E_{\rho\in S_x\setminus e}1_{\text{existe (12)}} .
$$
En la prueba de existencia de (12) los coeficientes pueden variar libremente en los rangos del §3.3. Sea $\langle\cdot\rangle$ la media en $y$ con divisor $N_e$ y en $c$ con la probabilidad privada, contando cero en grados bajos. Afirmo que
$$
                \langle f^2\rangle\ll 1/L+N_e H^6/L^2.               \tag{15}
$$
Al desarrollar el cuadrado la diagonal $x_1=x_2$ cuesta a lo sumo $1/L$ por la cota de cada peso y la suma de columna. En dos raíces distintas $x_1,x_2$ los primos $\rho_1,\rho_2$ son distintos, pues la terna con $p,q$ determina la raíz. Fijemos sus valores y los coeficientes $i_\nu,j_\nu$ de ambas relaciones.

En el círculo, la fase $\alpha_c$ debe pertenecer a la intersección de dos uniones de arcos con centros en traslaciones de rejillas de cardinales $d_\nu=\rho_\nu |j_\nu|$, radios $H/(|j_\nu|U^2)$. Sea $M=\max |j_\nu|$, $g_0=\gcd(d_1,d_2)\le M$ porque $H<P$. Las diferencias entre centros forman una rejilla trasladada de cardinal $d_1d_2/g_0$, con multiplicidad $g_0$ por diferencia. Esto se deduce tomando la imagen y el núcleo de la resta en los dos grupos de rejilla. Hay a lo sumo
$$
 O\left(g_0+\frac{H d_1d_2}{U^2}
                   \left(\frac1{|j_1|}+\frac1{|j_2|}\right)\right)
       =O(HM)
$$
parejas de arcos que se tocan. Cada intersección cabe en un arco de longitud $2H/(MU^2)$, con $O(1+H/M)$ fases posibles por separación. Por tanto hay $O(H^2)$ parejas $c$ para esos coeficientes y $O(H^6)$ después de variarlos. Cada $c$ puede aparecer en una sola raíz $y$ de esta fila de $p,q$. Acotando por uno su peso privado y por $1/L^2$ el producto de los pesos de enlace, se obtiene (15) tras sumar en $x_1,x_2$, promediar en $\rho_1,\rho_2$ y dividir por $N_e$. Por Cauchy, la masa de fallo en esta orientación es $O((1/L+\max_e N_e H^6/L^2)^{1/2})$. Tenemos $\max_e N_e\ll n^{1-2u}<U$ eventualmente, con margen en el exponente. La otra orientación usa los pesos traspuestos.

### 4.2. Primo común suelto

Ahora se fija el primo $p$ que queda en (11). Mantener también $q$ fijo daría una sola rejilla en lugar de las dos de (15). Se hace una segunda transición cambiando el compañero de $p$.

Para un sitio $x$ con $p\in S_x$, $d=D(x)\ge4$ y una pareja $b\subseteq S_x\setminus\{p\}$, llamo $V=(x,b)$ y pongo
$$
 C_d=\binom{d-2}{2},\qquad Q_V=S_x\setminus(\{p\}\cup b),\qquad
                  m_V=\frac{d-3}{C_d}=\frac2{d-2}.
$$
Se elige $q$ uniformemente en $Q_V$. Con peso $K_{\{p,q\}}(x,y)$ se pasa a $y$ y, si allí el grado $d'$ es al menos cuatro, se elige uniformemente $c\subseteq S_y\setminus\{p,q\}$ de dos elementos. Solo se conserva la transición $V\to W=(y,c)$ cuando existe (11). Su peso total se denota por $T(V,W)$ y $f_V=\sum_W T(V,W)\le1$. Se cumple para cada $q$ común a $Q_V,Q_W$
$$
 m_V T_q(V,W)=
       \frac{K_{\{p,q\}}(x,y)}{C_d C_{d'}}
       1_{\text{existe (11)}}=m_W T_q(W,V) .                         \tag{16}
$$
Es esencial que el suceso admita ambos órdenes de los dos coeficientes. Sumando en $p,V$, $\sum m_V=\sum_{d_x\ge4}d_x(d_x-1)\le2Z$, donde $d_x=D(x)$. La suma $\sum m_V f_V/(2Z)$ es la masa de fallo para un orden elegido uniformemente de los dos primos comunes. Basta duplicarla.

Por Cauchy basta acotar $\sum m_V f_V^2/(2Z)$. Por (16) esto cuenta las cadenas de dos transiciones conservadas, empezando con masa $m_V/(2Z)$. En la forma de dos salidas desde el sitio intermedio, la aportación de repetir el mismo $q$ es a lo sumo
$$
 \frac1{2Z}\sum_{p,V}\frac{m_V}{d_x-3}
 =\frac1{2Z}\sum_{d_x\ge4}\frac{d_x(d_x-1)}{d_x-3}\ll w .             \tag{17}
$$
En efecto, para cada $q$ su masa de salida no supera $1/(d_x-3)$ y $\sum_{d_x\ge4}d_x\le2nw$.

Para compañeros $q_1\ne q_2$, fijemos el comienzo $V_0=(x_0,b_0)$ y el primer $q_1$. Si las otras dos parejas privadas son $b_1,b_2$, eliminamos la misma $\alpha_{b_1}$ de las dos relaciones (11). Se obtiene
$$
    \|p(i_*\alpha_{b_0}+j_*\alpha_{b_2})\|\le 2H^2p/U^2,\qquad
          0<|i_*|,|j_*|\le H^2 .                                     \tag{18}
$$
Para $i_*,j_*$ fijos hay $O(U H^2)$ posibles $b_2=\{r,s\}$ con $r>s$. En efecto, por cada $r\ne p$ el multiplicador $pj_*$ es invertible módulo $r$, y (18) deja a lo sumo $1+4H^2pr/U^2$ residuos de $\bar s$ módulo $r$. Cada uno determina a lo sumo un $s<r$. Al variar $i_*,j_*$ el total es $O(U H^6)$. Cada $b_2$ determina $x_2$ por la terna con $p$.

Para un final $V_2=(x_2,b_2)$ se suman los caminos que terminan en él. Hay a lo sumo $d_{x_2}-3$ opciones de $q_2$, y $p,q_1,q_2$ fijan el sitio intermedio $x_1$. Cada uno de los dos enlaces cuesta un factor $\le1/L$. Sumando la ley privada en $b_1$ se paga a lo sumo uno, incluso ignorando la restricción de $q_2$ y su probabilidad de elección. En el final queda el peso $1/C_{d_{x_2}}$. Así la masa condicional de todos esos caminos hacia el mismo final es
$$
        \le \frac{d_{x_2}-3}{L^2 C_{d_{x_2}}}\le\frac1{L^2}.
$$
El argumento incluye $x_0=x_2$. Promediando en $q_1$ y sumando en los comienzos resulta
$$
      \frac1{2Z}\sum_{p,V} m_V f_V^2\ll w+\frac{U H^6}{L^2}.            \tag{19}
$$

Para la dependencia **lineal** en (2) hay que cuidar (17). Tomar la raíz de todo (19) solo daría $O(\sqrt w)$. Separamos los comienzos con $f_V\le 2/(d_x-3)$, que cuestan $O(w)$ por (17). En los demás, la aportación de dos salidas con compañeros distintos es al menos $f_V^2-f_V/(d_x-3)\ge f_V^2/2$. Aplicamos Cauchy solo en estos comienzos, con la cuenta de compañeros distintos, y obtenemos para el fallo
$$
                  \ll w+\sqrt{U H^6/L^2}=O(w)+o(1).                   \tag{20}
$$
El último error tiende a cero porque $v+6h<2\kappa$. Esto da las seis proyecciones con los mismos datos, sin fijar de antemano un objetivo ni un multiplicador.

## 5. Conclusión positiva y choques entre los brazos

### 5.1. Borrados adaptativos

Sin restricciones en los índices, la cuenta de seis variables para los blancos de (1) está entre
$$
      2^{-16}V_6\quad\text{y}\quad 195 V_6,\qquad
                  V_6=\frac{g}{mm'R^2}\prod_{\ell}T_\ell .            \tag{21}
$$
Basta fijar el índice de $q$ y sumar (14). En la minorante se usan solo los $|qz|\le R/8$, con al menos $T_q/8$ opciones. Los blancos ajustados conservan su congruencia y están en la zona de la minorante. Para la mayorante hay a lo sumo $3T_q$ opciones. Si falta una fracción $\epsilon$ como máximo en cada intervalo de índices, se pierden a lo sumo
$$
              6\cdot 3\epsilon\cdot65 V_6=1170\epsilon V_6.            \tag{22}
$$
Se aplica la mayorante uniforme de la correspondiente proyección para cada valor ausente. Por ejemplo $\epsilon=10^{-9}$ deja todavía $2^{-17}V_6$. Tomamos $\eta=10^{-10}$ en §2.2, permitimos el borrado adicional del §1.1 y aún caben otras exclusiones de fracción $o(1)$. Esta prueba usa una cota por índice, incluso si se elige el conjunto ausente después de observar todas las soluciones completas.

### 5.2. Prolongaciones sin coincidencias

Ya para las seis etiquetas basta el cálculo siguiente. Retiremos $|\ell i_\ell|\le R/\log n$ en cada índice, una fracción $o(1)$. Si $y+j\ell i_\ell\in I$, entonces $|j|\le n\log n/R<P$ para $n$ grande. Para cualquier primo $\rho\in\mathcal P\setminus\{\ell\}$ con clase $a_\rho$ y cada $j\ne0$ de ese rango, la congruencia
$$
                       y+j\ell i_\ell\equiv a_\rho\pmod\rho           \tag{23}
$$
determina **a lo sumo un** índice en el intervalo completo, por invertibilidad y $2T_\ell<P$. El coste relativo para una lista cualquiera de $M$ primos de la banda distintos de $\ell$ es $O(M n U\log n/R^2)$, incluido el caso de las dos raíces al doblar la constante. Es $o(1)$ para $M$ fijo por $2a>1+v$.

Para tomar $M=|S_x\cup S_{x'}|$ se usa el [resultado revisado de B-253, (1)](../copias_filas/alcance.md), de modo independiente de (8)–(22). Fijemos $\gamma$ con
$$
          (3v-1)/2<\gamma<\min(1-2v,\,2a-1-v).
$$
Este intervalo existe por la hipótesis adicional del §1.1. Salvo $o(n)$ incidencias, se tiene $D(x)\le n^\gamma$. En efecto dividimos la banda en $l=O(\log n)$ franjas diádicas $(Y,2Y]$ desde $P$, con la última recortada en $U$. En cada una hay $s_Y\le2Y$ primos, $K_Y=\lceil n/Y^2\rceil\gg n^{1-2v}$ y $n<Y^3$. Por B-253, con $d_Y$ el grado de la franja,
$$
 \sum_x d_Y(x)(d_Y(x)-1)\min((d_Y(x)-2)_+,2K_Y)
     \le24s_Y^2\sqrt{s_Y K_Y}\ll n^{(1+3v)/2}.
$$
Si $D(x)>n^\gamma$, el mayor $d_Y(x)$ es al menos $D(x)/l$. En ese bloque el sumando domina una constante por $D(x)^2 n^\gamma/l^3$, pues $K_Y\gg n^\gamma$. Sumando en los bloques se obtiene $\sum_{D>n^\gamma}D^2\ll l^4 n^{(1+3v)/2-\gamma}=o(n)$. Ambas raíces pasan esta retirada por las marginales de (2). Así $M\le2n^\gamma$ y el coste de (23) es $o(1)$.

Por (22), para **cada** blanco admisible siguen quedando $\gg V_6$ soluciones que evitan todos esos impactos. En particular, si dos sitios de brazos distintos en etiquetas coincidieran, la clase de una de las etiquetas se encontraría con el otro brazo, contra (23). Esto excluye el intento de imponer tal identidad mediante el cambio de raíz, aun eligiendo las letras de la coincidencia en función de la solución. Para el primo compartido solo se prohíben los choques con otros colores.

### 5.3. De las medias a cada incidencia conservada

Las cuentas (4), (6), (7), (15), (20) y §5.2, con (21)–(22), prueban (2). En la estimación de (7) se admite cualquier tercer primo de la raíz, así que no hay que sumar sobre elecciones privadas una segunda vez. Para las distancias $1\le |k|\le L$ basta el peso $1/(2L)$ si $x'=x+kpq\in I$, y cero en otro caso. La masa ausente es $O(LU^2/n)=o(1)$ por los a lo sumo $2L$ extremos de cada fila. Contar solo distancias positivas cuesta a lo sumo un factor dos en el fallo.

Si $Jw=o(1)$, sea $\delta_n=o(1)$ una cota común para la masa de fallo. Por cada pareja $e$ formamos un grafo sobre $X_e$ con arista $xx'$ si la fracción de elecciones privadas fallidas es mayor que $\tau=\sqrt{\delta_n}+1/\log n$. Se incluye el fallo de grado y se pueden tomar como fallos todas las exclusiones suficientes de la prueba, simétricas en las raíces. Seleccionamos en cada grafo una familia maximal de aristas con grado máximo $L$. Usar el peso $1/L$ en cada arista seleccionada en ambos sentidos cumple las hipótesis de (2). Si $M_*$ es su número total,
$$
              \frac{2M_* \tau}{ZL}\le\delta_n .
$$
Retiramos todos los vértices de grado seleccionado $L$. Cuestan a lo sumo $2M_*/L=o(n)$ incidencias. Entre los demás vértices toda arista mala ya está seleccionada, por maximalidad. Se demuestra así la afirmación con $L$ excepciones y fracción privada de fallo $\le\tau$ en las demás. Como $L=o(\min_e N_e)$, en las filas con una proporción $1-o(1)$ de incidencias conservadas se pueden elegir sucesivamente, descartando cada vez la raíz elegida y sus a lo sumo $L$ vecinas malas, al menos $(1-o(1))N_e/(L+1)$ raíces con esa garantía para cada par de ellas. Estas filas suman $Z-o(n)$ incidencias por Markov. Los índices de una solución se comparten entre las dos raíces del ensayo, sin exigir que una misma solución sirva para múltiples enlaces o blancos.

### 5.4. Todos los primos privados de una fila completa

Sea $S(e)=\bigcup_{y\in X_e}S_y$. El primo privado de un sitio no aparece en los otros de esa fila. Demostraré que para $\epsilon>0$ fijo, retirando filas de coste total $O(nw)+o(n)$ en incidencias, se tiene
$$
                   |S(e)|\le n^{1-2u+(3v-1)/2+\epsilon}.               \tag{23a}
$$
Una aplicación directa de la cota truncada de B-253 a la suma de grados dejaría fuera los centros muy grandes. Aquí se pagan las filas completas que contienen uno de ellos.

Pongamos $T=n^{1/5}$ y $Y=\{y:D(y)>T\}$. Para dos sitios distintos $y,y'$ sus listas de primos se cortan en a lo sumo dos etiquetas. Con $B_Y=\sum_{y\in Y}D(y)$, al sumar cuadrados de multiplicidades por primo y aplicar Cauchy resulta
$$
      B_Y^2\le U\big(B_Y+2|Y|^2\big)\le U B_Y+2U B_Y^2/T^2.
$$
Luego $B_Y\le2U$ para $n$ grande, pues $v<2/5$. En esos sitios adscribimos cada primo repetido a uno de sus sitios y lo suprimimos en los demás. El número de primos afectados es $\le2\binom{|Y|}2\ll U^2/T^2=o(P)$, pues $2v-2/5<u$. Todas las filas que tengan uno de esos primos en su pareja inicial cuestan $o(n)$ incidencias por (3), al ser su masa recíproca $o(1)$.

Las listas restantes $S'_y\subseteq S_y$ son disjuntas. Fuera de $y$, el grado contando solo $S'_y$ es a lo sumo dos, porque sus clases pasan por $y$ y tres primos no se repiten. Allí su exceso cuenta exactamente las parejas de esa subfamilia. En suma,
$$
    \sum_{y\in Y}\sum_{e\subseteq S'_y,\ |e|=2}N_e
        \le \sum_{y\in Y}\binom{|S'_y|}2 + nw
        \le U^2+nw .
$$
En la primera cota usamos en cada sitio $\sum_i(d_i-1)_+\le(\sum_i d_i-1)_+$ para grados de subfamilias disjuntas. Con las filas ya cobradas se pueden descartar así todas las que contengan algún sitio de $Y$.

En los demás sitios el tope $T$ es menor que $K_Y$ de cada bloque diádico del §5.2, usando en ese párrafo $Y$ como extremo de bloque. La misma suma allí, sin truncamiento en estos sitios, da
$$
    \sum_{x\notin Y}D(x)^3\ll n^{(1+3v)/2+o(1)}.
$$
En efecto $(\sum d_i)^3\le l^2\sum d_i^3$ para los $l$ bloques y $d_i^3\ll d_i(d_i-1)(d_i-2)+d_i$ en grados enteros no negativos. Para las filas que quedan,
$$
   \sum_e N_e |S(e)|
      \le (\max_e N_e)\sum_{x\notin Y}\binom{D(x)}2D(x)
      \ll n^{1-2u+(1+3v)/2+o(1)} .
$$
Por Markov se obtiene (23a) perdiendo $o(n)$ incidencias más. Al aplicar (2) se pueden excluir las incidencias de esas filas desde el principio. En el caso de $w\to0$ la retirada reaparece en la del §5.3.

Finalmente, fijemos $\epsilon$ tan pequeño que $\lambda+\epsilon<a+2u-(1+5v)/2$. El extremo derecho es positivo, ya que con $a=(17v-2)/6$ sería $2u+(2v-5)/6>0$ por $u,v>1/e$ y $e<14/5$. Cada consulta borra a lo sumo $|S(e)|$ índices en su brazo por el argumento de (23), sin restringir el número de sitios de la fila. Con $n^\lambda$ consultas el total es $o(R/U)$ por (23a). Se aplica (22). No se exige una solución común a todas las posibles listas de consultas.

## 6. El fallo en la escala original, incluso para blancos iguales

Trabajamos ahora en la subfranja del §1.2 con $R_0=n^{3v-1/2}$ y $T_\ell^0=R_0/\ell$. Consideramos solo $m=m'=1$. Usamos $B_0=\log n$ y
$$
      H_0=100 B_0 n^{1/2-v}.
$$
Por §2.3, esta vez se retiran primero las incidencias de la subfranja con algún primo $>U/B_0^{10}$. Cuestan $o(n)$ por (3) y la masa recíproca $o(1)$ de la cola, ya que el extremo inferior de esa cola tiene exponente $v-o(1)$. Luego se aplica (7) a las parejas que quedan con el nuevo umbral $H_0$. El coste es $O((U/B_0^{10})^2 H_0^2)=o(n)$. Como en §2.2 la retirada afecta a una fracción $o(1)$ de las cuatro incidencias vistas en el sorteo. Se descartan también los grados insuficientes por (4).

Se obtiene el mismo control para una terna privada **mixta**, por ejemplo $r,s,r'$, mediante la siguiente cuenta adicional. Fijados $e,x,r,s$, los $r'$ que podrían formar una relación (7) con $r,s$ son $O(H_0^2)$ por el argumento de divisores. Cada $r'$ puede aparecer en un solo $x'$ de la fila $X_e$. Como $e$ no usa la cola, la fracción de segundas raíces en que hay alguna de esas posibilidades es
$$
               \ll H_0^2/(N_e-1)\ll B_0^{-18}.
$$
Se aplica la misma cuenta en el otro sentido. Esto utiliza la ley uniforme de las segundas raíces. No se afirma para una distancia $k$ dada.

Para precisar la comparación con [B-265 §§4–5](../cuatro_colores/informe.md), una terna libre de (7) con este umbral tiene a lo sumo $17\prod T_\ell^0/R_0$ representaciones para cualquier blanco $D_0$ y al menos $\prod T_\ell^0/(128R_0)$ si $|D_0|\le5R_0/8$. Reproduzco el paso. Sean los primos $l_1,l_2,l_3$ y elimínese el tercero. Con funciones suaves como en (8) el producto de pesos como función de las dos variables libres es
$$
 \Psi(y,z)=\psi_1(y)\psi_2(z)\psi_3(D_0/R_0-y-z).
$$
La cuenta ponderada, dividida por $\prod T_\ell^0$, es
$$
 \frac1{R_0}\sum_{h'=0}^{l_3-1} e_1(-h'D_0/l_3)
 \sum_{k\in\mathbb Z^2}\widehat\Psi
       \big((T_{l_i}^0(k_i-l_i h'/l_3))_{i=1,2}\big)
$$
por la misma periodización de §3.1. Si la norma máxima de un argumento es $\le B_0$, sean $a_i=l_3 k_i-l_i h'$ para $i=1,2$ y $a_3=(l_1a_2-l_2a_1)/l_3=l_1 k_2-l_2 k_1$. Los dos primeros tienen módulo $\le B_0 l_i l_3/R_0$ y el tercero $\le2B_0 l_1l_2/R_0$. Los tres son menores que $H_0$, de modo que (7) fuerza $a_i=0$ para todos. Esto implica $h'=0$ y $k=0$. Igual que en §3.3, los argumentos son distintos, están separados por $B_0$ y la suma de módulos fuera del origen es $o(1)$. La integral de la mayorante es $\le16$ y la de la minorante es $\ge1/64$ en la zona indicada, tomando $|y|,|z|\le1/16$. Se siguen las dos cotas anunciadas.

Cada terna de una de las cuaternas de raíz contiene una de sus dos parejas conservadas. Al sumar en el cuarto índice, con $|\ell i_\ell|\le R_0/8$ para la minorante, se obtienen entre $2^{-10}\prod T_\ell^0/R_0$ y $51\prod T_\ell^0/R_0$ soluciones individuales para cada $|d|\le R_0/2$. Los borrados de fracción $\epsilon$ cuestan $\le204\epsilon\prod T_\ell^0/R_0$ usando la cota de terna al fijar cada índice. Por §2.2 con $R_0$ las palabras y cualesquiera borrados adicionales $o(1)$ dejan ambos ensayos individuales válidos, con probabilidad $1-o(1)$.

Pero $d=d'$ exige
$$
                      ri+sj_0=r'i'+s'j'_0.
$$
Al fijar $j'_0$ la terna mixta da una mayorante de $51 T_r^0T_s^0T_{r'}^0 T_{s'}^0/R_0$ tras sumar en ese índice, por reflexión de uno de los intervalos. Cada elección adicional de $t,z$ produce un único $d$. Si $N(d,d)$ cuenta los testigos dobles incluso sin restricciones, resulta
$$
 \frac{1}{2\lfloor R_0/2\rfloor+1}
 \sum_{|d|\le R_0/2}\frac{N(d,d)}{T_p^0}
       \ll \frac{R_0^3}{q r s r' s'}\le n^{3a_0-5\beta}=o(1).           \tag{24}
$$
Para todos salvo una fracción $O(n^{-(5\beta-3a_0)/2})$ de los blancos, se pueden retirar todos los $t$ que intervengan en una o más soluciones de ese blanco a coste relativo del mismo orden por Markov. Esto demuestra el §1.2. No es una supresión causada necesariamente por el test de color único. Tampoco se utiliza ninguna distribución supuesta de los $k$ dentro de una fila más allá de la indicada para el sorteo.

Para situar el primer ensayo de la ficha, en $a=1-v$ el exponente de volumen $3a-5v=3-8v$ es positivo, mientras que en (20) se necesitaría $v+6(2v-a)<2(1-2v)$, o $23v<8$, falso en esta banda. Por ello (24) no refuta esa escala y la prueba positiva tampoco llega a ella. Al ampliar $a$ dentro de $a<2u$ se obtiene precisamente el margen usado en §4.

## 7. Un contraste en clases reales, incluso a distancia $pq$

Para comprobar que el contraste entre escalas puede suceder en las mismas raíces sin depender de la existencia de una sucesión crítica, fijemos $u=0{,}368,\ v=0{,}370,\ a_0=0{,}610,\ a=0{,}730$. Así $5u-3a_0=0{,}010>0$. Sea $D_*=\lfloor n^{0{,}001}\rfloor$. Para todo $n$ suficientemente grande hay elecciones auténticas en la banda con $D_*$ raíces **consecutivas** de una pareja $e$, cada una con exactamente $D_*$ primos privados. En cada pareja de esas raíces, para toda elección de dos privados en cada una, ocurren a la vez el contraste de §6 y la afirmación de (1), también con las exclusiones de §5.2. Se pueden usar en la construcción listas prescritas de hasta $D_*$ letras por brazo, incluido el uno, de módulo a lo sumo $n^{0{,}26}$. Los primos externos a la construcción se asignan después de fijar las listas. Se puede fijar asimismo de antemano el tope subpolinómico $F$.

**Elección de las etiquetas.** Tomo $2+D_*^2$ primos distintos al azar, en orden y sin reemplazo, de los $M=|\mathcal P|\gg P$ disponibles por (3). Con probabilidad $1-o(1)$ ninguna terna de estos primos admite (7) a nivel $H_0$. Para cada terna, fijados los dos primeros, la probabilidad es $O(H_0^2/M)$ por divisores, y
$$
      D_*^6 H_0^2/M\ll n^{0{,}006+0{,}260-0{,}368+o(1)}=o(1).
$$
A nivel $H$ de la escala grande, $H=n^{0{,}010+o(1)}<H_0$. Para cinco lugares distintos y fijos en el sorteo, sean $\rho$ un primo y $b,c$ dos parejas. Fijados $\rho,b$, las posibilidades de $c$ que satisfacen
$$
  \|\rho(i\alpha_b+j\alpha_c)\|\le H\rho/U^2,\qquad
                  |i|\le H,\quad 0<|j|\le H
$$
son $O(U H^3)$ por el mismo recuento de (18), con $H$ en lugar de $H^2$. El coste en probabilidad de alguno de esos fallos es
$$
      \ll D_*^{10} U H^3/M^2
       \le n^{0{,}010+0{,}370+0{,}030-0{,}736+o(1)}=o(1).
$$
Por tanto se puede fijar una elección que pase todos los controles de ternas y mixtos, sin usar ningún promedio de raíces.

**Asignación de clases.** Uso los dos primeros primos $p,q$ para la clase común de $x_0=\lfloor n/2\rfloor$. En $x_b=x_0+b pq$ para $0\le b<D_*$ coloco los siguientes primos en grupos disjuntos de $D_*$ por sitio, dándoles la clase del sitio. Las raíces están en el interior porque $D_* U^2=o(n)$. Ningún primo privado de una raíz acierta en otra por la unicidad de la terna con $p,q$.

Hago una lista de posiciones que incluye esas raíces y todos los $x_b+j\ell i_\ell$ de todas las palabras pedidas para los primos asignados allí, con todos los índices $|\ell i_\ell|\le R$. Están en $I$ pues $n^{0{,}26}R=o(n)$. Su número es
$$
           O(D_*^3 R/P)=O(n^{0{,}365})=o(P).
$$
Para cada primo de la banda aún libre doy la clase cero si evita esas posiciones. Solo $o(P)$ primos pueden necesitar otra clase, pues cada posición positiva tiene a lo sumo dos divisores primos de la banda. A cada uno de ellos le queda una clase que evita toda la lista, por su cardinal. Así se preservan exactamente las raíces señaladas.

Para imponer las palabras, cada combinación de otro primo de los primeros $2+D_*^2$ y una letra descarta a lo sumo un índice por (23), en ambos radios. Se pierden $O(D_*^3)$ índices en cada brazo, despreciables incluso frente a $R_0/U=n^{0{,}240}$. En la escala grande se pueden evitar además todos los impactos con los demás primos iniciales en prolongaciones dentro del intervalo por §5.2, pues $D_*^2 nU\log n/R^2=o(1)$. Así se cumplen (21), (22) y (24) para cada elección señalada. No se usa la retirada de filas de (23a).

Este ejemplo tiene $w\gg1$. En efecto, los primos dejados en clase cero conservan masa recíproca $\sigma-o(1)$ y grado a lo sumo dos en todo $I$. Su exceso es el número de cruces de esa subfamilia, $(\sigma^2/2+o(1))n$ por (3). Las incidencias en las raíces construidas son $O(D_*^3)=o(n)$. Por tanto la coexistencia local no acredita una sucesión de pérdida pequeña, ni la descarta.

### 7.1. Una frecuencia mixta genuina que no ven las ocho ternas

Esta segunda construcción usa la **escala grande** del §1.1 en toda su gama de exponentes. En dos raíces a distancia $pq$ pueden pasar las ocho ternas de las dos cuaternas el filtro de §6, y aun así el blanco $d=d'=0$ puede perder todas sus representaciones dobles al borrar $o(R/q)$ índices de $q$. Habrá muchas soluciones con las palabras de una letra antes del borrado. Esto justifica el paso de ternas a relaciones mixtas, y también por qué el recuento en §4 necesita retirar algunos datos.

En algún bloque diádico $(Q,2Q]$ desde $P$, recortado en $n^{(u+v)/2}$ para evitar la cola, hay $M\gg Q/\log n$ primos, por (3) y los $O(\log n)$ bloques. Fijo uno de ellos $p$. Entre las parejas $b=\{r,s\}$ del resto, pasan el filtro de (7) en la terna con $p$ y umbral $H_0$ todas salvo $O(MH_0^2)=o(M^2)$, al fijar $r$ y contar divisores. Fijo $0<\epsilon<2u-a$. Parto las fases $p\alpha_b\bmod1$ en intervalos de ancho a lo sumo $p/(R n^\epsilon)$, en número $O(R n^\epsilon/Q)=o(M)$. En algún intervalo hay una cantidad de parejas cuyo cociente por $M$ tiende a infinito. Tomo una de ellas $b$. A lo sumo $2M$ parejas la tocan y a lo sumo $O(1+Q^2/(R n^\epsilon))=o(M)$ tienen fase $\alpha_c$ a distancia $\le1/(Rn^\epsilon)$ de $\alpha_b$ por la separación $1/(4Q^2)$. Puedo por ello elegir otra pareja disjunta $c=\{r',s'\}$ de ese intervalo con
$$
          |\alpha_b-\alpha_c-h_*/p|\le 1/(Rn^\epsilon),\qquad
                       h_*\not\equiv0\pmod p.                         \tag{25}
$$
Se usan representantes reales de las fases. Esto satisface (11) con coeficientes $1,-1$.

Elijo ahora $q$ del mismo bloque. Hay $M-o(M)$ opciones distintas de las cinco etiquetas anteriores que mantienen el filtro de ternas en las dos cuaternas. En efecto, por cada pareja de etiquetas fijadas se pierden $O(H_0^2)$ primos. Toda solución de (1) con $d=d'=0$ y $m=m'=1$ satisface
$$
                    \|h_*qz/p\|\le4n^{-\epsilon}.                     \tag{26}
$$
Multiplico las ecuaciones por $\alpha_b,\alpha_c$ y resto. El primer término privado $ri$ da un entero en la primera, y $s j_0$ da $j_0/r$ módulo uno. En la otra sucede lo mismo. Los errores cuestan $R/(rs)+R/(r's')\le2n^{-\epsilon}$. Usar (25) cuesta a lo sumo $2n^{-\epsilon}$ en $pt+qz$ y $h_*t$ es entero.

Para cada $0<|z|\le R/Q<p$, (26) permite $O(1+p n^{-\epsilon})$ enteros $q$ del bloque por permutación de residuos y longitud $Q<p$. Sumando en esos $z$ y promediando en los $M-o(M)$ candidatos, se puede escoger un $q$ para el cual el número de índices de su intervalo que satisfacen (26), incluido el cero, es
$$
                O\big(1+(R/Q)(n^{-\epsilon}+1/Q)\log n\big)=o(R/q).
$$
Borrar esos índices elimina todas las soluciones. En cada raíz por separado sigue siendo válido el ensayo de cuatro términos de §6 a radio $R$ porque la separación de las ternas solo aumenta al aumentar el radio.

Queda comprobar que se está suprimiendo una familia de soluciones reales. Asignemos las seis clases según $x=\lfloor n/2\rfloor$ y $x'=x+pq$, con palabras de la sola letra uno. Hacemos que todas las demás clases eviten las dos raíces y todas las posiciones de estos ocho brazos. Es posible porque son $O(1+R/Q)=o(P)$ posiciones. Como en §7, casi todas las demás clases pueden ser cero. Entre las seis clases, el índice cero y los choques en cada brazo eliminan solo $O(1)$ índices por (23).

Antes de esas exclusiones, los índices enteros $0\le i_\ell\le T_\ell$ de las seis filas forman una caja de cardinal $V\asymp(R/Q)^6$. Sus imágenes por los dos sumandos totales ocupan $O(R^2)$ puntos. Por Cauchy hay $\gg V^2/R^2$ pares ordenados de igual imagen. Sus diferencias son soluciones homogéneas en la caja simétrica, con a lo sumo $V$ repeticiones por diferencia. Esto da $\gg R^4/Q^6$ soluciones. Fijar cualquier índice deja $O(R/Q)$ soluciones, pues eligiendo también el índice compañero de su pareja, cada una de las otras dos parejas queda con una suma determinada. Si la pareja fijada es privada, se determina primero la suma compartida y luego la suma privada opuesta. Una suma de dos de estos desplazamientos determina sus dos índices porque $2R<P^2$. Así las exclusiones de color cuestan $O(R/Q)=o(R^4/Q^6)$, ya que $3a>5v$. Se conserva una cantidad $\gg R^4/Q^6$ antes de borrar (26). La existencia de muchas soluciones iniciales y el buen comportamiento individual de las dos raíces no garantizan la resistencia al borrado compartido.

## 8. Efecto sobre el problema y primer paso pendiente

Para $J$ fijo y $AR=o(n)$, una cota inferior positiva independiente de $n$ para la masa de fallo en (2), para algunas listas y pesos permitidos en **cada** asignación, daría $w\ge c_*>0$ para toda elección en la banda y $n$ grande. En un corte fijo $\exp(-1-c_*)<t<1/e$ están todos esos primos y las incidencias totales son $(\log(1/t)+o(1))n$ por (3) aplicada al corte y $\pi(n)=o(n)$. El exceso es monótono al añadir clases. Quedarían al menos $(1+c_*-\log(1/t)-o(1))n$ huecos. Por extensión de las elecciones en cortes mayores y paso al límite en $t$ resultaría $\limsup\varepsilon_n\le \exp(-1-c_*)$. Es una implicación condicional. No se consiguió el margen.

En la escala menor el primer fallo para esa estrategia está en (24). En la mayor, (23) descarta forzar un choque entre dos brazos únicamente mediante los blancos. Incluso la suma de los colores de muchas filas completas cae bajo (23a). En una sola fila $X_e$ con al menos la mitad de sus sitios de grado cuatro o mayor, los primos privados de esos sitios son disjuntos y suman al menos $N_e\gg n^{0{,}260}$ etiquetas en el ejemplo numérico. Esa cantidad por sí sola resulta insuficiente.

**Siguiente ensayo.** Fijados $p$ y $x$ en su clase, elegir muchas parejas $\{p,q\}$, permitiendo que $q$ no acierte en $x$. Para cada raíz $y$ de esa pareja y cada primo privado $\rho$ en $y$, el impacto en el brazo de $p$ con letra $j$ exige $jt\equiv(y-x)/p\pmod\rho$. Estudiar la unión de estos residuos al tomar $n^\xi$ parejas con $\xi$ por encima del umbral de §5.4. En particular interesa si muchas filas contienen las **mismas** etiquetas privadas, caso en que sus restricciones se repiten literalmente para esa letra. El ensayo debe llegar a una fracción fija de índices prohibidos en suficientes incidencias, que contradiría (6) con una lista fija por fila de $p$ bajo $w\to0$. Aún no se ha probado tal cota inferior. El control de §5.4 indica cuánto debe crecer como mínimo la colección de consultas para tener esa posibilidad.

## 9. Procedencia, controles y relevo

La reserva es la de la cabecera, clave `0936a827b22c6484ebcbcc10b96db126df0c80fa3d263cbdaa4fa4c6721c6953`. La copia solo difiere de la base de reserva en el catálogo, sin remoto, y partió limpia. Leí las instrucciones de entrada, el estado, el obstáculo, la ficha, los relevos y las seis fuentes señaladas en ella. La lectura del diario, los intentos y el resto de antecedentes históricos fue selectiva. En `main`, cabeza `8a484ce23afef676cc28d6e2ef3c1adbecf4a040` y versiones 90/13/166, se conservan la ficha, la asignación y las fuentes de la prueba. Consulté allí además el alcance posterior de B-265, que precisa la integralidad de $m$. En (1) ambos multiplicadores son enteros positivos.

El argumento de cuatro términos se debe a [B-265](../cuatro_colores/informe.md). Los §§2 y 6 reconstruyen lo utilizado, incluido el promedio de palabras de [B-261](../proceso_colores/informe.md) y el recuento en [B-260](../segmentos_crt/informe.md). La prueba de §§5.2 y 5.4 aplica [B-253, (1)](../copias_filas/informe.md), leída con los §§1–3 de su [dictamen](../../reviews/lectura_copias/informe.md). No se emplea su anexo de modelos. Los conjuntos desplazados de [B-263](../columnas_marcadas/informe.md) y la ley marcada de [B-259](../espectro_farey/alcance.md) sirven de contraste. Aquí hacen falta la igualdad de las progresiones en los dos sitios y los índices de paso exactos. La nueva aportación es el acoplamiento en (8)–(20), la consecuencia sobre las filas completas, la supresión diagonal y los dos contrastes aritméticos del §7. Es una prueba escrita de autor. Se mantienen pendientes la lectura independiente y cualquier cambio de estado.

Huellas SHA-256 cotejadas. Las primeras seis son las de la ficha y las tres siguientes son sus programas de antecedentes.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
dd93f5c1f5cee0c7d497b3a0410fcfd06638abd7090d8111f4fc585e922f33df  research/packets/cuatro_colores/informe.md
9689132968ba93d2984f281783fdf28f3b4d6dc93ebd15aa108002f1535fd1b8  research/packets/segmentos_crt/informe.md
bc392c302f1d2f610b5bdf6b5dbf656c937a31add676a399065402a121aa9958  research/packets/proceso_colores/informe.md
02d582564f623d332a26e382a8a7d84e823a01bc7066b9c84a801b8541d32bd3  research/packets/columnas_marcadas/informe.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
8e1039036c17b46d0304052fca4bcd037f8ecc2ed59913ec2dd6091ddf87b3bc  research/packets/cuatro_colores/verificar.py
facdc97f16f8eb5849a3eadbddc7b11dc561c880fa872d6659cfb04d23a79c47  research/packets/segmentos_crt/verificar.py
e2686aea3e6e69f68ddbc584dac1fa37bccff910766b88d326124c904fb78cb6  research/packets/proceso_colores/verificar.py
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48  research/reviews/lectura_copias/control.py
1e161234f4834e0652a6b1f75cc0bde7c57ed4ad5a661ff8596bd92c1572d5d4  research/packets/dos_raices/verificar.py
~~~

El [programa de autor](verificar.py) usa enteros y fracciones de la biblioteca estándar. En Python 3.12.14 ejecuté los seis controles en los cuatro modos, con límite de ocho segundos de tiempo real y CPU y 2 000 000 000 bytes de espacio de direcciones por proceso. Los controles normales dieron código 0 y los mutantes dieron 10, con salida de errores vacía. Las dos salidas de cada programa se reprodujeron byte por byte al cambiar de modo de optimización. En la repetición final del programa propio el máximo fue de 2,762 segundos y 67 636 KiB de memoria residente. Las huellas de la salida normal y del mutante fueron `fabda23d8309a5c04aff1180d547454ff18044495ab62fea8b0ff2f64184ab02` y `a0c6e5831a2ff9e0edc9105485c8e0125804f745d05f829cbb3fb4b4ffb3bf1c`, respectivamente.

~~~sh
for f in research/packets/{cuatro_colores,segmentos_crt,proceso_colores,copias_filas,dos_raices}/verificar.py research/reviews/lectura_copias/control.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
d=research/packets/dos_raices
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
git diff --no-index --check /dev/null "$d/informe.md"
git diff --no-index --check /dev/null "$d/verificar.py"
sha256sum "$d/informe.md" "$d/verificar.py"
~~~

~~~text
CONTROL_OK cadenas (64, 72, 288, 8, 8, '1/6') rejillas (1296, 102, 2, 405) redes (18, 1317630, 24, '4800/12317', '13750/13493', '11000/17947') palabras ([49, 47, 29, 25, 23, 27], 80, [(1, 1, 25, 0, 33, 100), (2, 3, 25, 0, 4, 30), (2, 4, 13, 12, 15, 44)]) iguales (894, 166, 126, 8, (1, -596, 1)) mixta (35, 2566, 641, '5950000/4784743', 260, 308, 49, 1384, 8296, 8116) poda (6, 201)
VIOLATION: raíz intermedia no única (101, 103, 103) sitios [25000, 35403] extremos 14597 14597
~~~

* En $n=50\,000$ se reconstruyen las incidencias de doce primos con sus clases auténticas. Sobre las raíces con grado al menos cuatro hay 64 incidencias orientadas. En (16) se prueban 72 enlaces, con 288 cadenas de compañero repetido y ocho de compañeros distintos. Se comprueba la igualdad de masas entre el cuadrado de las salidas y la cuenta por caminos, (18) y la suma de pesos por destino. El mutante suprime la distinción de compañeros. Al repetir el 103 aparecen dos intermedios distintos para los mismos extremos. La poda de §5.4 se contrasta en tres umbrales y dos órdenes.
* En las 1.296 pruebas de rejillas se comparan las diferencias de centros con la multiplicidad predicha por el máximo común divisor, mayor que uno en 405 casos. Hay 102 intersecciones con alguna fase de pareja. En las 18 proyecciones de tres pares de pesos se recorren 1.317.630 pares de frecuencias, incluidos 24 representantes del origen. En otro ensayo los seis primos son $101,103,127,113,137,131$ con $R=2750$. Las ocho ternas dan distancia mínima escalada $13750/13493>1$ con cualquiera de sus tres pivotes. En la proyección sin 103 se llega a $11000/17947<1$. Se contrasta también el par de frecuencias $9/127,69/137$.
* Para las raíces $14\,597$ y $25\,000$ de $101,103$, con $R=4800$ y letras $\pm1,\pm2,\pm3$, los dos índices compartidos tienen 80 diferencias en total entre las listas de las dos raíces. Se toman sus intersecciones. En 75 pares de blancos, doce resultan incompatibles por la congruencia. En los otros 63 se borra un índice de máxima contribución por cada variable. La suma de los seis costes acota el coste real y quedan al menos cuatro soluciones. En $R=1200$ se prueban los 1.201 blancos iguales. De 166 con solución doble, en 126 la supresión de los índices correspondientes de la primera fila deja soluciones individuales en ambas raíces. En $d=-596$ basta quitar un índice de ocho.
* En $n=10^9$, con **todos** los 35 primos de $(n^{0{,}368},n^{0{,}374}]$, se toman $p,q,r,s,r',s'=2137,2237,2239,2089,2281,2081$, $x=n/2$, $x'=x+pq$, $R=350\,000$ y la letra uno. Para los primos restantes se evitan las 2.566 posiciones de la prueba, incluidas las raíces. El mínimo de clases disponibles es 641. Los mínimos de las ternas son al menos $5950000/4784743>1$. Con $\Delta=\alpha_b-\alpha_c$ y $h_*=260$ se eliminan por anticipado los índices con
$$
      \|h_*qz/p\|\le 2R|\Delta-h_*/p|+R/(rs)+R/(r's').
$$
Es el error exacto usado para mayorar en (26). Afecta a 49 de los 308 índices válidos de $q$. Se pierden las 1.384 soluciones dobles de blanco cero y quedan 8.296 y 8.116 soluciones individuales. Este contraste usa un tamaño finito y radios de prueba. No presupone los umbrales asintóticos ni comprueba los límites.

El filtro del paquete dio `PASS`, cero errores y cero avisos. El control público de la copia dio `Control local OK`, con 2.504 archivos, 482 módulos, 260 lemas y objetivos, 125 investigaciones y cuatro reservas. La comparación de espacios pasó sin diagnósticos, también en los dos ficheros nuevos frente a `/dev/null`, con código 1 por la diferencia de contenido en estas últimas. No se ejecutó Lean ni se tocaron fuentes, catálogo o estado. Para la revisión conviene empezar por la frecuencia del primo suelto en §3.2, la reversión de (16), el coste por destino de (19), las filas completas de §5.4 y la elección de $q$ después de (25). El ensayo hacia el #688 queda en §8.
