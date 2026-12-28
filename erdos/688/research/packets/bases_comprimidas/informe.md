# B-358 · Bases comprimidas de dos semillas

Producción de Codex, `bases_comprimidas`, lote 263 del #688. Prueba escrita de autor y comprobaciones finitas. Pendiente de revisión independiente.

**Resultado.** Las cantidades de (37)–(40) de [B-353](../anclas_rigidas/informe.md), tomadas como demandas de bases disjuntas, **caben simultáneamente** con los pasos primos reales. En el contraste de §§6–8 hay una sola asignación con unión de densidad positiva. Para **todo** par de semillas y **toda** progresión del rango se alcanzan esas cantidades con compresión máxima exactamente igual al módulo. Se realizan ambos patrones de cinco etiquetas y bases de cualquier tamaño fijo mayor. Todos los sitios que usan tienen grado creciente. En un subrango se puede pedir la disjunción incluso entre todas las progresiones del mismo par. Las marcas de grado alto dan dimensión dos en cada restricción, pero solo una fracción decreciente de las incidencias de la franja tiene grado creciente.

**Restricción nueva.** Una unión escasa exigiría lo siguiente, que sí falla en el contraste independiente. Se ha de pagar por un visitante común usado en la propia base el recíproco de la longitud de su fila. Para las mismas dos semillas, en hasta **tres progresiones prescritas** a la vez, se puede exigir que el peso de las bases disjuntas supere por un factor que tiende a infinito la escala de las clases independientes. Las progresiones pueden ser incompatibles. Preciso las excepciones, el número de compañeros y la elección de las semillas en (8)–(10a). En §5.4 pruebo además (15b) para **cualquier subfamilia** usando solo auxiliares de paso menor que las dos semillas. En (15c) la masa ponderada necesaria al sumar módulos gana un factor $\log Q$ y no se repiten listas en las distintas restricciones del mismo par. Ya **tres ecuaciones indispensables para las semillas** atestiguan la compresión máxima exacta $d=q$. La prueba lo fuerza en dos etapas de la interpolación interna (§4.1). Se puede exigir que todas las bases obtenidas tengan **al menos nueve etiquetas**. La cuenta (15d) mide la diversidad necesaria de los dos pasos que prolongan la visita. Un segundo contraste, §9, realiza incluso el exceso de peso en **todos** los pares de una subfamilia de tamaño potencia. Queda por explotar cuántas veces una misma etiqueta ha de intervenir al recorrer la franja.

## 1. Pregunta inicial y objetos

Fijo
\[
  \frac1{e-1}<a<b<\frac35,\qquad M^a<p_i\le M^b,\qquad
  X_i=\{c_i+p_i t:0\le t<K_i,\ t\in\mathbb Z\},
\]
con $M$ entero, una etiqueta por cada primo del intervalo, $1\le c_i\le p_i$ y $K_i=1+\lfloor(M-c_i)/p_i\rfloor$. Pongo
\[
 U=\bigcup_i X_i,\quad k_i=M/p_i,\quad K_-=M^{1-b},\quad K_+=M^{1-a},
 \quad S=\sum_i K_i=(\log(b/a)+o(1))M .
\]
En particular $K_-\le k_i<K_+$, $K_i=k_i+O(1)$. Uso la cuenta elemental de [B-337 §1.1](../nucleo_rigido/informe.md), $\sum_{p\le x}(\log p)/p=\log x+O(1)$ y suma por partes. Dos etiquetas distintas solo se encuentran una vez como máximo, por $p_i p_j>M$. Además, una diferencia **no nula** de sitios determina a lo sumo un divisor primo en la franja.

Tomo
\[
 0<\delta<1-5b/3,\quad Q=\lfloor M^\delta\rfloor,\quad
 b/(1-\delta)<b'<3/5 .
\]
Incluyo todos los enteros $1\le q\le Q$, $1\le z\le q$. Escribo $R=(q,z)$ y uso la abscisa $x'=1+(x-z)/q$ en la progresión. El intervalo comprimido es $[1,N]$, $N=1+\lfloor(M-z)/q\rfloor$. Como $q<p_i$, la fila tiene el mismo paso $p_i$, longitud $k_i/q+O(1)$ y primer término $1+((c_i-z)q^{-1}\bmod p_i)$. Uniformemente $N^a<p_i\le N^{b'}$. Las clases se fijan **antes** de hacer ninguna restricción.

La hipótesis a excluir es $|U|=o(M)$ en una sucesión. Por [B-337 §§2, 9](../nucleo_rigido/alcance.md) y [B-353 §§8–10](../anclas_rigidas/alcance.md) quedarían grupos disjuntos en etiquetas de dimensión dos que reúnen $S-o(M)$ marcas. Cada fila retenida lleva $(1-o(1))K_i$ marcas. El mínimo de marcas por sitio de cada grupo tiende uniformemente a infinito y la suma de las cardinalidades de las uniones marcadas es $o(M)$. Trabajo en esa segunda selección sin borrado opcional. En §§2 y 6–9, donde estudio las bases por sí mismas, no supongo unión escasa.

Mi primer ensayo fue fijar $i,j$ y clasificar los índices de sus contactos con los visitantes por el máximo común divisor de las diferencias. Quería contradecir el número de soportes disjuntos al sumar en $q,z$. Como falsación busqué las mismas cantidades en clases independientes, exigiendo que también creciera el grado en **todos los sitios de la prueba**. El criterio de parada era una ganancia fija sobre $1/e$ o localizar con prueba el primer fallo y separar una condición que la cuenta anterior no recogiera. Los argumentos de las secciones siguientes dan esta segunda salida.

## 2. Reconstrucción del apéndice B y cuenta de los dos patrones

### 2.1. Compresión común y compresiones de las filas

Una ecuación es la igualdad de $u_i+t_i(x)v_i$ y $u_j+t_j(x)v_j$ en un sitio de las dos filas, con $t_i(x)=(x-c_i)/p_i$. Una **base** en $h$ etiquetas tiene $2h-2$ ecuaciones independientes. Su núcleo racional consiste en las restricciones de la misma función $A+Bx$, pues contiene las dos soluciones independientes $1,x$. Cuento solo ecuaciones de las marcas disponibles si hay una selección.

En el registro de (37) de B-353 se pueden fijar una vez los dos padres de cada etiqueta interpolada. Las dos ecuaciones finales independientes tras sustitución, y los árboles completos de sus extremos hasta las semillas, fuerzan la afinidad de todas las etiquetas del registro. En efecto, una vez afines las semillas, cada nueva fila se determina por dos valores de esa función. Si se registra una sola vez cada interpolación, para $h$ etiquetas son $2(h-2)+2$ ecuaciones. También se puede extraer una base por rango de un registro con repeticiones. No puede quedar una etiqueta libre. En (40) se acota la multiplicidad **después** de la extracción. Una lista acotada usa un número acotado de posibles compañeros y cada módulo divide una diferencia no nula de dos sitios, con $M^{o(1)}$ divisores. Dado el módulo, el resto es único.

Reconstruyo la identidad del [apéndice B del dictamen de B-353](../../reviews/lectura_anclas353/informe.md) y la extiendo a todos los índices locales. Cada etiqueta de una base interviene en al menos dos sitios, pues en uno solo se podría variar su función afín manteniendo allí el cero y las demás funciones nulas. El grafo es simple y conexo, por la unicidad del encuentro y la dimensión del núcleo. Sean
\[
 d=\gcd_{x,y}|x-y|,\qquad d_v=\gcd_{x,y\text{ en }v}|t_v(x)-t_v(y)|,
 \qquad L_v=\max_{x,y\text{ en }v}|t_v(x)-t_v(y)| .
\]
Solo se consideran sitios usados por las ecuaciones pertinentes. Si $p_v\mid d$, otra etiqueta en dos sitios daría una diferencia no nula múltiplo de dos pasos, imposible. Así $d$ divide cada $d_v$ y todo módulo admisible divide $d$. Recíprocamente, por conexión se puede pasar de sitio a sitio sumando diferencias de una misma fila en cada paso. Resulta $d=\gcd_v d_v$. Se tiene $1\le d_v\le L_v\le K_v-1<\min p_i$ eventualmente.

Escribo $\Delta_x$ para el módulo del determinante en abscisas suprimiendo un intercepto y una pendiente. Es independiente de esas dos elecciones porque las sumas de las columnas de cada tipo son cero y el núcleo es exactamente el plano afín. Para el determinante en índices $\Delta_i$ suprimo la pendiente $v_i$ de la etiqueta $i$ y cualquier intercepto. Puedo omitir el de $i$ por la suma nula de interceptos. Al cambiar las columnas de cada otra etiqueta por las de $1,x$ se obtiene
\[
   \Delta_x=\Delta_i\prod_{v\ne i}p_v,\qquad
   \Delta_i=p_i g,\qquad \Delta_x=g\prod_v p_v,\quad g\in\mathbb Z_{>0}.        \tag{1}
\]
En efecto, la fracción común $\Delta_i/p_i$ tiene denominador reducido divisor de todos los pasos. El producto está en el determinante en abscisas. En índices los pasos de (1) corresponden a **menores diferentes**, como en [B-337 §7](../nucleo_rigido/informe.md).

Comprimir por $d$ divide $\Delta_x$ por $d^{h-1}$. Después, escribiendo $e_v=d_v/d$, se pueden tomar como índices en cada etiqueta $(t_v-\min t_v)/d_v$. En la abscisa comprimida las columnas cambian ahora con paso $p_v e_v$. Estos pasos tienen máximo común divisor uno. Ningún $p_v$ divide un $e_w$ y $\gcd_v e_v=1$. No hace falta coprimalidad dos a dos. Repetir (1) da un entero positivo $g_{**}$ con
\[
 \boxed{\quad g=d^{h-1}\Big(\prod_v e_v\Big) g_{**},\qquad
 4^{h-1}\prod_v\frac{L_v}{d_v}
 \ \ge\ g_{**}\max_i\frac{p_i L_i}{d}.\quad}                          \tag{2}
\]
Para la desigualdad suprimo ambos datos de $i$. En el menor local dividido por los diámetros de las columnas de pendientes restantes cada fila tiene norma a lo sumo dos. Así $p_i e_i g_{**}\le4^{h-1}\prod_{v\ne i}(L_v/d_v)$. Multiplico por $L_i/d_i$. Con solo la compresión común se recupera $d^{h-1}\prod p_v\le(4M)^{h-1}$. Ni $g_{**}$ ni $g$ son el contenido sobre todas las bases del grupo.

### 2.2. Dos semillas fijas

Una familia disjunta para $i,j$ no reutiliza sitios ni etiquetas salvo las semillas. Quito la eventual base que usa el sitio de encuentro de $i,j$, aunque no use su ecuación directa. En las restantes $2h-2\le\binom h2-1$, luego $h\ge5$. Para $h=5$ faltan dos aristas del grafo completo. Una es $ij$. Uso $0=i,1=j$ y las auxiliares $A,B,C$. Salvo intercambiar las semillas y permutar auxiliares, se dan exactamente estos casos.

* I usa $0A,1A,0B,1B,AB,0C,1C,AC$.
* II usa $0A,1A,0B,1B,AB,1C,AC,BC$.

Para un $R$ fijo, sea $\mathcal V$ el conjunto de etiquetas de la franja distintas de las semillas que tocan a ambas en sitios distintos de $R$, con sus verdaderas clases. Escribo $x_r,y_r$ para esos sitios, en el orden $0,1$. Para los demás encuentros uso $z_{rs}$. En esta cuenta se emplean solo encuentros disponibles en $R$ y se omiten listas que usen el eventual sitio común de las semillas. Resto la función de la primera semilla, y doy a la segunda los dos datos libres de su función en $x$. El valor en $t$ de un visitante calculado desde ambas tiene como fila de coeficientes
\[
    P_r(t)=\frac{t-x_r}{y_r-x_r}(1,y_r),\qquad
    E_{rs}=P_r(z_{rs})-P_s(z_{rs}) .
\]
Se obtiene la siguiente cuenta exacta, antes de elegir una familia disjunta.

1. Para I recorro $A\in\mathcal V$ y las parejas no ordenadas $B,C$ de sus vecinas en $\mathcal V$. Cuento uno si $\det(E_{AB},E_{AC})\ne0$.
2. Para II recorro las parejas no ordenadas $A,B$ de $\mathcal V$ con contacto, y cada $C$ distinta de las cuatro etiquetas anteriores que toque a $1,A,B$. Pongo $w=z_{1C}$, $t=z_{AC}$, $v=z_{BC}$. Exijo que estos tres sean distintos. Cuento uno si
\[
        \det\left(E_{AB},
          (v-w)(P_A(t)-(1,w))-(t-w)(P_B(v)-(1,w))\right)\ne0.         \tag{3}
\]
   Se agrega el caso con las semillas permutadas si se piden ambas orientaciones.

La segunda fila de (3) expresa que los tres valores sobre $C$ sean colineales. Una repetición de sitio entre ellos haría dependientes las tres ecuaciones de un triángulo en ese sitio, puesto que $1,A,B$ ya se tocan por parejas. Ambos criterios salen por eliminación. En valor absoluto, al determinante de dos filas se le debe multiplicar por $|(y_A-x_A)(y_B-x_B)|$ para recuperar $\Delta_x$ en II, y también por $|y_C-x_C|$ en I. En II el factor de interpolar $C$ se canceló al escribir (3). Se puede imponer $d$ exacto calculándolo en las ocho abscisas contadas.

Sean $n_{\rm I},n_{\rm II}$ las cantidades en una familia **conjuntamente** disjunta. Se tiene
\[
        3n_{\rm I}+2n_{\rm II}\le|\mathcal V|,\qquad
        2(n_{\rm I}+n_{\rm II})\le\min(K_{i,q,z},K_{j,q,z}),          \tag{4}
\]
donde $K_{i,q,z}$ es la longitud de la fila en $R$. Para la primera cota se pagan visitantes distintos, y para la segunda, dos sitios por semilla. Además, al sumar $|\mathcal V|$ en $R$ con clases fijas, cada visitante de la lista sin restringir cuesta a lo sumo $\tau(|x_r-y_r|/p_r)$. En efecto $q\mid |x_r-y_r|/p_r$ y $z$ está determinado. El mismo cobro vale con peso individual $1/k_r$. Uso $\tau(m)=M^{o(1)}$ para $1\le m\le M^{O(1)}$, como en B-353 §2, separando para cualquier $\eta>0$ los primos pequeños de aquellos con $j+1\le p^{\eta j}$ para todo $j\ge1$.

La prueba finita de §11 separa la cuenta en el grafo de la cuenta en (3). Una lista real tiene las ocho aristas en ocho sitios, $d=3$ y rango siete. Tampoco se sabe que las bases con $h=5$ aporten una fracción positiva de (38). Las siguientes secciones tratan el tamaño acotado sin esa suposición.

## 3. Una condición ponderada en las mismas semillas

### 3.1. Qué se pesa

En una base para $i,j$ distingo una auxiliar $r$ con las dos ecuaciones de sus contactos con las semillas en sitios distintos. Pido que al menos una de esas dos ecuaciones sea **indispensable para la afinidad en el par**. Es decir, al quitarla se admite alguna solución que no sea restricción de una función afín común en las dos semillas. Se distingue una sola $r$ por base y se da a la base peso
\[
                               k_r^{-1}=p_r/M .
\]
La condición evita cobrar una etiqueta añadida al final únicamente para dar peso. Exijo además dos auxiliares $v,u$ distintas entre sí y de $r$, y las ecuaciones $rv$ en $w$ y $vu$ en $t$, ambas indispensables en el mismo sentido. Escribiendo $x_r,y_r$ para los contactos de $r$ con las semillas, pido
\[
        \gcd(w-x_r,t-w)=\gcd(w-y_r,t-w)=q .                           \tag{4a}
\]
Así tres ecuaciones indispensables a lo largo de un camino atestiguan el módulo exacto, incluso si al extraer una lista mínima para el par se perdieran otras ecuaciones de la base. Por lista mínima entiendo aquí una sublista de esa base que aún fuerce la afinidad en las semillas. La terna sobrevive en **cualquiera** de ellas.

Con $H$ una constante fija suficientemente grande en función de $b'$, sea $\Pi_{ij}(R)$ el peso máximo de una familia disjunta de tales bases de hasta $H$ etiquetas, en sitios de $R$, con $d=q$. Valdrá la cota inferior de abajo incluso pidiendo
\[
          d_i=d_j=q,\qquad L_i\gg k_i,\qquad L_j\gg k_j .             \tag{5}
\]
En la cota inferior se pueden pedir además los límites de paso
\[
  p_v\le\max(p_i,p_j)\quad\text{en toda la base},\qquad
  p_r\le\min(p_i,p_j)\quad\text{en la etiqueta distinguida}.           \tag{5a}
\]
Incluso habrá una subbase con la misma etiqueta distinguida, $d=q$ y **todas** las auxiliares de paso $<\min(p_i,p_j)$. En ella (5) se garantiza para la semilla de primo menor. En el núcleo sin ampliaciones ya se tiene (4a), por tanto $d=q$, sin pedir todavía (5). Las ampliaciones de §4.3 solo hacen falta para (5).

Para cualquier asignación, por disjunción en las etiquetas distinguidas,
\[
                     \Pi_{ij}(R)\le\sum_{r\in\mathcal V}\frac1{k_r}.  \tag{6}
\]
En clases independientes el miembro derecho es uniformemente $O(k_i k_j/(M q^2))$ con alta probabilidad, según §8. La normalización corrige el hecho de que un visitante de paso menor, y por tanto de fila más larga, aparece con más frecuencia en la cuenta sin peso.

### 3.2. Enunciado bajo unión escasa

En la sucesión de §1 se pueden escoger un mismo entero $\lambda\to\infty$ con $\lambda\le\log M$ y conjuntos de etiquetas $J_R$ en los grupos seleccionados, antes de elegir las semillas. Para cada $q$ se tiene
\[
      \sum_{z=1}^q \ \sum_{i\text{ retenida en §1},\,i\notin J_{q,z}} k_i=o(Mq)
          \quad\text{uniformemente}.                                  \tag{7}
\]
Sea $1\le t\le3$ y prescríbanse $R_1,\ldots,R_t$, con $q_\nu\le Q$. Pongo $J=\bigcap_\nu J_{R_\nu}$ y
\[
       D=\frac{2M Q}{\lambda K_-^2},\qquad
       \rho_t=b-t(2b-1+\delta)>0 .                                    \tag{8}
\]
Llamo bueno al par si, para esas mismas dos etiquetas, hay familias como en §3.1 de peso en cada $R_\nu$ al menos
\[
            \boxed{\quad c\,\lambda\,\frac{k_i k_j}{M q_\nu^2}\quad}    \tag{9}
\]
con $c>0$ fijo, incluyendo (5) y (5a). Las bases se toman dentro del grupo original de las semillas, sobre sus marcas. La disjunción se puede exigir **incluso entre las $t$ familias**. No se exige entre pares diferentes. Para cada entero $l\ge0$,
\[
    \sum_{\substack{i\in J:\ \#\{j\in J:\ i,j\text{ bueno}\}\le l}} k_i
         \ \ll\ (l+1) K_- D^t
         \ \ll\ (l+1)M^{1-\rho_t}/\lambda^t .                         \tag{10}
\]
La misma prueba funciona dentro de cualquier subconjunto de $J$, contando solo compañeros de ese subconjunto. Las constantes en (9)–(10) no dependen de la velocidad de decrecimiento de $|U|/M$.

Hay también una exigencia de **peso total**, incluso si los compañeros útiles presentan grandes multiplicidades. Para $I\subseteq J$ y $X=\sum_{i\in I}k_i\gg M$, sea $\Omega_{ij}$ el máximo, en las elecciones simultáneamente disjuntas para el par que cumplen (9), del producto de sus $t$ pesos normalizados, multiplicando cada peso por $M q_\nu^2/(k_i k_j)$. Tomo cero si no hay tales elecciones. Entonces
\[
             \sum_{\substack{i,j\in I\\i\ne j}} k_i k_j\,\Omega_{ij}
                           \gg \lambda^t X^2 .                        \tag{10a}
\]
Con una sola restricción eso exige $\sum_{i\ne j\in I}\Pi_{ij}(R)\gg\lambda M/q^2$ aun imponiendo (5) y (5a). Para $q=1$ puede tomarse casi toda la masa de la franja. Un conjunto de $o(M)$ de incidencias ausentes al principio se tolera en la selección.

Para $t=3$ el margen es $3-5b-3\delta$. Por ejemplo se pueden pedir $\lfloor M^{\rho_t-\gamma}\rfloor$ compañeros para $0<\gamma<\rho_t$, salvo masa $O(M^{1-\gamma})$ dentro de $J$. En el rango $Q/2<q\le Q$ se pierden por (7) solo $o(Q^2)$ restricciones para casi toda etiqueta en masa. Si $2t\delta<\rho_t$, eligiendo $2t\delta<\gamma<\rho_t$ y sumando (10) sobre las $O(Q^{2t})$ tuplas, para casi toda etiqueta $i$ en masa se tiene el número indicado de compañeros en **cada** tupla de restricciones en las que $i$ sobrevive. Por ejemplo para tres basta $\delta<(3-5b)/9$. El compañero puede cambiar de una tupla a otra. Con un número fijo de módulos pequeños, (7) permite todas sus clases para casi toda la masa.

### 3.3. De las marcas iniciales a las flechas

Refuerzo la poda de B-353 §10.6 usando prefijos en orden creciente de primo. Escribo $F_0$ para las ausencias de marcas en las filas conservadas y $U_0$ para la suma de las cardinalidades de las uniones marcadas. Tomo
\[
 \lambda=\left\lfloor\min\left(\log M,\sqrt{M/(1+F_0+U_0)}\right)\right\rfloor .
\]
Para cada $R$ y cada grupo, en cualquier subfamilia de filas quito sucesivamente sitios con a lo sumo $\lambda$ marcas actuales o filas con menos de $99K_{i,q,z}/100$ marcas, hasta acabar. Lo que queda contiene cualquier subsistema de esa subfamilia que cumpla ambos umbrales, pues ninguna de sus marcas se puede retirar por primera vez. En particular el resultado es monótono al ampliar la subfamilia.

Para cada $i$ tomo en su grupo el prefijo $p_v\le p_i$. Exijo para $i\in J_R$ que sobreviva en **su propio prefijo**. No sumo las pérdidas de todas las podas. Las etiquetas que fallan, tomadas solas, no contienen ningún subsistema no vacío que cumpla los umbrales. Si lo contuvieran, su última etiqueta por paso sobreviviría en el prefijo correspondiente. Así que sobre las fallidas solas la poda vacía el sistema. Para cada $q$ sus sitios suprimidos en todos los $z$ cuestan a lo sumo $\lambda U_0$ marcas. Al retirar una fila ya le faltaba más de un centésimo de su longitud local por ausencias o supresión de sitios. Las longitudes locales fallidas suman por tanto $\le100(F_0+\lambda U_0)=o(M)$. Esto da (7), pues $K_{i,q,z}\sim k_i/q$ uniformemente.

Desde cada $i\in J_R$ trazo $\lambda$ flechas por marca a otras tantas etiquetas distintas de su sitio en el prefijo que la retuvo. Cada pareja ordenada da como máximo una flecha. No necesito equilibrar entradas en estas elecciones. Para $i,j\in J_R$ distintos, sea
\[
   W_{ij}(R)=\sum_{\substack{r:\ i\to r,\ j\to r\\
                        \text{en sitios distintos}}} k_r^{-1}.
\]
Los destinos pueden no pertenecer a $J_R$, pero todo destino común tiene paso $\le\min(p_i,p_j)$. Si lo hay, los dos prefijos pertenecen al mismo grupo y el mayor de ambos, una vez podado, conserva todas estas marcas por monotonía. El menor, también podado, contiene a **todos los visitantes comunes como filas activas**, aunque solo incluya una de las semillas. En ambos las longitudes locales son al menos $(1-o(1))\min(k_i,k_j)/q$. Este hecho permite pagar una fracción fija del peso, incluso cuando el número de visitantes supera la longitud mínima de la franja.

En §4 demuestro, para cada $\theta>0$ fija, la implicación local
\[
   W_{ij}(R)\ \ge\ \theta\lambda^2\,\frac{k_i k_j}{M q^2}
       \quad\Longrightarrow\quad
   \Pi_{ij}(R)\ \gg_{\theta,b'}\ W_{ij}(R)/\lambda.       \tag{11}
\]
En §5 se eligen los mismos $i,j$ en las $t$ restricciones. Es esencial la segunda potencia de $\lambda$ a la izquierda de (11). Se paga una al separar los soportes.

## 4. Cómo conservar el peso de los visitantes en bases de tamaño acotado

### 4.1. Imponer de dónde salen todos los contactos en las semillas

Trabajo en las coordenadas de $R$. Uso los parámetros de B-353 §10 para $N,a,b'$,
\[
   n=\lfloor N^{b'}\rfloor,\quad K=\lfloor N^{1-b'}/100\rfloor,\quad
   h_0=\lfloor K^2/n\rfloor,\quad
   \xi=\min(1/1000,(3-5b')/4),\quad s=2\lceil1/\xi\rceil .
\]
Se toma $n$ como cota, aunque el grupo tenga menos etiquetas. Uniformemente, para $\eta=(1-\delta)b'-b>0$,
\[
   h_0\to\infty,\qquad h_0\ll \frac{M^{2-3b}}{q^2} M^{-3\eta}.         \tag{12}
\]
En efecto, $N^{2-3b'}\asymp (M/q)^2 N^{-3b'}$ y $N^{b'}\gg M^{b+\eta}$.

**Lema de entrada.** Sean dadas al menos $h_0/10$ auxiliares distintas con contactos en las dos semillas, en sitios distintos por visitante y con sitios separados entre visitantes en cada semilla. Denoto por $S_0$ un conjunto de $\lfloor h_0 N^{-2\xi}\rfloor$ de ellas. Esta reducción, que aún deja un número creciente como potencia, servirá para limitar las repeticiones de funciones en el primer nivel. Conservo sus dos contactos por visitante como únicas ecuaciones que usan las semillas. Para todas las demás ecuaciones uso solo las auxiliares, fuera de **todos** los sitios que tocaba una u otra semilla. Supongo que en este último sistema quedan $\ge(1-12/1000)K_{v,q,z}$ marcas por auxiliar y el mínimo por sitio tiende a infinito. Entonces hay una base de hasta
\[
                            C=2+8(2^{s+2}-1)                          \tag{13}
\]
ecuaciones en el registro, con un visitante distinguido perteneciente a $S_0$ que satisface (4a).

Detallo la variación de [B-353 §§10.1–10.5](../anclas_rigidas/informe.md). Aplicar su (30) directamente y luego buscar el visitante en el certificado no bastaría. Allí se permiten otros contactos con las semillas. Ahora filtro **los dos niveles siguientes** para forzar la compresión ya en las ecuaciones indispensables.

**Elección de niveles.** Para las cuentas de diferencias uso las abscisas originales de $R$. Trabajo con un entero $\lambda_0\to\infty$ común, menor que cada grado del sistema de auxiliares. En cada sitio disponible ordeno las marcas cíclicamente y desde cada una trazo flechas a las $\lambda_0$ siguientes. Se reciben y envían $\lambda_0$ por marca antes de filtrar. No se repite una flecha entre etiquetas. Desde el conjunto $S_j$ de tamaño $m_j$ pido por destino nuevo al menos
\[
                    \alpha_j=\lambda_0 N^{-\xi} m_j K/n
\]
flechas admisibles. En los destinos que no alcanzan esa cantidad se pierden a lo sumo $\lambda_0 N^{-\xi}m_j K$ flechas de esa etapa. Ya $\alpha_0/\lambda_0\to\infty$, pues $N^{3\xi}n^2/K^3=o(1)$ por $3\xi<3-5b'$.

* Desde $r\in S_0$ omito las marcas que toquen a otro miembro de $S_0$, a lo sumo $m_0=o(K)$ en cada una. Para un sitio $w$ de salida pongo
\[
       a_w=\frac{|w-x_r|}{q p_r},\qquad b_w=\frac{|w-y_r|}{q p_r}.
\]
  Son enteros positivos menores que $K_{r,q,z}$. Permito solo sitios con
\[
                       \sum_{\substack{p>50\\p\mid a_w b_w}}\frac1p\le1/20 .       \tag{13a}
\]
  Aquí y en la prueba del filtro $p$ recorre primos. En $m=K_{r,q,z}$ posiciones, omitiendo los dos índices de referencia, la suma sobre $w$ del miembro izquierdo está acotada por $2m\sum_{p>50}p^{-2}+O(\log m)$. Para cada referencia se cuentan a lo sumo $m/p+1$ posiciones por primo. Por los impares, $\sum_{p>50}p^{-2}\le\frac14\sum_{j\ge25}j^{-2}\le1/96$. Se pierde a lo sumo $(5/12+o(1))m$ por (13a). Quedan al menos $m/2$ marcas útiles en $r$.
* Elijo $S_1$ de $\lfloor K/100\rfloor$ destinos que alcanzan el umbral. Hay suficientes por la cota de pérdidas, ya que cada emisor tenía $\ge45\lambda_0 K$ salidas disponibles. En cada $v\in S_1$ elijo dos entradas en sitios **distintos**, con abscisas comprimidas $1+(w-z)/q$ congruentes entre sí módulo $P=\prod_{p\le50}p$. Es posible porque $\alpha_0/\lambda_0\to\infty$ y $P$ es fijo. Uso esas dos y solo esas dos como ecuaciones de entrada desde $S_0$. Salen de etiquetas distintas de $S_0$.
* Desde $v\in S_1$ omito los sitios que toquen a $S_0$ o a otro miembro de $S_1$. Para **ambas** entradas $w$ de $v$ impongo al sitio $t$ de salida
\[
               \gcd\left(\frac{t-w}{q p_v},a_w b_w\right)=1.                    \tag{13b}
\]
  Entre las $m=K_{v,q,z}$ posiciones de la fila, evito una sola clase por cada $p\le50$, porque los dos sitios de entrada coinciden en la abscisa comprimida módulo $P$ y el paso $p_v$ es unidad en $p$. Es importante imponer la coincidencia tras comprimir, ya que $p$ puede dividir $q$. Así se conservan al menos
\[
             m\prod_{p\le50}(1-1/p)-O(P)>(13/100)m
\]
  posiciones para $M$ grande. Por (13a) los primos restantes descartan a lo sumo $m/10+O(\log M)$ entre las dos entradas. El coste de las ausencias y de los sitios que tocan las dos capas iniciales es a lo sumo $12m/1000+m_0+m_1$. Como $m\ge90K$, quedan $\ge m/100$ marcas útiles. En todo camino permitido $r,v,u$, (13b) da (4a). En efecto $a_w,b_w$ son menores que $p_v$ y el salto no nulo de índice en $v$ es menor que $p_r$. Por eso no añaden factores comunes los pasos $p_r,p_v$.
* Formo $S_2$ con todos los destinos que alcanzan $\alpha_1$ desde $S_1$. Se tiene $\alpha_1/\lambda_0\to\infty$ y $m_2\ge K$, pues algún emisor conserva $\ge (9/10-o(1))\lambda_0 K$ salidas a destinos retenidos. Conservo **todas** esas entradas admisibles como ecuaciones desde $S_1$. Se pueden fijar dos en sitios distintos por destino para interpolar. Las demás quedan como condiciones sobre la solución.
* Desde aquí quito $S_0,S_1$ con **todos** sus sitios, conservando las ecuaciones de entrada fijadas hasta $S_2$. Cada auxiliar restante tiene aún $3K_{v,q,z}/4$ marcas como mínimo. Para $2\le j\le s$ formo $S_{j+1}$ conservando $S_j$ y añadiendo todas las etiquetas que reciben de él al menos $\alpha_j$ flechas, sin más filtros. Cada nueva etiqueta recibe en dos sitios diferentes. Uso todas las ecuaciones internas de $S_{s+1}$ en este último sistema.

**Rango.** Al interpolar desde las dos semillas, la profundidad de $S_0$ es uno, la de $S_2$ tres y la final a lo sumo $s+2$. Si aún hubiese una solución no afín, la puedo tomar de altura polinómica en todos los datos alcanzados. Al sustituir los árboles en las cuatro variables iniciales quedaría a lo sumo una ecuación independiente. Elijo las cuatro coordenadas enteras, de altura polinómica y fuera del plano afín, y propago dividiendo solo por diferencias de índices menores que el máximo de las longitudes locales. La profundidad es fija. Como en B-353 §10.2, los puntos duales de $S_0$ son distintos. Una función en $x'$ que se repitiera en dos visitantes coincidiría en dos puntos con cada semilla y las haría afines.

Para la multiplicidad máxima $B_j$ de una misma función en abscisa hay una diferencia en el primer paso. En $S_1$ solo se impusieron dos entradas por destino. Ante una función dada, al menos uno de esos dos padres tiene función diferente, pues son dos miembros distintos de $S_0$. Cada padre de función diferente solo puede enviar a la función fijada en un sitio y allí envía a lo sumo $\lambda_0$ flechas. Resulta
\[
           B_1\le\lambda_0 m_0=o(\alpha_1)
\]
por la reducción a $m_0=\lfloor h_0 N^{-2\xi}\rfloor$. En $S_2$ sí se impusieron todas las entradas admisibles. Si hay $g$ destinos con una misma función, $g(\alpha_1-B_1)\le\lambda_0 m_1$, pues cada emisor idéntico les envía a cada uno a lo sumo una flecha, y los emisores diferentes solo encuentran esa función en un sitio cada uno. Así $B_2\le2N^\xi n/K$. Al añadir destinos para $j\ge2$ vale $g(\alpha_j-B_j)\le\lambda_0 m_j$ para los nuevos. Como en (32) de B-353 se sigue $B_j\le2j N^\xi n/K=o(\sqrt K)$ para $2\le j\le s+1$, pues $B_j/\alpha_j=o(1)$ por $N^{2\xi}n^2/K^3=o(1)$ y $m_j\ge K$ en esa inducción.

Pongo $T_r=\sum_{v\in S_r}K_{v,q,z}$. Hay dos pasos consecutivos con cocientes $\le N^{\xi/4}$, de índice central $3\le j\le s$. De lo contrario, en $s-1$ pasos desde $T_2\ge90K^2$ se excedería la cota $O(N)$ por al menos $s/2-1$ aumentos de ese factor. En efecto $(s/2-1)\xi/4\ge(1-\xi)/4>2b'-1$. En $S_{j+1}$ una función $(U_v+V_v t')/d_v'$ en forma primitiva es vertical si $p_v\nmid V_v$. Los denominadores son unidades en todos los primos propios. Las verticales tienen pendientes distintas y cumplen las hipótesis de (3), (17) de B-353, con escala $N$, $b'$ y un exponente de altura fijo. Sus marcas irregulares cuestan $O(N^{-1/200}T_{j+1})$, y las regulares en sitios de grado regular vertical superior a la constante de (17) cuestan $O(N^{-1/50}T_{j+1})$.

En un sitio de $S_j$ con a lo sumo $\lambda_0/4$ no verticales de $S_{j+1}$, como mucho la mitad de las salidas de cada marca va a esas no verticales o a verticales regulares en sitios de grado regular vertical acotado. Las demás se pagan con las pérdidas entre capas o por las entradas a las marcas de las dos cotas anteriores. El total de tales marcas de $S_j$ es $O(N^{-\xi}T_j)$. Las etiquetas de $S_j$ que no conservan media fila en los demás sitios tienen masa $o(T_{j-1})$. Contando las entradas a esas etiquetas y las pérdidas desde $S_{j-1}$, alguna emisora llega a buenas etiquetas en media fila de sitios. Se quitan los $\le B_j$ con destino de función idéntica y se elige un destino bueno por cada sitio restante. Sus puntos duales son distintos. Hay al menos $K$ puntos de altura polinómica, cada uno con al menos $45K$ sitios y en cada uno más de $\lambda_0/4$ vecinas no verticales.

Esto es exactamente la entrada contradictoria de [B-353 §10.4](../anclas_rigidas/informe.md), (34)–(36). En cada contacto con una vecina no vertical $v$ la recta modular usa su **primer sitio comprimido** y el valor constante $U_v/d_v'\bmod p_v$. Con $R_0=\lfloor\sqrt K N^{-\xi}\rfloor$, el menor de $J$ puntos del plano o de la curva de grado acotado allí escogida da $aF^2/(2nD_0)\le b'F+O(R_0J)$, donde $F=JK$, $J/D_0\gg R_0$. La exclusión de los factores lineales por (35) usa solo las vecinas de las auxiliares y su grado creciente. Pero $R_0 K/n\to\infty$ y $R_0/K\to0$. Todas las etiquetas contadas en esta contradicción están en las capas de auxiliares.

Por tanto quedan dos ecuaciones independientes al sustituir. El registro de §2.1 tiene profundidad $\le s+2$ y tamaño (13). Solo intervienen en una semilla las ecuaciones con los visitantes iniciales que se usaron, y por cada uno se registran ambas. Para ver que se puede distinguir uno, la forma lineal que resta las pendientes en abscisa de las semillas está en el espacio de filas de la base. Al expresarla en esa base aparece con coeficiente no nulo alguna ecuación incidente a la primera semilla, pues ninguna otra involucra sus datos. Sin ella la forma ya no está en el espacio de las filas, por independencia. Sea $r$ ese visitante de $S_0$. En sus dos columnas la combinación tiene que dar cero. Las dos entradas desde las semillas en índices distintos son linealmente independientes en esas columnas, luego hay una salida $rv$ con coeficiente no nulo. Ese $v$ pertenece a $S_1$. En sus dos columnas también hay que dar cero y solo se conservaron dos entradas de $S_0$ en índices distintos. Por ello hay una salida $vu$ con coeficiente no nulo, con $u\in S_2$. Por independencia las tres ecuaciones son indispensables para el par y por (13b) atestiguan (4a). En este argumento las ecuaciones finales tras la sustitución pueden proceder también de entradas sobrantes en $S_2$. Todas ellas pasaron los dos filtros.

**Tamaño mínimo de esta construcción.** Se puede exigir que el registro sin ampliaciones tenga las etiquetas auxiliares en tres partes $A,B,D$, según provengan de $S_0$, de $S_1$ o de las capas desde $S_2$. Cada miembro de $A$ tiene dos entradas desde las semillas y cada miembro de $B$ dos desde $A$. Las demás ecuaciones unen $B$ con $D$ o son internas de $D$. En todo camino de entradas $r,v,u$ de $A,B,D$, respectivamente, se cumplen (13a), (13b) y (4a), y en cada $v$ las dos entradas coinciden módulo $P$ tras comprimir. Estas afirmaciones valen para la base obtenida registrando las dos ecuaciones finales y sus padres fijos como en §2.1, sin otras aristas. La independencia se sigue del recuento y del rango allí probado.

Hay al menos dos miembros de $A$ por la necesidad de dos sitios en cada semilla. Cada miembro de $D$ alcanzado directamente desde $B$ tiene al menos sus dos entradas de $B$ en el registro, luego $|B|\ge2$. Se tiene $l=|D|\ge1$ por el camino recién encontrado. Deben caber
\[
                        2l+2\le |B| l+\binom l2
\]
ecuaciones en las dos últimas partes aparte de las entradas de $B$. Para $l=1$ hacen falta $|B|\ge4$ y para $l=2$ hacen falta $|B|\ge3$. Siempre $|B|+l\ge5$, luego **se puede exigir $h\ge9$**. Así la presión de las cotas inferiores admite una realización sin ningún registro de cinco a ocho etiquetas. Esto tampoco da una cota superior para los registros mayores. En §8.1 hago el contraste con este mismo orden de entradas.

### 4.2. Cobro ordenado de las etiquetas

Fijo el par de (11) y ordeno los visitantes de $W_{ij}(R)$ por peso decreciente $w_1\ge w_2\ge\cdots$. Se permiten prohibiciones de una etiqueta distinta de las semillas con todos sus sitios marcados, o de un sitio aislado. Cada prohibición invalida a lo sumo $2\lambda$ de estos visitantes por la unicidad de los encuentros con las semillas y las $\lambda$ salidas por marca. Si se prohíbe el propio visitante se le cuenta entre los afectados en esos sitios.

Sea $B=\lceil 4\lambda h_0\rceil$. De los primeros $B$ que queden se pueden elegir $\ge h_0/10$ visitantes con los sitios separados. Cada elección impide a lo sumo $2\lambda$ opciones, contándose ella misma. Aplico §4.1 con éstos. Tomo todas las ecuaciones internas en el **menor** de los dos prefijos podados de §3.3, tras quitar los sitios de ambas semillas, que cuestan como mucho dos marcas a cada auxiliar. Las dos ecuaciones iniciales de cada visitante son las verdaderas de sus dos flechas. Una puede venir del prefijo mayor, lo que no cambia la interpolación ni la cuenta interna en las auxiliares del menor. En particular todo el registro inicial usa solo pasos auxiliares estrictamente menores que los dos pasos de partida. Obtengo una base con etiqueta distinguida de peso al menos el del visitante número $B$ entre los disponibles. La amplío, si se pide, según §4.3 y prohíbo sus sitios y etiquetas no semillas. Cada base invalida a lo sumo $D_1=C_1\lambda$ visitantes de la lista inicial para una constante entera $C_1$.

Me detengo si quedan menos de $B$ o al reunir $H_1=\lfloor \kappa k_\circ/q\rfloor$ bases, con $k_\circ=\min(k_i,k_j)$. La constante $\kappa>0$ se toma tan pequeña en función de (13) que el total de prohibiciones, incluso las temporales de §4.3, sea $\le k_\circ/(1000q)$ para $M$ suficientemente grande. Es posible porque cada base ampliada cuesta $O_{b'}(1)$ prohibiciones. Cada etiqueta prohibida quita a lo sumo un sitio a otra, los sitios supervivientes conservan todas sus marcas y cada fila de los prefijos tenía longitud $\ge(1-o(1))k_\circ/q$. Por tanto se mantienen los umbrales de §4.1 y en cada superviviente al menos $(99/100-1/500)K_{v,q,z}$ marcas para las ampliaciones.

Sea $m$ la cantidad de visitantes iniciales. En el paso de índice $r\ge0$, si $r<H_1$ y $B+rD_1\le m$, se cobra al menos $w_{B+rD_1}$. Tal paso se ejecuta pues solo han desaparecido $rD_1$ visitantes como máximo. Agrupando el resto de la lista en tramos de $D_1$,
\[
   D_1\sum_{\rm bases}w_{\rm distinguida}
      \ \ge\ \sum_{B<u\le\min(m,B+D_1H_1)}w_u
      \ \gg_{b'}\ W_{ij}(R)-B/K_- .
\]
En la última desigualdad, $m\le(1+o(1))\lambda k_\circ/q$ por los envíos de la semilla más corta. Así $D_1H_1$ alcanza una fracción fija de $m$ y la lista está ordenada de mayor a menor. Por (12), $B/K_-=o(\lambda^2 k_i k_j/(M q^2))$. Se prueba (11) sin dividir por el número de intervalos diádicos de pesos. Esa pérdida no estaría permitida para $\lambda$ de crecimiento arbitrariamente lento.

### 4.3. Ampliaciones para los índices locales de las semillas

El registro de §4.1 ya tiene $d=q$. Voy a garantizar además (5) con un coste constante. Las ampliaciones siguientes son prescindibles para fijar las semillas. Se mantienen el rango completo en todas las etiquetas y la necesidad de las tres ecuaciones de (4a).

En este párrafo llamo $i$ a la semilla de **primo menor** y $j$ a la otra. Trabajo primero en el prefijo menor y prohíbo temporalmente el resto de las etiquetas ya usadas con todos sus sitios, y los sitios de la otra semilla aunque ésta no esté en el prefijo. Los sitios antes usados se prohíben también. Una ampliación se une a la base anterior **solo en $i$**. Sea $Y$ cualquier conjunto de $\gg k_i/q$ sitios marcados que queden en $i$. Rehago las flechas en el sistema restante en orden cíclico, de modo que cada marca envíe y reciba $\lambda$. Desde esos sitios salen $\lambda |Y|$ flechas distintas a auxiliares $r$. Cada una de esas auxiliares recibe en sus demás sitios $\gg\lambda K_-/q$ flechas de otras etiquetas. Por promedio hay una $j'$ con
\[
                  \gg \lambda^2 M^{2-3b}/q^2
\]
visitantes comunes por esos caminos. Elijo uno, $r$, que toca a $i$ en $x\in Y$ y a $j'$ en un sitio distinto. Lo prohíbo con sus sitios y construyo por §4.1 una base para $i,j'$ con los demás visitantes. La prohibición cuesta a lo sumo $2\lambda$ opciones y (12) aún permite la separación. Agrego después las dos ecuaciones de $r$, que lo determinan por interpolación. La ampliación es una base. Reunir dos bases con una sola etiqueta común suma sus números de ecuaciones y deja libre solo la misma función afín por coincidir en esa etiqueta. Tras omitir cualquier ecuación indispensable del registro inicial, toda solución de éste se extiende a la ampliación usando en ella la función de la etiqueta común. Se conserva así la indispensabilidad de las tres ecuaciones de (4a).

Fijo un sitio anterior de $i$ de índice comprimido $v_0$ y pongo $m=K_{i,q,z}$. En los índices $v\ne v_0$ de la fila entera, la suma de $\sum_{p\mid v-v_0}1/p$ es a lo sumo
\[
              m\sum_{l\ge2}l^{-2}+O(\log m)<(2/3)m
\]
eventualmente, contando a lo sumo $m/p+1$ por primo. Por ejemplo $\sum_{l=2}^{11}l^{-2}+1/11<2/3$. Se pueden elegir como $Y$ todos los índices supervivientes con esa suma $\le4/5$ y $|v-v_0|\ge m/200$. Se excluyen a lo sumo $5m/6$ por la suma y $m/100+O(1)$ por proximidad, frente a los $(99/100-1/500)m$ disponibles. La ampliación da un $v_1$ de ese conjunto. En una segunda ampliación exijo que $v_2-v_0$ sea coprimo con $v_1-v_0$. Se pierden por la suma de recíprocos a lo sumo $(4/5)m+O(\log m)$ índices. Vuelve a haber una fracción positiva disponible. Así $d_i=q$ y $L_i\gg k_i$. Por §2.1 se tiene ya $d=q$ con todas las auxiliares de paso menor que el de $i$. Si se pide (5) en ambas semillas hago lo mismo en $j$ en el prefijo mayor con todas las demás etiquetas usadas prohibidas salvo $j$. Esta segunda operación mantiene $d=q$. Para todo el procedimiento basta, por ejemplo, $H=10(C+2)$ etiquetas. Este tamaño ampliado no se atribuye a (37).

## 5. Elegir las mismas etiquetas para tres restricciones

### 5.1. Producto de matrices de Gram

Para cada $R_\nu$ uso las flechas de §3.3, extendidas por cero fuera de sus etiquetas, y para $i\in J$ pongo
\[
  u_{\nu i}(r)=\frac{q_\nu\sqrt M}{\lambda k_i\sqrt{k_r}}\,
             1_{\{i\to r\text{ en }R_\nu\}},\qquad
  B_\nu(i,j)=\langle u_{\nu i},u_{\nu j}\rangle .
\]
Escribo $e(r)=\sqrt{k_r/\sum k_v}$ sobre la franja completa. Se tiene $\langle u_{\nu i},e\rangle\ge3/4$ eventualmente, pues hay al menos $(99/100-o(1))\lambda k_i/q_\nu$ salidas y $\sum k_v\le M$. Por el máximo de salidas comunes y $k_r\ge K_-$,
\[
   0\le B_\nu(i,j)\le D\,\frac{K_-}{\max(k_i,k_j)} .
\]
Para $i\ne j$ se pueden haber contado contactos en un mismo sitio, a lo sumo $\lambda$ visitantes allí. Entonces
\[
 0\le B_\nu(i,j)-\frac{M q_\nu^2}{\lambda^2 k_i k_j}W_{ij}(R_\nu)
        \le \frac{M Q^2}{\lambda K_-^3}=o(1),                         \tag{14}
\]
porque $3b-2+2\delta<0$.

Sea $I\subseteq J$, $X=\sum_{i\in I}k_i$. Para $A\subseteq\{1,\ldots,t\}$ defino
\[
    P_A=\sum_{i,j\in I}k_i k_j\prod_{\nu\in A}B_\nu(i,j)
        =\left\|\sum_{i\in I} k_i \bigotimes_{\nu\in A}u_{\nu i}\right\|^2 .
\]
Al proyectar el factor $\nu\in A$ sobre $e$ y usar que los demás productos escalares son no negativos, queda
\[
                        P_A\ge(3/4)^2 P_{A\setminus\{\nu\}} .         \tag{15}
\]
En particular $P=P_{\{1,\ldots,t\}}\ge (3/4)^{2t} X^2$. La parte de $P$ con algún $B_\nu(i,j)<1/32$ cuesta a lo sumo $t(16/9)P/32\le P/6$, por la **misma** desigualdad (15) para cada factor. Esto evita presuponer una cota superior para los productos de dos matrices distintas.

La diagonal cuesta $\le X K_- D^t$, dado que $k_j\prod_\nu B_\nu(i,j)\le K_-D^t$. Los demás pares con todos los $B_\nu\ge1/32$ cumplen (11) con $\theta=1/64$ por (14). En particular pertenecen al mismo grupo inicial, ya que cada destino común es de ese grupo. Si en $I$ cada etiqueta tiene a lo sumo $l$ de esos compañeros, se obtiene
\[
                       (5/6)P\le (l+1)XK_-D^t.
\]
Tomando por $I$ las propias etiquetas con pocos compañeros resulta (10), una vez hecha la disjunción entre restricciones.

### 5.2. Disjunción entre familias

Tomo las $t$ familias obtenidas por (11). En cada una ya hay disjunción en sitios y en etiquetas aparte de $i,j$. Uno dos bases de familias distintas si incumplen esa condición entre ellas. El grado en este grafo es $O_H(1)$ porque cada etiqueta o sitio de una base solo puede aparecer en una base de cada otra familia. Sortear independientemente cada base con probabilidad $1/2$ y retener las sorteadas sin vecinas sorteadas da a cada base probabilidad al menos $c_H>0$ de quedar. Las indicadoras son independientes a distancia mayor que dos en el grafo.

Si $P_0$ es el peso inicial de una familia, la varianza del peso retenido en ella es $O_H(P_0/K_-)$ por la cota de grado y el peso individual máximo. Por (11), $P_0 K_-\gg \lambda M^{2-3b}/Q^2\to\infty$. Chebyshev permite retener simultáneamente al menos $c_H P_0/2$ en las $t$ familias. Quedan probados (9)–(10).

Para (10a), en cada par distinto con todos los $B_\nu\ge1/32$, (14) garantiza
\[
  W_{ij}(R_\nu)\ge \tfrac12 B_\nu(i,j)\lambda^2 k_i k_j/(M q_\nu^2)
\]
eventualmente. Por (11) y la disjunción obtenida, $\Omega_{ij}\gg\lambda^t\prod_\nu B_\nu(i,j)$. La suma de los términos de $P$ en estos pares es al menos $(5/6)P-XK_-D^t\gg X^2$ si $X\gg M$, por (8). Esto demuestra (10a).

### 5.3. Por qué el mismo argumento no llega a cuatro

En cuatro factores el exponente en (8) es $4-7b-4\delta<0$. Hay un contraste de incidencias que respeta la unicidad del encuentro por pareja incluso entre las cuatro restricciones. **No es una asignación aritmética.**

Tomo $p$ primo creciente, $s=p$, $n=p^{7s-1}$ etiquetas identificadas con los vectores de $\mathbb F_p^{7s-1}$. Para cada una de cuatro particiones fijo $2s-2$ coordenadas. Las cuatro listas se eligen con unión todas las coordenadas y las tres primeras disjuntas. Es posible para $s\ge7$, pues $3(2s-2)<7s-1\le4(2s-2)$. En la cuarta se ponen todas las no cubiertas y se completan con las primeras $s-7$ de la primera lista. En cada partición el espacio de direcciones que deja fijas sus coordenadas tiene dimensión $5s+1$. Uso todas las rectas afines en esas direcciones salvo las que también serían admisibles en otra partición. Se pierde una fracción $o(1)$ de direcciones por la diferencia creciente entre las listas. Un sitio es una de esas rectas. Dos etiquetas comparten a lo sumo un sitio en total, y cada sitio tiene $p$ marcas. En cada restricción cada etiqueta tiene $(1+o(1))p^{5s}$ sitios y envía a todas las otras etiquetas de cada uno. Es la escala de longitudes y cota de etiquetas para $b=7/12$, $M=4p^{12s}$ y cuatro clases del módulo 4, tomando longitudes abstractas $4p^{5s}$.

Un destino común en una partición exige igualdad en las coordenadas de su lista. En las cuatro a la vez exigiría igualdad de las etiquetas. Por tanto **ningún** par distinto sirve en las cuatro. Este cálculo separa la presión de la diagonal de una restricción que podría imponer la ordenación real de las progresiones. En el modelo no se representan los sitios por enteros de una misma clase por primo y su masa total es $o(M)$. Su función es únicamente probar el límite del argumento de productos para un conjunto de etiquetas.

### 5.4. Una desigualdad para cualquier subfamilia

Se puede dar una versión cuantitativa interna. Escojo cualquier conjunto no vacío $I$ de etiquetas, incluso después de ver las clases. Pongo $T_I=\sum_{i\in I}k_i$ y $U_I=\bigcup_{i\in I}X_i$. Para $1\le t\le3$ tomo $t$ restricciones $R_\nu$, que pueden ser cualesquiera si los módulos son a lo sumo tres. Para módulos mayores precisaré las excepciones. En cada pareja $i\ne j$ de $I$ considero familias como en §3.1, disjuntas entre las $t$ restricciones, **todas sus etiquetas dentro de $I$**. Uso solo las subbases de §4.3 con auxiliares de paso $<\min(p_i,p_j)$ y $d=q_\nu$. Para la semilla de primo menor exijo $d_v=q_\nu$ y $L_v\ge k_v/300$, como permite la distancia $m/200$ de §4.3. Las tres ecuaciones indispensables de (4a) y la cota $H$ se mantienen. Si se omite la ampliación en las dos semillas se puede exigir $2h-2\le C$ sin los límites adicionales de diámetros e índices locales. No se impone el umbral (9). Defino
\[
 \mathcal E_t(I)=\frac{1}{T_I^2}
 \sum_{\substack{i,j\in I\\i\ne j}} k_i k_j
 \max_{\mathcal F_1,\ldots,\mathcal F_t}
 \prod_{\nu=1}^t\left(
       \frac{T_I q_\nu^2}{k_i k_j}
             \sum_{B\in\mathcal F_\nu} \frac{p_{r(B)}}{M}
             \right).                                                \tag{15a}
\]
Las familias se eligen de nuevo en cada pareja. Se admite la familia vacía. Para todas las asignaciones y subfamilias existen conjuntos $Z_q\subseteq [1,q]\cap\mathbb Z$ con $|Z_q|\ge 99q/100$ para **cada** $q\le Q$, tales que, simultáneamente para $t\le3$ y cualesquiera $z_\nu\in Z_{q_\nu}$,
\[
                 \boxed{\quad
       \frac{T_I}{|U_I|}\ll_{a,b,b'}1+\mathcal E_t(I)^{1/t} .
                         \quad}                                      \tag{15b}
\]
En particular para $t=1$, $q_1=1$, si la razón de masa a unión tiende a infinito, la suma de pesos máximos disjuntos, con ese orden estricto de pasos, es $\gg T_I^2/|U_I|$.

Construyo $Z_q$ por la poda de prefijos de §3.3 sobre todas las filas de $I$ en **un** grupo con sus marcas completas. Tomo $\lambda=\lfloor T_I/(10^6 |U_I|)\rfloor$. Si $\lambda<1$ tomo todas las clases, pues la razón es acotada. En el otro caso $F_0=0$ y $U_0=|U_I|$. Por cada $q$ la masa perdida sumada sobre $z$ es $\le(100+o(1))q\lambda |U_I|$. Retengo los $z$ donde la pérdida es $\le T_I/50$. Así $|Z_q|\ge99q/100$ para todo $M$ suficientemente grande. La intersección de las etiquetas retenidas en cualquier tupla admitida conserva $X\ge 9T_I/10$. Para los tamaños menores se pueden tomar todos los restos y aumentar la constante de (15b).

Para probar uniformidad bastaría descartar una sucesión de tuplas admitidas en la que el cociente entre ambos lados de (15b) sin la constante tendiese a infinito. En tal sucesión $M\to\infty$, $T_I/|U_I|\to\infty$ y $\lambda\to\infty$. El lema local de §4.1 no exigía cortes, dimensión previa ni que estuvieran todos los primos. Tampoco se necesita aquí el tope $\lambda\le\log M$. El número de bases antes de detenerse en §4.2 se limita con $\kappa k_\circ/q$ independientemente de $\lambda$. Los mínimos por sitio tienden a infinito y en (12) el coste $B/K_-$ es todavía despreciable frente al umbral de (11).

Repito §5.1 multiplicando los vectores $u_{\nu i}$ por $\sqrt{T_I/M}$, con $e(r)=\sqrt{k_r/T_I}$ en $I$. Se conserva la proyección $\ge3/4$. La cota de (14) se multiplica por $T_I/M\le1$ eventualmente y la diagonal cuesta
\[
    \le X K_- D^t (T_I/M)^t=o(X^2)
\]
por (8) y $X\gg T_I$. Por tanto sobre los pares distintos con los $t$ productos escalares escalados $\ge1/32$ queda suma ponderada $\gg X^2$ del producto de éstos. El umbral para $W_{ij}$ es ahora $\lambda^2 k_i k_j/(64 T_I q_\nu^2)$, al menos el de (11). Se conserva una fracción fija del peso dividido por $\lambda$ y se aplica §5.2. Con las subbases que omiten la última ampliación en la semilla de primo mayor resulta $\mathcal E_t(I)\gg\lambda^t$. Esto contradice la sucesión elegida y demuestra (15b) sin conocer las constantes efectivas del argumento local.

Hay una consecuencia directa para (40) de B-353. Llamo $\Pi^{<,I}_{ij}(R)$ al peso máximo de una familia de (15a) para un solo factor, con el orden estricto exigido allí. Cuando $T_I/|U_I|\to\infty$, para cada $q$ y $z\in Z_q$ el caso $t=1$ exige $\sum_{i\ne j\in I}\Pi^{<,I}_{ij}(R)\gg T_I^2/(q^2|U_I|)$. Por tanto
\[
       \sum_{q\le Q}\sum_{z\le q}\sum_{\substack{i,j\in I\\i\ne j}}
               \Pi^{<,I}_{ij}(q,z)
         \gg \frac{T_I^2}{|U_I|}\log Q .                              \tag{15c}
\]
Aquí para cada par se cobran listas **distintas** entre restricciones gracias a $d=q$, sin pagar un factor divisor. No se dice que los visitantes distinguidos ni los sitios sean disjuntos entre todas las restricciones de la suma. En cualquier intervalo diádico de módulos dentro del rango se obtiene el correspondiente sumando de orden $T_I^2/|U_I|$.

### 5.5. Cuántas prolongaciones distintas se necesitan

El carácter interno de (15b) permite contar más allá de elegir una sola base por visitante. Fijo $I$ con $D_I=T_I/|U_I|\to\infty$ y escribo $T=T_I$ solo en esta sección. Para cada $i,j,r\in I$ distintos y cada $R$ hago la lista de **parejas distintas** $(v,u)$ que pueden prolongar a $r$ como testigo de (4a) en una base admitida por (15a) para un solo factor. Incluyo únicamente los caminos en los que las tres ecuaciones pertinentes son indispensables. Puedo pedir que dentro de esa base esté el registro sin ampliaciones con el orden en tres partes de §4.1 y el camino en él, porque la prueba da precisamente esa opción. Sean $P_{ijr}(R)$ la longitud de la lista y $m_{ijr}(R)$ el número máximo de parejas de la lista sin repetir ninguna etiqueta entre sus dos posiciones. Valen cero cuando no proceda la visita. Entonces para cada $q\le Q$,
\[
   \sum_{z\le q}\ \sum_{i,j,r\in I\ {\rm distintos}}
       \frac1{k_r}\min\left(1,\frac{m_{ijr}(q,z)}{D_I},
                                \frac{P_{ijr}(q,z)}{D_I^2}\right)
                \gg \frac{D_I^2 T}{q}.                                \tag{15d}
\]

Para verlo, elijo una subfamilia aleatoria $L\subseteq I$ reteniendo independientemente cada etiqueta con probabilidad $\theta=A/D_I$, donde $A$ es una constante grande. Para cada realización no vacía, (15b) en un factor y al menos el $99\%$ de los restos da
\[
    \sum_{z\le q}\sum_{i\ne j\in L}\Pi^{<,L}_{ij}(q,z)
         \ \ge\ \frac{1}{q}
                \left(c_4\frac{T_L^2}{|U_I|}-T_L\right)
\]
para cierta constante $c_4>0$, pues $|U_L|\le|U_I|$. Para $L$ vacío pongo ambos lados a cero. La esperanza del miembro derecho es $\gg\theta^2 D_I T/q$ por $\mathbb E T_L=\theta T$, $\mathbb E T_L^2\ge\theta^2 T^2$ y $A>2/c_4$. En el izquierdo cada elección de $r$ para un par se paga a lo sumo una vez por la disjunción. Deben retenerse $i,j,r$, y además una de las parejas posibles. Esto último tiene probabilidad a lo sumo $\min(1,2\theta m_{ijr},\theta^2 P_{ijr})$, pues las $2m_{ijr}$ etiquetas de una lista disjunta máxima tocan a todas las parejas. Dividir por $\theta^3$ da (15d).

En particular si en $q=1$ la suma sin el mínimo, restringida a visitantes comunes, es $O(D_I^2 T)$, se necesita una fracción fija de esa masa con $\gg D_I$ prolongaciones disjuntas en $(v,u)$ y $\gg D_I^2$ prolongaciones distintas. Esto ocurre como condición necesaria, por ejemplo, bajo grado máximo $O(D_I)$, usando la identidad (27) más abajo. No he probado ese control de grado en general. La cuenta (15d) sí es incondicional en el régimen $D_I\to\infty$.

## 6. ¿Caben las cuentas sin peso con pasos verdaderos?

### 6.1. Teorema de contraste

Fijo cualquier $H_0\ge5$ entero constante. Para cada $5\le h\le H_0$ doy dos patrones en §6.2. Se puede tomar $H_0$ tan grande como cualquier cota fija de (37) o (13). Para todos los $M$ grandes hay clases enteras, una por cada primo de la franja, con $|U|\gg M$ y las siguientes propiedades. De hecho se obtienen con probabilidad $1-o(1)$ para clases independientes uniformes.

Para **cada** pareja ordenada de semillas, **cada** $1\le q\le Q$, $1\le z\le q$, y cada patrón y tamaño, existen por lo menos
\[
                         \frac{M^{2-3b+\epsilon/2}}{q^2}              \tag{16}
\]
bases disjuntas para el par en el sentido de (38), con $\epsilon>0$ fijo suficientemente pequeño. Son bases reales con $d=q$. Se satisface (4a) y todas sus ecuaciones son indispensables para la afinidad en las semillas. La misma asignación da grado al menos $\lfloor\sqrt{\log M}\rfloor$ en cada sitio usado por esas bases. Para el mismo par y restricción se puede exigir la disjunción incluso entre patrones y tamaños. Si
\[
                               \delta<2(b-a),                        \tag{17}
\]
para el mismo par también se puede exigir entre **todas** las restricciones, con todos sus patrones y tamaños. Se pueden proporcionar además, como ampliaciones aparte, dos visitantes más por base que aseguran (5). Los visitantes originales siguen siendo indispensables en las ampliaciones en el sentido indicado en §7.1.

Para comparar, con toda la franja $n_0\asymp M^b/\log M$ por la cuenta de primos de §6.3. En (38) de B-353, con mínimo de grado numérico $\lfloor\sqrt{\log M}\rfloor$, bastaría un orden $M^{2-3b}(\log M)^{3/2}$ para el número por par, y $\gg M^{1-b}\sqrt{\log M}$ compañeros. (16) lo supera en $q=1$ con todos los compañeros. Para $Q/2<q\le Q$ supera el orden de (39) aun si se usa $M^{1-b}/Q$ en lugar de $K_*$. Al tener $d=q$ las listas en distintas restricciones son distintas. Su suma también supera (40). La comparación es con las **demandas numéricas** de esos apartados. En la asignación del contraste el mínimo sobre todos los sitios cubiertos no crece y no se conserva casi toda cada fila en sitios de grado alto. Tampoco se atribuye al contraste la fórmula para $L_*$ en términos de $U_0$ de la hipótesis de unión escasa.

### 6.2. Patrones de cualquier tamaño y rango

En cada patrón de §2.2 sustituyo la arista $AB$ por
\[
                 A,D_1,\ldots,D_l,B,\qquad l=h-5,
\]
con una arista por paso del camino, más la arista $1D_v$ en cada auxiliar nueva. Hay $2h-2$ ecuaciones. A cada arista le asigno un intervalo abierto fijo para $x/M$, con clausura en $(0,1)$, todos disjuntos dentro de cada patrón. Se escogen para garantizar el rango pleno.

En efecto, para cinco etiquetas uso como centros los sitios divididos por $10^6$ de la primera lista para I y la tercera para II del dictamen de B-353 §10, reordenando las aristas. La no anulación de (3) y su análoga para I se sigue de los menores reproducidos en §11. Para $l>0$ pongo de momento todos los sitios del camino en el centro de $AB$ y los de $1D_v$ en otros centros distintos. La igualdad en el camino impone la igualdad original de $AB$. Cada $D_v$ se fija por el valor común allí y por el de $1$ en su segundo sitio. Hay rango completo en esta especialización. El menor en abscisas normalizadas es un polinomio continuo, luego se pueden separar los centros y tomar intervalos disjuntos suficientemente pequeños donde siga sin anularse. También quedan separados por una distancia fija los dos contactos de $A,B$ en cada semilla.

Al quitar una arista cualquiera, con las semillas fijadas en cero las auxiliares solo admiten el cero. Si se quita una arista del camino, se propaga desde ambos extremos, que ya tienen los dos contactos de semillas. Si se quita $1D_v$, se propaga hasta sus dos vecinas y éstas determinan a $D_v$. Si se quita un contacto de $A$ o $B$ con una semilla se llega por el camino desde el otro extremo y queda su otro contacto. En todos estos casos se fija después $C$. Si se quita un contacto de $C$ le bastan los dos restantes. Los sitios son distintos. Así, al bajar el rango en uno se amplía necesariamente la imagen en las semillas. Esto prueba la indispensabilidad de **cada ecuación** incluso para las bases mayores.

### 6.3. Una cuenta de opciones en dos o tres anclas

Pongo $T=M^a$, $N_* = M/(q T)$ y $N_v=k_v/q$. Para las auxiliares uso un bloque de primos de tamaño comparable con $T$, por ejemplo $T<p\le C_0 T$. La constante fija $C_0$ se toma suficientemente grande. La fórmula $\sum_{p\le x}\log(p)/p=\log x+O(1)$ da $\asymp T/\log M$ primos en el bloque al tomar $\log C_0$ mayor que el doble del error más uno. Sirven también los bloques siguientes con extremos multiplicados por constantes fijas. Y aplicándolo cerca de $M^b$ se obtiene la cota inferior de $n_0$ antes usada, con la superior por $\pi(x)\ll x/\log x$.

Fijo los datos verdaderos de $m=2$ o $3$ anclas distintas. En cada una tomo los sitios de $R$ de su intervalo de arista. En la abscisa comprimida son progresiones de longitud $n_v\asymp N_v$ y paso $p_v$. Permito además restringir **una** de ellas a una sola clase de índices módulo $d_0\le 4M^{2-2a}$ con todos los factores primos $\le 2M^{1-a}$, en cuyo caso su longitud es la previa dividida por $d_0$ con error $O(1)$ y su paso es $p_v d_0$. Para un primo $p$ del bloque distinto de las anclas sea $F_p$ el número de residuos de visitante que tocan todas esas partes a la vez. A lo sumo hay un sitio de cada parte por residuo. Se cumple
\[
             \sum_{p}\left|F_p-p^{1-m}\prod_v n_v\right|
                            \ll T\log^m M.                            \tag{18}
\]
Aquí los $n_v$ son las longitudes después de la eventual restricción extra.

Reconstruyo la cuenta de [B-330 §4](../vecinos_fijos/informe.md) usada en [B-337 §8.1](../nucleo_rigido/informe.md). Los pasos $s_v$ comprimidos son coprimos dos a dos y unidades en $p$, pues $2M^{1-a}<M^a$ eventualmente. Al desplegar los indicadores de residuos en caracteres aditivos y sumar en el residuo común, cambio cada frecuencia por su producto con $s_v$ y tomo representantes centrados $u_v$. El término cero da el principal. En cualquier otro se requiere
\[
      p\mid B(u)=\sum_v u_v\prod_{w\ne v}s_w,\qquad
      \text{módulo del término}\le
            p^{1-m}\prod_v H_v(u_v)
\]
donde $H_v(0)=n_v$ y $H_v(u)=\min(n_v,p/|u|)$ si $u\ne0$, por suma geométrica. Para $B(u)\ne0$ la altura es polinómica y hay $O(1)$ divisores primos posibles. Extendiendo los representantes a $|u_v|\ll T$ y sustituyendo $p$ por una cota $O(T)$ en los numeradores se obtiene $O(T^{1-m}(T\log M)^m)$. Si $B(u)=0$ en enteros, cada $u_v$ es múltiplo de $s_v$. Una coordenada no nula aporta al sumar $O(1)$ por $s_v\ge T$. Las demás aportan $O(M^{1-a})$ cada una. Esto cuesta $O((M^{1-a}/T)^{m-1})=o(1)$ por primo. Queda (18).

Sin la restricción extra, escribo
\[
                          J_m=\frac{\prod_v N_v}{T^{m-1}} .
\]
Para todas las listas anteriores, $J_m\gg M^{3-5b-3\delta}$, pues las longitudes son $\gg M^{1-b}/q$ y $T\le M^b$. Por (18) el total de opciones $(p,\text{residuo})$ es $\asymp T J_m/\log M$. Para clases uniformes independientes el número de visitantes efectivamente elegidos tiene media $\asymp J_m/\log M$.

### 6.4. Exigir compresión máxima

Como primer filtro, en la elección de $B$ conozco los contactos $x_A,y_A$ de $A$. Pongo $H_A=|y_A-x_A|/(q p_A)$, positivo y $\le 2M^{1-a}$. En la primera semilla exijo que el índice comprimido de $x_B$ menos el de $x_A$ sea coprimo con $H_A$. Entonces
\[
                         \gcd(y_A-x_A,x_B-x_A)=q .                   \tag{19}
\]
En efecto, $p_i\nmid y_A-x_A$, pues $A$ e $i$ ya se encuentran en $x_A\ne y_A$. A su vez el salto de índice en $i$ es no nulo por las ventanas y tiene módulo menor que $p_A$. Esto deja exactamente el filtro indicado.

En general se puede pedir en un ancla que la diferencia con un índice fijo sea coprima con $1\le H'\le4M^{2-2a}$ con factores primos $\le2M^{1-a}$. Despliego por inclusión y exclusión sobre $d_0\mid H'$ con coeficiente $\mu(d_0)$ de Möbius y uso (18) para cada progresión. La longitud en el término principal se reemplaza por la longitud original multiplicada por $\prod_{p\mid H'}(1-1/p)$ con error $O(\tau(H'))$. La proporción es $\ge1/\tau(H')=M^{-o(1)}$. Los errores de (18) suman $O(T\log^m M\,\tau(H'))$, despreciables por el margen de potencia de $J_m$. Al ponderar por $1/p$ los errores se dividen en orden por $T$. Luego aun con el filtro hay $T J_m M^{o(1)}$ opciones y la media de visitantes es $J_m M^{o(1)}$. En estas igualdades de escala los factores $M^{o(1)}$ pueden tender a cero.

Para exigir (4a) elijo antes las dos visitas de $r$ y el encuentro con $v$ en $w$. En $v$ restrinjo el salto de índice hasta el encuentro con $u$ por el filtro de coprimalidad con $H'=a_w b_w$ de §4.1. Este producto cumple las condiciones de la cuenta anterior. Como en (13b), el filtro da exactamente las dos igualdades de (4a).

Para las clases independientes, condicionalmente a las anclas, los indicadores de visita de los demás primos son independientes. Una suma de indicadores de media $u$ sale de $[u/2,2u]$ con probabilidad $\le 2e^{-c_0 u}$ para un $c_0>0$ absoluto, por Markov aplicado a las exponenciales con signos opuestos. Por la cota de potencia, con probabilidad $1-o(1)$ se conservan simultáneamente los órdenes $J_m M^{o(1)}$ en **todas** las consultas usadas, con o sin el filtro. Hay solo un número polinómico de opciones de anclas, datos, restricciones, índices y enteros $H'$. Se puede incluso prefijar una pareja de semillas ajenas a las variables sorteadas con clases arbitrarias, excluyendo sus dos primos en todas las consultas. Los descartes de un número acotado de etiquetas ya usadas no cambian la cuenta efectiva. No se sortea de nuevo al pasar de una consulta a otra.

## 7. De las opciones a familias disjuntas con grados crecientes

### 7.1. Número de listas y coste de fijar una auxiliar

Pongo
\[
 V=N_i N_j/T,\quad V'=N_j N_*/T,\qquad
 W=N_i N_j N_*/T^2,\quad W'=N_j N_*^2/T^2 .
\]
En particular $V'\ge V$ y $V\ge M^{2-2b-a}/q^2$. En este apartado $W$ designa el parámetro de las tres visitas de la fórmula anterior.

Elijo $A$ con las dos visitas a $i,j$, después cada $D_v$ en orden con las visitas a $j$ y a la auxiliar anterior. A continuación elijo $B$ con visitas a $i,j$ y a la última auxiliar del camino anterior a $B$. Para $C$ pido las visitas a $i,j,A$ en I, y a $j,A,B$ en II. Para (4a) uso el siguiente camino y aplico el último filtro de §6.4 al elegir $u$, en el ancla $v$.

| Caso | $r$ | $v$ | $u$ |
|---|---|---|---|
| I con $l=0$ | $B$ | $A$ | $C$ |
| II con $l=0$ | $A$ | $B$ | $C$ |
| Ambos con $l=1$ | $A$ | $D_1$ | $B$ |
| Ambos con $l\ge2$ | $A$ | $D_1$ | $D_2$ |

Por tanto no se necesitan filtros en dos anclas a la vez. El filtro más sencillo (19) sería suficiente si solo se pidiese $d=q$. Estas elecciones dan, salvo factores $M^{o(1)}$, las cantidades de listas
\[
                       V(V')^l W^2,\qquad V(V')^l W W'               \tag{20}
\]
respectivamente. Cada elección usa los intervalos prescritos de sus aristas. La uniformidad de §6.4 permite multiplicar cotas sucesivas aunque los contactos anteriores determinen qué consultas se harán.

Si deseo la ampliación de (5), añado dos auxiliares distintas más, cada una por dos contactos con las semillas, también en intervalos nuevos disjuntos. En la primera exijo sobre $i$ el filtro de §6.4 respecto al índice de $x_A$ con $H'=|x_A-x_B|/(q p_i)$. En la segunda hago lo análogo en $j$ con $y_A,y_B$. Así $d_i=d_j=q$ y los diámetros tienen el tamaño pedido por la separación de las ventanas. Se multiplica (20) por $V^2 M^{o(1)}$. Cada nueva etiqueta está determinada por interpolación cualquiera que sea el estado de las semillas, luego la indispensabilidad de las ecuaciones anteriores se conserva. Las dos etiquetas añadidas no se necesitan para imponer la afinidad en las semillas. La prueba se puede efectuar con las ampliaciones y después guardar también el núcleo anterior.

Divido el número de listas en que se fija una determinada etiqueta en una posición auxiliar por el número total para esa consulta, patrón y tamaño. Estas son cotas superiores para el cociente, salvo factores $M^{o(1)}$.
\[
\begin{array}{c|c}
 \text{posición fijada}&\text{cota}\\ \hline
 A,\ B,\ C\text{ de I, cualquiera de las dos añadidas}&1/V\\
 D_v&1/N_j\\
 C\text{ de II},\ l\ge1&1/N_j\\
 C\text{ de II},\ l=0&1/V'
\end{array}                                                          \tag{21}
\]
Para las cotas superiores elimino filtros si conviene. Desde $B$ se recorre el camino al revés. Si se fija $C$ en I, $A$ usa tres visitas y luego se recorre el camino. Con un $D_v$ fijo se recorre en ambos sentidos, pagando $(V')^{l-1}W^2$ por el camino con sus extremos. El coste de $C$ no cambia y $W/(VV')=1/N_j$. Si se fija $C$ en II se toman $A,B$ por las ternas $i,j,C$. Para $l\ge1$ se completan $l-1$ etiquetas en orden y la última por tres contactos, de coste $W'$. Sale el mismo cociente. Para $l=0$ se omite la exigencia de $AB$ al acotar por $W^2$, con cociente $W/(V W')=1/V'$. No se ha usado uniformidad para cuatro anclas.

### 7.2. Selección

Fijo una pareja de semillas. Cada lista consume sus etiquetas auxiliares y todos sus sitios. Si una auxiliar estuviera en un sitio de una ecuación sin ser extremo de ella no se la cobra de nuevo. Todo sitio usado tiene por extremo al menos una auxiliar. En el bloque aleatorio, con probabilidad $1-o(1)$ el grado en **todo** sitio es $O(\log M)$, por la cota uniforme de la esperanza de su exponencial y unión en $x$. Por ello, por (21), un sitio consume como máximo $M^{o(1)}/V$ de las listas de una consulta. Para un solo $R$ basta la elección codiciosa, o el argumento siguiente.

Tomando $\epsilon>0$ suficientemente pequeño, busco antes de imponer el grado
\[
                        L_q=\left\lfloor M^{2-3b+\epsilon}/q^2\right\rfloor
\]
listas por restricción y patrón, incluido su tamaño. Se cumple
\[
  \epsilon<b-a,\qquad \epsilon<2b-1,\qquad
  2(2-3b+\epsilon)<a .
\]
La última elección existe porque $a+6b>4$. Si rige (17) pido también $\epsilon<2(b-a)-\delta$.

Doy a cada lista de una consulta de $F$ listas probabilidad de selección $4L_q/F$, de modo que la suma de probabilidades en ella es $4L_q$. Estas probabilidades son menores que uno por (20). Para una restricción aislada la suma de probabilidades de las listas que usan una etiqueta es $\le M^{a-b+\epsilon+o(1)}$ por (21). En el caso (17) sumo además en todos los $R$. Las posiciones de la primera línea de (21) deben visitar las dos semillas en sitios distintos. Para la etiqueta dada hay solo $M^{o(1)}$ restricciones con ese par de visitas, por el divisor de §2.2. Las demás posiciones visitan por lo menos a $j$, por lo que fijan $z$ para cada $q$. Las dos líneas centrales de (21) cuestan al sumar
\[
             \ll M^{o(1)}\sum_{q\le Q}L_q/N_j
                    \le M^{1-2b+\epsilon+o(1)} ,
\]
y la última cuesta $\le M^{2a-2b+\epsilon+\delta+o(1)}$. Se han sumado cantidades acotadas de patrones y tamaños. En los dos regímenes hay un $\alpha>0$ fijo tal que **cada** etiqueta auxiliar y **cada** sitio tienen suma de probabilidades incidente $\le M^{-\alpha}$, usando también el tope de grado del bloque.

Selecciono independientemente y quito las listas seleccionadas que chocan con alguna otra seleccionada. Doy los detalles porque el número de consultas puede crecer. Por Markov exponencial cada consulta entrega al principio $\ge2L_q$ listas con probabilidad de fallo exponencialmente pequeña en $L_q$. Con probabilidad $1-o(1)$ ningún sitio ni etiqueta auxiliar aparece en más de $J_0$ listas seleccionadas, con $J_0$ constante suficientemente grande. Para cada uno basta sumar sobre $J_0$ opciones distintas, con coste $\le M^{-\alpha J_0}/J_0!$, y luego sobre los $\le 2M$ objetos.

Bajo ese tope el grafo de choques entre las listas seleccionadas tiene grado acotado. Si se pierden $L_q$ listas de una consulta, hay $\lfloor c_1 L_q\rfloor$ choques sin listas repetidas, cada uno tocando esa consulta, para un $c_1>0$ fijo, por elección codiciosa. Sin condicionar por el tope, la suma de los productos de probabilidades de los dos extremos sobre los posibles choques que la tocan es $O_{H_0}(L_q M^{-\alpha})$. Para $m=\lfloor c_1 L_q\rfloor$ choques disjuntos la probabilidad por unión está acotada por
\[
                         (O_{H_0}(L_q M^{-\alpha}))^m/m! .
\]
Es menor que cualquier potencia negativa de $M$. Esto se puede sumar en todas las consultas. Queda una selección con al menos $L_q$ listas en cada una. Se retienen exactamente esas cantidades. Esta segunda selección es una prueba de existencia con los datos del bloque ya fijos. No exige independencia de las listas originales. Para cada par, o par y restricción en el primer régimen, elijo una de las selecciones posibles por un orden fijo.

### 7.3. Hacer crecer el grado en todos los sitios usados

Reservo los primos de $M^{(a+b)/2}<p\le M^b$ salvo las dos semillas. Para la consulta de un par condiciono por las clases del bloque auxiliar y las semillas. La lista disjunta de §7.2 depende solo de estos datos. Los sucesos uniformes requeridos en §§6.4–7.2 se pueden formular con el bloque auxiliar solo y para cualquier dato de las dos semillas. Por tanto no se condiciona por elecciones de la reserva. Si alguna semilla es de la reserva, su primo se ha excluido de ella.

Para este par, las listas elegidas en conjunto tienen
\[
                m=O_{H_0}\!\left(\sum_{q\le Q} qL_q\right)
                    \le M^{2-3b+\epsilon+o(1)}
\]
sitios distintos. En el primer régimen solo se opera para una restricción cada vez. Retiro de la reserva todo primo que divida una diferencia no nula de dos de estos sitios. Son $O(m^2)=o(M^a)$ primos, de masa recíproca $o(1)$. Queda masa acotada por debajo por una constante positiva. Cada primo restante puede tocar a lo sumo uno de los sitios.

Revelo sitio por sitio los primos que aciertan, en orden consecutivo para los sitios de una lista. El total de primos que aciertan es una suma de indicadores independientes de esperanza $O(m)$, pues por primo la probabilidad es $m/p$. Que exceda $M^a/(\log M)^2$ tiene probabilidad menor que cualquier potencia negativa, por Markov exponencial. Hasta exceder ese umbral los primos aún libres tienen masa recíproca $\gg1$. Tras conocer los aciertos y fallos anteriores, son independientes y cada uno toca el sitio siguiente con probabilidad **al menos** $1/p$, pues solo se le han prohibido otros residuos. Con $L=\lfloor\sqrt{\log M}\rfloor$ los divido en $L$ partes de masa $\gg1/L$ por suma sucesiva, posible ya que cada sumando es $\le M^{-a}$. Con probabilidad al menos $(c_2/L)^L$ cada parte da un acierto. Así la probabilidad condicional de alcanzar $L$ en cada sitio de una lista es $\ge M^{-o(1)}$, por tener tamaño acotado.

Formalmente declaro éxitos los ensayos desde que se rebasa el umbral, y descuento al final la probabilidad de ese suceso. Si la cota condicional inferior es $u=M^{-o(1)}$, la esperanza condicional de la exponencial negativa del indicador de éxito es $\le1-(1-e^{-1})u$. Iterar y aplicar Markov garantiza al menos $uL_q/2$ éxitos salvo probabilidad exponencialmente pequeña en $uL_q$. Esto supera (16). La unión sobre un número polinómico de pares y consultas vale sin pedir independencia entre las respectivas selecciones de listas. Los testigos de grado en esta prueba son incluso distintos en todos los sitios de una selección, por la retirada de divisores. Queda demostrada la parte de los soportes del contraste.

## 8. Qué separa el peso y qué no se deduce del contraste

En las mismas clases independientes de §6, con probabilidad $1-o(1)$,
\[
   \sup_{i\ne j,\ R}
           \frac{M q^2}{k_i k_j}\sum_{r\in\mathcal V}\frac1{k_r}
                 \ll_{a,b} 1 .                                       \tag{22}
\]
Condiciono por las dos semillas y admito incluso las visitas en un sitio común. Para el primo visitante $p$, la esperanza ponderada es $F_p/M$, empleando las filas completas restringidas. Repito (18) con dos anclas en bloques diádicos $P<p\le2P$ de toda la franja. El caso $B(u)\ne0$ cuesta $O(P\log^2 M)$. En $B(u)=0$ una coordenada no nula múltiplo del paso aporta al sumar $O(M^{b-a}\log M)$ y la otra $O(M^{1-a})$. El coste por primo es $O(M^{b-a+1-2a}\log M)=o(1)$. Por tanto la suma de errores en las cuentas de residuos es $O(M^b\log^2 M)=o(N_iN_j)$ por $2-3b-2\delta>0$. El principal es $O(N_iN_j)$ por la masa recíproca. La suma ponderada es de variables condicionalmente independientes acotadas por $M^{b-1}$, con esperanza $O(N_iN_j/M)$. La escala de esa cota dividida por el máximo individual es $\gg M^{2-3b-2\delta}$. La cota exponencial superior, tras dividir las variables por su máximo y usar $e^x\le1+(e-1)x$ en $[0,1]$, admite la unión sobre todos los pares y restricciones.

También con probabilidad $1-o(1)$ hay en cada fila una proporción fija de sitios simples y
\[
                     \sum_{x\in X_i}(D(x)-1)^2=O(K_i) ,              \tag{23}
\]
donde $D(x)$ es el grado en las clases completas. Es [B-337 §8.2](../nucleo_rigido/informe.md). Dada la fila, en cada sitio las demás clases dan indicadores independientes con suma de esperanzas $\log(b/a)+o(1)$, segundo momento acotado y probabilidad de cero $\exp(-\log(b/a))+o(1)$. Se recorta el número de otras marcas en $5\log M$, sin efecto con alta probabilidad por la exponencial en todos los sitios. Cambiar una clase ajena modifica las sumas por fila en $O(\log M)$ al afectar a lo sumo dos sitios. Al revelar las clases los incrementos de esperanza condicional son centrados y acotados por $C\log M$. La cuerda de la exponencial da momento exponencial a parámetro $u$ de cada incremento $\le\cosh(u C\log M)\le\exp(u^2 C^2\log^2 M/2)$. Para una desviación de fracción fija de $K_i$ se obtiene probabilidad $\le2\exp(-c_3 K_i^2/(M^b\log^2 M))$, sumable en las filas. Así $|U|\gg M$ y los sitios de grado creciente solo aportan $o(K_i)$ incidencias en cada fila por (23).

Se puede fijar una única selección de marcas a posteriori tomando **todas** las incidencias de los sitios de grado $\ge\lfloor\sqrt{\log M}\rfloor$. Contiene todos los soportes del contraste y tiene masa $o(M)$. En cada $R$ el grupo de todas las etiquetas con esas marcas tiene **dimensión dos** por las bases de todos los pares. Su mínimo por sitio marcado está entre $\lfloor\sqrt{\log M}\rfloor$ y $O(\log M)$ por la exponencial en todos los sitios. Incluso cada fila en cada $R$ tiene con alta probabilidad al menos $K_{i,q,z}M^{-o(1)}$ de esas marcas. Para esto repito §7.3 en una sola fila, con ensayos de un sitio. No hay que retirar divisores de diferencias entre sus sitios, porque ninguna otra etiqueta puede acertar en dos de ellos. El número de sitios es $\le 2M^{1-a}=o(M^a/(\log M)^2)$, lo que basta para la prueba de revelación y permite la unión sobre todas las filas y restricciones. Pese a esa cota inferior, (23) prueba que la proporción respecto de la fila entera tiende a cero. La exigencia de conservar casi toda la fila es la que aquí falla. Por (6) y (22), (9) falla en este ejemplo para **cualquier** $\lambda\to\infty$ con $c>0$ fijo, incluso si se tolera cualquier tamaño de base y compresión múltiplo de $q$. En el contraste de §7 todas las auxiliares de la base proceden del bloque $T<p\le C_0 T$. Por ello se cumple incluso (5a) para pares de semillas por encima de ese bloque, que dejan fuera solo masa $O(M/\log M)$ de etiquetas. Los testigos del grado en la reserva no son etiquetas de las bases. Por (22), $\mathcal E_t(I)\ll(T_I/M)^t$ para todo $I$ y la suma de (15c) es $O(T_I^2\log(2Q)/M)$ uniformemente, sumando los $q$ términos de orden $T_I^2/(M q^2)$ para cada $q$. El ejemplo de dimensión dos resistente de [B-337 §8](../nucleo_rigido/informe.md) tiene probabilidad $1-o(1)$ en la misma ley, de modo que se pueden exigir además sus conclusiones en los dominios de aquel informe. No se ha supuesto resistencia de las solas marcas que participan en (16).

### 8.1. Contraste con la estructura de tres partes de §4.1

Se puede añadir a (16) un patrón por **cada** $9\le h\le H_0$, exigiendo también las entradas de §4.1, su coincidencia en la abscisa comprimida módulo $P$ y los filtros (13a), (13b) en **todos** los caminos iniciales. Para la disjunción simultánea en todos los $R$ de un mismo par uso aquí $\delta<3(b-a)/2$.

Tomo en la primera parte dos visitantes $A,B$ de ambas semillas y en la segunda dos etiquetas $C,D$ con ambos contactos en $A,B$. En la tercera tomo tres visitantes $E,F,G$ de $C,D$, y las aristas $EG,EF$ como en I. Para $h=9+l$ sustituyo $EF$ por el camino $E,H_1,\ldots,H_l,F$, añadiendo $G H_v$ por cada intermedia. Así todos los miembros de la tercera parte que tocan la segunda tienen dos entradas en ésta. El número de ecuaciones es $2h-2$.

Doy intervalos disjuntos a las aristas como en §6.2. Para las que usan solo $C,D$ y la tercera parte hago la misma especialización en $EF$, fijando cada intermedia por su segundo contacto con $G$. El rango garantiza la afinidad en $C,D$ y la tercera parte. Conocida una función afín común en $C,D$, las filas $A,B$ coinciden con ella en dos puntos cada una, y lo mismo vale entonces para las semillas. Se obtiene el rango total. Cada ecuación es indispensable para las semillas. Con éstas fijas en cero, al borrar una arista de las dos primeras etapas aún queda en la etiqueta afectada un contacto en cero y la otra etiqueta de su nivel es cero. La afinidad común que impone la parte posterior obliga a que ambas sean cero. Al borrar una arista de la última parte se conocen $C,D$ en cero. Si se pierde un contacto de $E$ o $G$ con ellas basta $EG$ y el otro contacto, y si se pierde uno de $F$ se propaga desde $E$ usando $G$. Si el borrado es en el camino se propaga desde ambos extremos, y si es un $G H_v$ los dos contactos consecutivos del camino fijan $H_v$. Esto trata también $l=0$ con las aristas directas.

En el bloque de §6.3 elijo $A,B$ con las dos visitas a las semillas. Para $C,D$ exijo en sus contactos con $A,B$ la misma clase $x'\equiv1\bmod P$, y para los encuentros de la última etapa, $x'\equiv2\bmod P$. Equivale en cada consulta a usar el módulo $qP$ en (18). El factor $P$ es fijo y las ventanas tienen tamaño proporcional a $M$, por lo que todas las cuentas de potencia siguen valiendo. Pongo $V_0=N_*^2/T$ y $W_0=N_*^3/T^2$, correspondientes a dos y tres anclas del bloque.

Al elegir $C$ o $D$ los residuos candidatos con (13a) simultáneamente en sus dos contactos conservan una fracción fija del principal en (18). En cada ventana, de longitud $m$ en la nueva progresión, las diferencias de índice respecto de un sitio fijo de la misma fila en $R$ recorren una progresión de paso $P$. Para un primo $p>50$ se tiene la proporción $1/p+O(1/m)$ de múltiplos. El peso medio de la suma de (13a) es como máximo $2/96+o(1)$ por ancla, con dos referencias por ancla. Para justificar el promedio en las opciones de visitantes, se aplica (18) con la clase de índices para cada divisibilidad y se suma con peso $1/p$, ahora para $50<p\le2M^{1-a}$. Si ese primo fuera el propio visitante o un paso de ancla no cabría en ese rango. La suma de los errores es $O(T\log^{m'+1} M)$ con $m'=2$ anclas, despreciable frente al principal. La cota vale tanto para las opciones como para su versión ponderada por el recíproco del paso visitante, con los errores divididos en orden por $T$ en esta última. Eliminar fallos de (13a) por las dos anclas cuesta a lo sumo la fracción $5/6+o(1)$.

Para $E,F,G$ se impone (13b) tanto en $C$ como en $D$. Los primos $\le50$ están resueltos por las dos clases de $x'$ elegidas. Entre los mayores solo hay que evitar clases para los divisores primos de cuatro productos de (13a), con suma de recíprocos $\le4/20$. Por unión y (18) aplicada a una condición de divisibilidad cada vez, se conserva una fracción fija del principal. Esta vez son $O(\log M)$ condiciones. Las pruebas uniformes de §6.4 siguen siendo de un número polinómico de consultas. En particular tampoco aquí se necesita estimar visitas simultáneas a cuatro anclas.

Elijo $E$ con dos anclas, $G$ con $C,D,E$, luego cada $H_v$ con $G$ y su anterior, y $F$ con $C,D$ y su anterior. Hay
\[
                            V^2 V_0^{l+3} W_0^2 M^{o(1)}
\]
listas. Fijar $A$ o $B$ cuesta un factor $\le M^{o(1)}/V$ y fijar cualquier otra auxiliar cuesta $\le M^{o(1)}/V_0$. Para $C,D,E$ se ve directamente y, fijado $G$, se empieza por ella en vez de $E$. Fijado $F$, si $l=0$ se eligen $E,G$ por sendas ternas. Si $l>0$ se eligen $G$ y luego $E$ con tres visitas para ésta y se cierra el camino con la terna de $H_l$. Con una intermedia fija, tomo $G$ con dos visitas y avanzo desde la intermedia en ambas direcciones, terminando en dos ternas para $E,F$ y omitiendo $EG$ en la cota superior.

El argumento de §7.2 vale de nuevo. Para una restricción basta $V_0\ge V$. Para todas, las dos primeras posiciones tienen el cobro por divisores y para las demás se usa
\[
                  \sum_{q\le Q} qL_q/V_0
                          \le M^{3a-3b+\epsilon+2\delta+o(1)}=o(1)
\]
tomando $\epsilon$ suficientemente pequeño. El grado se garantiza por §7.3. Si se desea (5), las auxiliares finales de §7.1 se añaden aparte. Así la estructura de niveles y los máximos comunes divisores de los caminos tampoco impiden el contraste sin peso.

## 9. El peso puede ser grande en todas las parejas de muchas semillas

Hay una segunda falsación que usa la libertad de **elegir** la clase de los visitantes. Está motivada por las filas señaladas de [B-330 §§3–5](../vecinos_fijos/informe.md). Doy la construcción porque aquí interesa el peso de los soportes completos, con orden de los pasos, y no basta conseguir muchas visitas de una terna.

Fijo
\[
            0<\sigma<a+b-1,\qquad
            0<\epsilon<\min(b-a,\ a+b-1-\sigma).
\]
Puedo reducir $\epsilon$ todo lo que haga falta. Señalo $\lfloor M^\sigma\rfloor$ semillas de primos entre $M^b/C_0$ y $M^b$, con clases **arbitrarias**. Hay una asignación de los demás primos con $|U|\gg M$ tal que cada sitio de cada semilla señalada tiene grado $\ge \lfloor M^\epsilon\rfloor$. Para **todos** los pares señalados y **todos** los $R$ se puede lograr en cada patrón de §6.2 una familia de
\[
              L'_q=\left\lfloor M^{2-2b-a+\epsilon}/q^2\right\rfloor
          \quad\text{bases, con peso}\quad
              \gg M^\epsilon\,\frac{k_i k_j}{M q^2}.                  \tag{24}
\]
El peso usa el visitante $r$ del cuadro de §7.1, con (4a) y las dos aristas a las semillas indispensables. Se tiene $d=q$ y, si se piden las ampliaciones de §7.1, también (5) y (5a). Exijo el mismo grado alto en todos los sitios usados.

Por par y restricción hay disjunción incluso entre patrones, tamaños y orientaciones. Para cualesquiera tres restricciones se obtiene disjunción simultánea con una pérdida de factor constante por §5.2, pues la cantidad de bases crece como potencia y los pesos de las auxiliares son comparables. Si $\epsilon+2\delta<b-a$ se puede imponer directamente la disjunción en todas las restricciones para el par. No se impone entre pares de semillas distintos. Por ejemplo se puede tomar
\[
      a=7/12,\quad b=43/72,\quad \delta=1/1000,\quad
      \sigma=4/25,\quad \epsilon=1/500.                               \tag{25}
\]
En efecto $e>19/7$ por la serie hasta $1/5!$ y todos los márgenes son estrictos.

### 9.1. Asignación sin reutilizar primos

Sigo la construcción de §7.1 en el bloque $T<p\le C_0 T$. Cada nueva elección consume un primo aún sin clase fijada. En todos los pares y restricciones se piden en total
\[
 O_{H_0}\!\left(M^{2\sigma}\sum_{q\le Q} qL'_q\right)
       \le M^{2\sigma+2-2b-a+\epsilon+o(1)}=o(T/\log M)
\]
etiquetas auxiliares. La exclusión de los primos ya usados, **incluso si depende de las elecciones previas**, deja $T J_m M^{o(1)}$ opciones en §6.4. En efecto, por (18) para las progresiones sin filtro, $F$ primos excluidos cuestan a lo sumo $O(F J_m+T\log^m M)$ candidatos. Aquí $F/T$ decrece como potencia y $J_m$ crece como potencia. Se conserva la cuenta aun cuando se pide la coprimalidad. Este uso de la suma de errores evita pagar el máximo de $F_p$ por cada primo ya usado.

Queda evitar sitios repetidos. Escribo $U_1=M^{1-b}/q$ y $N_*=M^{1-a}/q$. Las anclas cortas son las semillas, de longitud comparable con $U_1$, y las largas son las auxiliares anteriores, de longitud comparable con $N_*$. Para una lista en construcción sean $E$ los sitios prohibidos, los de las listas anteriores de ese par y restricción y las aristas ya colocadas de la lista actual. Hay $|E|=O_{H_0}(L'_q+1)$. Fijar que un nuevo encuentro sea en cierto $x\in E$ consume a lo sumo tantas opciones de visitante como sitios en una de las otras partes de ancla. En efecto, para otro encuentro $y$ se tiene $x\ne y$ por las ventanas y $p\mid x-y$, que determina a lo sumo un primo y un residuo.

| Partes de ancla de la consulta | Opciones antes de excluir sitios, salvo $M^{o(1)}$ | Máximo coste por sitio, salvo constantes |
|---|---:|---:|
| Dos cortas | $U_1^2$ | $U_1$ |
| Una corta y una larga | $U_1 N_*$ | $N_*$ |
| Dos cortas y una larga | $U_1^2N_*/T$ | $U_1$ |
| Una corta y dos largas | $U_1 N_*^2/T$ | $N_*$ |

Se ha permitido elegir la parte más corta entre las restantes. En la columna central se emplea $T J_m$ y se incluye la eventual pérdida subpolinómica del filtro. Las razones de coste total son, salvo factores $M^{o(1)}$,
\[
       O\big(|E|/U_1+|E|T/(U_1N_*)\big)
           \ll M^{1-a-b+\epsilon}+M^{a-b+\epsilon}=o(1).
\]
Los pisos son inocuos porque $L'_q$ crece uniformemente como potencia. Para disjunción en todas las restricciones del par se toma $|E|\le M^{2-2b-a+\epsilon+o(1)}$, pagando hasta $Q^2$ más. Basta entonces $\epsilon+2\delta<b-a$. Así la selección se completa de manera sucesiva. En cada paso se fija definitivamente la clase de la nueva etiqueta. El rango y (4a) dan las bases, y $p_r\ge T$ prueba el peso de (24).

También se pueden incluir los patrones de §8.1, con el visitante $A$ para el peso. Para las consultas con solo anclas largas las dos filas que se añaden al cuadro son $(N_*^2,N_*)$ y $(N_*^3/T,N_*)$, respectivamente para dos y tres anclas, con las columnas segunda y tercera del cuadro. Las dos razones de coste siguen acotadas por las mismas expresiones, pues $N_*\ge U_1$. Los filtros de §8.1 conservan una fracción fija y descartar los primos usados se acota con la cuenta sin filtros, como antes.

### 9.2. Grado y masa no señalada

El número de sitios a los que hay que dar grado creciente, contando también **todos** los de las semillas, es a lo sumo
\[
         M^{2\sigma+2-2b-a+\epsilon+o(1)}
                + M^{\sigma+1-b+o(1)} .
\]
Multiplicado por $M^\epsilon$ sigue siendo $o(T/\log M)$ por $\epsilon<a+b-1-\sigma$. Tomo en un bloque siguiente de primos comparables a $T$ otras $\lfloor M^\epsilon\rfloor$ etiquetas diferentes por sitio y les doy la clase de éste. Si se desea que cada testigo solo acierte en ese sitio entre los designados, se omiten los primos que dividan una diferencia con algún otro sitio designado. Para cada sitio son a lo sumo tantos como los demás sitios.

Queda libre una subfranja fija por encima de $a$, salvo las semillas, que tienen masa recíproca $o(1)$. Elegir uniformemente las clases restantes da con alta probabilidad una unión $\gg M$, por la misma prueba de sitios simples de §8 aplicada a esa subfranja sola. Incluso se puede mantener el contraste **sin peso** de §6 sobre todos los pares, usando un tercer bloque de primos comparables con $T$ y quitando de la reserva de §7.3 las semillas ya señaladas. Las cuentas de §6.4 condicionadas por las dos semillas de una consulta valen para sus clases arbitrarias. Los primos restantes de la reserva conservan masa recíproca positiva. Se puede aplicar el argumento de alta probabilidad a los tres requisitos simultáneos. (22) ya falla en las parejas señaladas.

Por tanto no basta probar que un solo par con (9) es imposible, ni sustituirlo por todos los pares de hasta $M^{4/25}$ semillas en (25), aun haciendo crecer el grado en las filas señaladas enteras. Esta construcción no asegura que los visitantes tengan esa propiedad en sus propias filas. Las semillas señaladas solo reúnen $O(M^{\sigma+1-b})=o(M)$ de masa. Una explicación de la unión escasa tendría que dar (10a) incluso **tras dejarlas fuera**.

## 10. Alcance para el #688 y siguiente paso

Por (15b), bastaría probar que para cada asignación y $M$ grande se puede encontrar un conjunto de etiquetas $I$ de masa $T_I\gg M$ con
\[
                         \mathcal E_3(I)=O(1)                         \tag{26}
\]
para las tres clases del módulo tres. También bastaría la versión con un solo factor y módulo uno. En ésta se pide que la suma de pesos máximos por parejas sea $O(T_I)$, pudiendo usar únicamente etiquetas de $I$ y auxiliares de paso menor que ambos pasos de las semillas. La potencia adicional de (15b) en tres clases se obtiene para **las mismas** dos semillas y los máximos no permiten reutilizar auxiliares entre esas tres pruebas. Otra cota suficiente sería $O(T_I\log Q)$ en (15c). Ninguna de las cotas superiores se ha demostrado para elecciones libres.

**Primer ensayo siguiente.** En el criterio de un factor fijaría un conjunto de etiquetas y un orden de sus pasos. En cada pareja elegida, para cada base óptima registraría la primera arista indispensable de una semilla y el otro sitio del visitante en la otra semilla. Cada visitante $r$ da pares de sitios de $X_r$ y las dos etiquetas de las semillas han de tener paso mayor que $p_r$. Para cada una de esas elecciones anotaría el número de prolongaciones distintas y disjuntas de (15d), pasando por las tres partes del registro. El primer recorte a contrastar sería quitar etiquetas de masa pequeña para acotar la **suma** de los pesos de esas elecciones, conservando el máximo compatible por par. Hay que utilizar las otras ecuaciones o la simultaneidad de los tres restos. Si se olvida que los soportes han de ser bases y se admite cualquier par de contactos, la suma de (6) sin restricciones de paso cuenta, poniendo $d_r(x)=D(x)-1$ en $X_r$,
\[
                \sum_r k_r^{-1}\!
                 \left[\left(\sum_{x\in X_r} d_r(x)\right)^2
                               -\sum_{x\in X_r}d_r(x)^2\right].       \tag{27}
\]
Esta identidad procede de los dos sitios distintos y de que ninguna ancla puede reaparecer en el segundo. No hay disjunción en esa expresión. (24) impide pasar de una estimación puntual uniforme del tamaño de (22) a la cota agregada. La prueba pendiente debe distinguir una familia excepcional de la repetición del exceso en todo subconjunto de masa fija. Una posibilidad precisa sería acotar por $O(T_I/q)$ el miembro izquierdo de (15d) para algún módulo permitido y algún $I$ de masa $\gg M$, usando la atenuación por las prolongaciones. Falta esa estimación incluso para $q=1$.

Finalmente, si se excluyera (10a) para una franja fija, por el mínimo finito de $|U|/M$ habría $\eta_0>0$ con $|U|/M\ge\eta_0-o(1)$ uniformemente. En el #688, en $[1,n]$ y corte fijo $\tau<1/e$, recorro los primos $n^\tau<p\le n$ en orden decreciente. Para $1/e<c<d<a/(1+a)$, la fila de $n^c<r\le n^d$ tiene longitud $M_r=n/r+O(1)$ y primer término $z_r$. Los primos $M_r^a<p\le M_r^b$ se tienen ya antes, pues $a(1-d)>d$. Cada uno cubre en los índices $1\le k\le M_r$ la clase $1+(z_p-z_r)r^{-1}\bmod p$ de su elección verdadera. La unión de las coincidencias con las filas anteriores descuenta cada sitio de grado $D_{\rm total}$ exactamente $(D_{\rm total}-1)_+$ veces. Por suma de recíprocos, la pérdida por $n$ sería al menos $\eta_0\log(d/c)-o(1)$. La capacidad es $(-\log \tau+o(1))n$. Se excluiría cada $\exp(-1-\eta_0\log(d/c))<\tau<1/e$ fijo, y por extensión a cortes mayores
\[
                   \limsup_n\varepsilon_n
                      \le\exp(-1-\eta_0\log(d/c))<1/e .
\]
Es la implicación condicional de B-337 (4). Sigue faltando la exclusión aritmética. No cambio la cota $1/e$, no obtengo $0{,}36$ y las dos preguntas del #688 quedan abiertas.

## 11. Evidencia entera y falsaciones finitas

El [programa](verificar.py) usa $M=10^6$, $a=7/12$, $b=43/72$. Enumerando hasta 4000, con $p^{12}>M^7$ y $p^{72}\le M^{43}$, hay 85 primos, de 3163 a 3823. Son ensayos de las identidades y de las condiciones locales. Ni el tamaño de $M$ ni los valores $q=2,3$ pretenden verificar el régimen asintótico de (25).

### 11.1. Las semillas del dictamen

Para $(3163,6),(3167,12)$, `ANTERIORES` reproduce por congruencias y por intersección directa las tres listas del [dictamen de B-353 §10](../../reviews/lectura_anclas353/informe.md). Hay 24 sitios distintos. El máximo común divisor es 6 en cada base. Los menores sin las dos primeras columnas son $582093216,49190976,426321792$ en valor absoluto. Dividiendo por $3163\cdot6^4$ quedan $142,12,104$, y después de la compresión local de (2), $g_{**}=71,4,4$.

En **otra asignación** con las mismas semillas, `NUEVAS` da cinco bases sin repetir ninguna auxiliar ni sitio entre ellas. Compruebo (19), las compresiones de (2), el rango por menores enteros y la indispensabilidad de las aristas por eliminación racional. En este último control al quitar una ecuación se mira el rango en las columnas auxiliares. Si es $2h-4$, la solución se proyecta inyectivamente al par y, por su dimensión tres, no se limita al plano afín.

| $(q,z)$ | Patrón | $h$ | $g/d^{h-1}$ | $g_{**}$ |
|---|---|---:|---:|---:|
| $(3,1)$ | I | 5 | 60 | 30 |
| $(3,2)$ | II | 5 | 2325 | 25 |
| $(3,3)$ | I | 7 | 17435 | 17435 |
| $(2,1)$ | II | 6 | 51858 | 67 |
| $(2,2)$ | I | 8 | 46430496 | 23215248 |

Fijo las tres auxiliares de `SINGULAR` y, entre los primos restantes, un testigo distinto para cada uno de los 52 sitios. Lo tomo el menor aún libre que no divida diferencias con los otros sitios. Se completan las clases restantes como en `preparar`. En la asignación completa hago la cuenta de §2.2 y separo la versión con (4a). No impongo el orden de pasos en esta tabla, ya que las semillas tienen los dos pasos más pequeños.

Para cada patrón indico, en orden, el número de bases válidas, el de listas singulares con las ocho incidencias, el máximo disjunto sin peso, el número de válidas que admiten (4a) con las ecuaciones indispensables y el máximo de peso disjunto multiplicado por $M$. El tercer dato admite $q\mid d$, y los dos últimos requieren $d=q$ por (4a). II′ intercambia las semillas. La columna conjunta da los **dos máximos por separado**, admitiendo mezclar patrones. Se exploran ambas decisiones de incluir o excluir cada base y se controlan las dos disjunciones.

| $(q,z)$ | $\#\mathcal V$ | I | II | II′ | Conjunta |
|---|---:|---|---|---|---|
| $(1,1)$ | 18 | 34, 2, 4, 21, 14822 | 18, 18, 6, 13, 14642 | 10, 3, 2, 7, 3677 | 6, 18361 |
| $(2,1)$ | 6 | 0, 0, 0, 0, 0 | 0, 0, 0, 0, 0 | 0, 0, 0, 0, 0 | 0, 0 |
| $(2,2)$ | 4 | 0, 0, 0, 0, 0 | 0, 2, 0, 0, 0 | 0, 0, 0, 0, 0 | 0, 0 |
| $(3,1)$ | 4 | 1, 0, 1, 0, 0 | 0, 1, 0, 0, 0 | 0, 0, 0, 0, 0 | 1, 0 |
| $(3,2)$ | 5 | 0, 0, 0, 0, 0 | 1, 1, 1, 1, 3593 | 0, 0, 0, 0, 0 | 1, 3593 |
| $(3,3)$ | 6 | 6, 0, 1, 5, 3701 | 4, 2, 1, 4, 3643 | 3, 0, 1, 3, 3643 | 1, 3701 |

En las dos clases de módulo dos hay bases mayores, aunque **no hay ninguna de cinco** en esta asignación y este par. En $(3,2)$, las auxiliares $(3719,920),(3259,2861),(3673,3043)$ dan en el orden de II los sitios
\[
          291002,\ 592241,\ 442826,\ 687251,\ 569927,\ 601742,\ 469514,\ 579704 .
\]
Son distintos, $d=3$ y el rango es siete. En cada lista de la tabla contrasto el determinante calculado con dos filas con el menor entero en índices.

En cinco ensayos separados las etiquetas de pasos $3463,3803,3677,3623,3643$ permiten ampliar las cinco bases del cuadro anterior de $g_{**}$, respectivamente, para que $d_i=d_j=q$. Se verifica que las dos primeras ecuaciones siguen siendo indispensables y las dos nuevas no lo son. Estos ensayos no exigen disjunción entre las ampliaciones. Para el filtro (19) recorro 404 combinaciones de los datos de las listas y el primo candidato de $B$ con tres anclas. Hay 76 residuos comunes en las filas enteras restringidas, de los que 42 satisfacen el filtro. Se comparan la cuenta directa y la suma con signos de Möbius.

### 11.2. Orden estricto y caminos que atestiguan el módulo

Con las dos semillas $(3821,6),(3823,12)$, `CON_ORDEN` construye **otra** asignación completa. Para los mismos cinco $(q,z)$ del primer cuadro se toman en orden I, II, I, II, II de tamaños $5,5,6,6,7$ antes de ampliar. En las cinco se verifica (4a) en el camino de §7.1, con pesos multiplicados por $M$ iguales a $3631,3659,3571,3581,3539$. Para los 578 posibles índices de salida distintos del de entrada en la fila $v$ compruebo la equivalencia del doble filtro y los dos máximos comunes divisores de (4a). Se rechazan 336 y pasan 242. Todos los pasos auxiliares son menores que los dos iniciales. Se añade una visita doble por base para $d_i=d_j=q$ y diámetros de al menos $k_i/300,k_j/300$. Se comprueba la indispensabilidad de todas las ecuaciones originales incluso en la base ampliada. Entre las cinco ampliadas hay 58 sitios sin repetición, con un testigo adicional diferente por sitio. El grado mínimo en esos sitios es tres y tampoco se repiten etiquetas salvo las semillas.

En un tercer ensayo nuevo, `capas` usa esas mismas semillas grandes con **otras clases auxiliares** para los cuatro patrones de §8.1 con $h=9,10,11,12$, en $q=2,z=1$. Se comparten los niveles iniciales y se comprueba cada base por separado. Se toma la congruencia auxiliar de los niveles solo módulo 2 en abscisa comprimida, con las entradas en $1\bmod4$ y la última parte en $3\bmod4$ en abscisa original. La condición (13a) se mantiene con el 50 original. Las dos igualdades de (4a) se comprueban en cada camino entre las tres partes, todas las ecuaciones son indispensables y los $g_{**}$ son $725760,36368640,11934720,931815360$. Se da grado al menos tres a los 31 sitios distintos. Para el primer visitante se registran 12 parejas distintas de prolongación en estas cuatro bases con dos disjuntas. En el conjunto de sus ocho etiquetas, al retener cada una con probabilidad $1/4$, la probabilidad de conservar al menos una pareja de la lista es $23569/65536$ por enumeración de los 256 subconjuntos. Es un ensayo de la cota de unión de (15d), sin exigir que se conserve el resto de la base ni afirmar que sean todas las parejas posibles.

### 11.3. Otros controles y alteraciones

* Para §3.3 se ensaya el plano de Fano con siete etiquetas, $\lambda=1$ y dos órdenes en los 128 subconjuntos. Hay 16 núcleos viables incluido el vacío y 42 casos de destino común en dos sitios distintos que falló al entrar en su propio prefijo. Compruebo el carácter máximo por inclusión y la poda de las fallidas.
* Para §§4.1–4.3 se comprueba la fracción exacta $\prod_{p\le50}(1-1/p)=1605264998400/11573306655157$, los márgenes de los dos filtros, 876 cobros con tope variable y la búsqueda de índices coprimos desde tres orígenes en 503 posiciones. El mínimo del número de opciones del último ensayo es 183.
* En $\mathbb F_3^4$ se toman las cuatro listas unitarias de coordenadas y se omiten las direcciones compartidas. Son 81 etiquetas y 432 rectas distintas. Se contrasta (15) para todos los subconjuntos de factores, con proyección normalizada a uno. Tras quitar los visitantes de sitio común quedan $1458,648,162,0$ pares ordenados distintos con coincidencias en las restricciones pedidas, para una, dos, tres y cuatro respectivamente, cualquiera que sea su elección.
* En (25) se comprueban con fracciones seis márgenes, en particular $\rho_3-6\delta=11/2250$ y $b-a-\epsilon-2\delta=89/9000$. También se controlan las dimensiones de §5.3 para $s=7,11,101$.
* `--self-test` ejecuta primero los ensayos correctos. Después altera por separado el máximo común divisor, su potencia, la compresión local, la supresión de una arista, un testigo, el determinante, el signo de (3), la disjunción, la necesidad de una arista añadida, el doble filtro, la congruencia comprimida, el exponente del muestreo, el conjunto permitido de destinos, la inclusión y exclusión, la diagonal, el cobro y la cuarta restricción. Cada alteración debe producir la causa esperada.

## 12. Relevo y reproducción

**Codex, producción B-358, lote 263, 28 de diciembre de 2026 UTC.** Clave `807685452fb93dda92b750e30b9d9938b9dd71bf248ed91889bdbd4c7f938d3d`. Base de reserva `c037ced9abb754b4e2d99ea25e410a8ff5ee1b2c`. Copia de trabajo `r20/bases_comprimidas`, cabeza `17191eedad1ade3bf59596c512ca5bb53532efae`. Ambas en versiones 155/15/325, con solo las reservas añadidas al catálogo en la copia. Sin remoto configurado.

Cotejé `main` local al principio en `14c83ccda34e72e2610ef3837b91de3a3363772e`, 155/15/326. Durante el trabajo comprobé `7cda516692b8557231b4db38d80004b8e47dd8bc`, 158/15/328, y `662e918540eba93e2561d31caae5e376f4aaa6e2`, 159/15/329. En las comprobaciones de entrega a las 05:54 UTC estaba en `f9965884231f6586a285da5412932bec038512a1`, 159/15/330. En todos estos cotejos con `git show` la ficha B-358 y las huellas de las fuentes de la tabla siguiente coinciden con la copia. Los cambios de estado no alteran las premisas empleadas. En particular B-359 trata segmentos con varios pasos por etiqueta y sus ecuaciones parciales, distintas de las de las filas completas usadas aquí.

### 12.1. Fuentes

Leí `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, el estado, el obstáculo, la ficha, los relevos y la evidencia pertinente. La lectura del catálogo general, el diario, los intentos históricos y los antecedentes indirectos fue dirigida. La dependencia central es B-353 §§2–6 y 10, en particular las dos estimaciones (3), (17) para las etiquetas verticales y la cuenta de puntos no verticales de §10.4. Reconstruí el apéndice B del dictamen y sus ejemplos de §10. Para la reducción del problema y el contraste de clases independientes usé B-337 §§1–3, 8–9, el alcance de su segunda selección y el de B-353. La prueba interna de (15b) no precisa suponer la selección global. Para (18) usé B-330 §4 y B-337 §8.1. Consulté parcialmente B-333 y las revisiones anteriores, el argumento por menores y el apéndice de B-218, y B-241 §§3.1–3.2 con sus revisiones, retomados en B-353. La lectura de B-359 se limita al cotejo de alcance con la referencia local. No usé fuentes externas. Las **siete primeras** huellas están fijadas en la ficha.

| Fuente | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/anclas_rigidas/alcance.md` | `57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c` |
| `research/packets/anclas_rigidas/informe.md` | `811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429` |
| `research/reviews/lectura_anclas353/informe.md` | `bea887ddb474df52885ad5e5106049a86bdd00cf06433d4e75f2261e74fbd11d` |
| `research/packets/nucleo_rigido/alcance.md` | `8784b79a020a4a77c3e39b754fac52a867f7dc40724619fa0fdb72844c440e00` |
| `research/packets/nucleo_rigido/informe.md` | `4019ebbb555a11b634467cd282e20577d0d7ca0ddcf4ad82e02005f1e5364eaf` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/rectas_digitos/informe.md` | `f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |
| `research/reviews/lectura_rigidez337/informe.md` | `bebea827d8971bbf8683b2814fce30651fe1199f8e45d799670566df9c1831e2` |
| `research/reviews/lectura_rectas333/informe.md` | `2d796eb9ae13890f6d29d1d72e521a1a072e784b06264eb327929e579dd30a64` |
| `research/packets/incidencias_altas/informe.md` | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| `research/reviews/lectura_incidencias/informe.md` | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| `research/packets/curvatura/informe.md` | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |
| `research/reviews/lectura_curvatura/informe.md` | `24c30ab53861012353f361935f6d0af88c0f350988f29383af2622fb0deb495c` |

### 12.2. Programas y controles

Trabajé en Linux x86-64, Python 3.12.14 y Git 2.56.1. Ejecuté los once controles de B-353 §12.2, el del dictamen de B-353, el de B-330 y el de esta entrega. Las tres rutas exigidas por la ficha son las primeras. Para cada ruta ejecuté las cuatro órdenes siguientes desde la raíz con `PYTHONDONTWRITEBYTECODE=1`.

```sh
python3 RUTA
python3 -O RUTA
python3 RUTA --self-test
python3 -O RUTA --self-test
```

En `subprocess.run` puse `timeout=6` y capturé las dos salidas. En el hijo fijé `RLIMIT_CPU` a 6 segundos y `RLIMIT_AS` a 2 000 000 000 bytes con `resource.setrlimit`. Las 56 ejecuciones dieron el código y marcador esperados, 0 con `CONTROL_OK` o 10 con `VIOLATION:` en la modalidad adversa, sin salida de error. Para cada programa y modalidad las salidas estándar coincidieron byte por byte con y sin `-O`. En la reproducción de las versiones indicadas, el máximo de pared por proceso fue inferior a 2,6 segundos, y para el programa de esta entrega inferior a 1,6 segundos. El máximo de uso residente de los hijos fue 52 840 KiB.

| Programa | SHA-256 |
|---|---|
| `research/packets/anclas_rigidas/verificar.py` | `08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6` |
| `research/packets/nucleo_rigido/verificar.py` | `9a54d34e0760ff19b8ad2b7b5a4b1708fe5051aac7c7fd39e517cdbd9dd3696e` |
| `research/packets/rectas_digitos/verificar.py` | `210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f` |
| `research/packets/umbral_filas/verificar.py` | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` |
| `research/packets/incidencias_altas/verificar.py` | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` |
| `research/packets/curvatura/verificar.py` | `c74fc50bc15f528ee0d5b51ef43e0b6472a5f743c32a9d4cbe2c4ce83e54464e` |
| `research/reviews/lectura_rigidez337/control.py` | `3578010ba359468d2f29008d85fda0a2cb4ba1b853174e87b2d3c2942baf9a8f` |
| `research/reviews/lectura_rectas333/control.py` | `e5f8328346b01b12a1b98d70bb8c0bea008b77c5aacb7170ed5aa10ecd63b847` |
| `research/reviews/lectura_septima/control.py` | `69f7bf08aa6ada8b833090eb0f47c9dbb92303b1abcc6ec6daf03de175bd4f86` |
| `research/reviews/lectura_incidencias/control.py` | `51645caa863389b744a5a16978b1408e0ebde6891440f9a1b12bdc0862d617a2` |
| `research/reviews/lectura_curvatura/control.py` | `d4123eb4efb7e34450de11f0efc098b4558c5271355f10da2422fad8b9dde8f9` |
| `research/reviews/lectura_anclas353/control.py` | `3aae80689370c6847b514616e2230d3f4efc8da3fd7695ee56e778e1c5f5545b` |
| `research/packets/vecinos_fijos/verificar.py` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` |
| `research/packets/bases_comprimidas/verificar.py` | `b59c6d6721f37c254aec0f85454993ebd49a6f54d8ec956ebfe24b196a690bb4` |

Las dos salidas de `bases_comprimidas/verificar.py` tienen SHA-256 `32f20dc9e08ba8cbe7dd388623014c1fb4abd1929f3e98914455a4f80b80ef9a` y `49f43681f28f36b2de00c4aa2193158aa67f7ea5ce4b5963968f0162ad66e453`, respectivamente, incluido el salto de línea final.

```text
CONTROL_OK ((24, (142, 12, 104), (71, 4, 4)), (52, (60, 2325, 17435, 51858, 46430496), (30, 25, 17435, 67, 23215248))) ((18, (34, 2, 4, 21, 14822), (18, 18, 6, 13, 14642), (10, 3, 2, 7, 3677), (6, 18361)), (6, (0, 0, 0, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 0, 0), (0, 0)), (4, (0, 0, 0, 0, 0), (0, 2, 0, 0, 0), (0, 0, 0, 0, 0), (0, 0)), (4, (1, 0, 1, 0, 0), (0, 1, 0, 0, 0), (0, 0, 0, 0, 0), (1, 0)), (5, (0, 0, 0, 0, 0), (1, 1, 1, 1, 3593), (0, 0, 0, 0, 0), (1, 3593)), (6, (6, 0, 1, 5, 3701), (4, 2, 1, 4, 3643), (3, 0, 1, 3, 3643), (1, 3701))) (3463, 3803, 3677, 3623, 3643) (58, 3, (3631, 3659, 3571, 3581, 3539), (336, 242)) 1605264998400/11573306655157 (31, (725760, 36368640, 11934720, 931815360), 12, 2, '23569/65536') (16, 256, 42) (404, 76, 42) (81, 432, (1458, 648, 162, 0)) (876, 183) ('11/2250', '89/9000', '167/9000', '49/4500', '61/375', '11/72')
VIOLATION: máxima, potencia, local, arista, testigo, grafo, signo, disjunción, añadida, doble, comprimida, muestreo, prefijo, inclusión, diagonal, cobro, cuatro
```

Pasaron `git diff --check` y `python3 tools/check_public.py` en la copia asignada, con 3137 archivos, 531 módulos, 327 lemas y objetivos, 216 investigaciones y cinco reservas. Para los dos ficheros nuevos se comprueban además los blancos por `git diff --no-index --check /dev/null RUTA`, cuyo código 1 por diferencia de contenido no trae diagnósticos. El control `python3 tools/verification/packet_gate.py check --packet-dir research/packets/bases_comprimidas --allow-no-receipt --strict-warnings` pasa sin errores ni avisos en la inspección del verificador, sin recibo ni manifiesto de constantes en este encargo. No ejecuté Lean. Los ensayos finitos no verifican los pasos asintóticos. La prueba escrita, en particular los dos filtros y el cobro del peso, queda pendiente de revisión independiente. El obstáculo aritmético y el primer ensayo siguiente se precisan en §10.
