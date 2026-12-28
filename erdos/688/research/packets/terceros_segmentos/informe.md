# B-373 · Terceros segmentos y los índices de las tres visitas

Codex, producción de `terceros_segmentos`, lote 290, 28 de diciembre de 2026 UTC. Base de reserva `5c0167db11da6a3246f19b319959dc950a832c21`, cabeza de trabajo `8d876b2cb373b3cf64eff1d71901de0f3a483f51`, rama `r20/terceros_segmentos`, versiones 170/15/354. Prueba escrita de autor y comprobaciones finitas. Pendiente de revisión independiente.

**Resultado.** En el grafo $A$ de [B-365](../segmentos_propios/informe.md) se puede bajar el tope de $O(M^{0.0011})$ de §12.2 a **cero** en todas las aristas a la vez. Vale incluso si se admiten terceras etiquetas inactivas y se permite cualquier recta del plano levantado con al menos $M^{0.178}$ puntos de la gráfica. Se conserva la selección de B-365 §§1–10, con el mismo par de parámetros para los dos grafos y con la información auxiliar que requiere el rango. Para los otros pasos de los extremos obtengo una exclusión con una condición adicional sobre uno de los contactos.

Estudio por separado lo que significan las dos primeras divisibilidades que propone ensayar el [dictamen de B-365 §9](../../reviews/lectura_segmentos365/informe.md).

* En la misma selección hay en cada arista $\gg H_pH_q$ primos activos distintos que **admitirían**, cada uno, un residuo para cumplir esas dos divisibilidades. Es el orden máximo de parejas de posiciones en los dos segmentos. Esos residuos dependen de la arista. La conclusión sobre el cero usa los residuos originales.
* Construyo también familias auténticas, sin la hipótesis de unión escasa. En $\asymp M^{0.1641}/\log M$ aristas disjuntas se puede realizar simultáneamente esa cantidad de terceros contactos dobles o suprimirlos todos, manteniendo muchos contactos activos en **cada** sitio de las etiquetas extremas y factores distintos en las aristas seleccionadas en ellas. En las dos opciones hay cero terceros segmentos comunes en las aristas indicadas, aun usando los pasos auxiliares en los extremos.

En §7.4 extiendo la selección a $L_*=M/|U|$ sin cambiar la franja de factores. En §9 fuerzo ciclos de cuatro etiquetas con dos pares de visitas en segmentos y dos diferencias pequeñas de niveles, todos en grupos grandes.

El primer intento fue forzar el cierre de un triángulo en tres sitios distintos de un grupo grande. Como falsación busqué qué libertad deja el residuo de la tercera etiqueta al imponer las dos primeras divisibilidades. El criterio de parada era excluir la sucesión escasa o demostrar un primer impedimento cuantitativo con los índices auténticos. Los resultados separan el coste de las tres condiciones. **Falta excluir la sucesión escasa** o hacer otro descuento uniforme. En §10 detallo el efecto que tendría sobre $1/e$.

## 1. Enunciados precisos

Los decimales son racionales exactos. Los multiplicadores $t,t',u$ de los pasos y los índices de visitas son enteros. Para $M$ entero tendiendo a infinito pongo
\[
 a=0.582,\quad b=0.5821,\quad I=[1,M]\cap\mathbb Z,\quad
 \mathcal P=\{p\ \text{primo}: M^a<p\le M^b\},\quad
 K_p=M/p,\quad H_p=\sqrt{K_p},\quad
 H_-=M^{0.20895},\quad H_+=M^{0.209}.
\]
Hay **una** clase $X_p=I\cap(c_p+p\mathbb Z)$ con $1\le c_p\le p$ por primo. Sus sitios son todos los $K_p+O(1)$ enteros de esa clase en $I$. Puesto que $pq>M$, dos etiquetas distintas comparten a lo sumo un sitio $x_{pq}$. Sean $U=\bigcup X_p$, $d(x)$ la cantidad de etiquetas en $x$, $J=\sum_x\binom{d(x)}2$,
\[
 L=\left\lfloor\min(M^{0.0001},\sqrt{M/|U|})\right\rfloor,\quad
 Y(x)=\lfloor\theta x+\rho\rfloor,\quad Z(x)=(x,Y(x)),\quad
 f_x=\{\theta x+\rho\},\quad
 \Phi(u,v)=(u/\sqrt M,\sqrt M(v-\theta u)).
\]
Uso la norma máxima y $\theta,\rho\in[0,1)$. La etiqueta activa tiene una dirección primaria primitiva
\[
 v_p=(s_p,h_p),\quad s_p=pt_p,\quad H_p\le t_p<2H_p,\quad
 0<h_p<s_p,\quad |\theta-h_p/s_p|\le c/M,\quad c=1/1000 .
 \tag{1}
\]
Es única por la separación $\ge1/(pt_pt'_p)>1/(4M)$ para dos fracciones reducidas distintas. En B-365 §3 se añaden $v'_p=(pu,k)$ y $v_p+v'_p$ con $100t_p\le u<103t_p$, $t_pk-h_pu=1$ y $p\nmid k(k+h_p)$. Las tres son primitivas y están entre las direcciones
\[
 v=(pt,h),\qquad H_p\le t\le 300H_p,\qquad
 0<h<pt,\qquad |\theta-h/(pt)|\le 1/M .
 \tag{2}
\]
Tienen $\|\Phi(v)\|\ll\sqrt p$. En las tres de B-365, por $|\theta-h/(pt)|\le0.011/M$, en cada sitio seguro $0.02\le f_x\le0.98$ se levanta recta **toda** la clase de $x$ módulo $pt$ en $I$. Esta clase es un segmento de $X_p$. Para una dirección general de (2) solo consideraré los trozos de recta que sí se levantan.

En una arista $pq$ de $A$ usamos
\[
 (s_p,s_q)=1,\quad D_{pq}=\sqrt{pq},\quad
 d_{pq}=|\det(v_p,v_q)|\in[cD_{pq}/4,cD_{pq}/2],\quad
 M^{0.581}<\ell_{pq}\le M^{0.5815},\quad
 \ell_{pq}\text{ primo},\quad \ell_{pq}\mid d_{pq}.
 \tag{3}
\]
Es el dominio de (13) de B-365. El primo es único, $d_{pq}/\ell_{pq}\le M^{0.0011}$ y los factores elegidos son distintos en **toda** una etiqueta.

Para $r$ distinto de ambos sean, cuando existen,
\[
 x=x_{pq},\quad y=x_{pr},\quad z=x_{qr}.
\]
En adelante exijo que $x,y,z$ sean **tres sitios distintos**, también en las cotas superiores. Defino los índices y la altura
\[
 \xi=(y-x)/p,\qquad \eta=(z-x)/q,\qquad \kappa=(y-z)/r,\qquad
 p\xi-q\eta=r\kappa,\quad
 g=(\xi,\eta,\kappa),\quad B_*=\max(|\xi|,|\eta|,|\kappa|)/g .
 \tag{4}
\]
El máximo común divisor es positivo. Las dos primeras divisibilidades del ensayo son $t_p\mid\xi,\ t_q\mid\eta$. La tercera es $t_r\mid\kappa$ si $r$ es activa.

**Teorema 1.** Supóngase $|U|=o(M)$. Se pueden elegir los dos parámetros comunes y $A\subseteq G$ de B-365 §§1–10 con las propiedades adicionales siguientes en **cada** arista $pq$ de $A$.

1. Si en $p,q$ se encuentran vectores enteros $v=(pt,h),v'=(qt',h')$, $t,t'\ge1$, con
\[
 \|\Phi(v)\|\le M^{0.001}\sqrt p,\quad
 \|\Phi(v')\|\le M^{0.001}\sqrt q,\qquad
 \left|\det(v,Z(y)-Z(x))/p\right|,\quad
 \left|\det(v',Z(z)-Z(x))/q\right|\le M^{0.001},
 \tag{5}
\]
entonces $B_*>M^{0.243}$ y $g<M^{0.175}$. Esto incluye varios niveles en vez del solo segmento por $x$.
2. Si se cumplen las dos primeras divisibilidades, la dirección primitiva $V$ de $Z(y)-Z(z)$ cumple $\|\Phi(V)\|>M^{0.323}$. La recta contiene menos de $M^{0.178}$ puntos de $Z(I)$. Queda excluido todo tercer segmento común de las tres direcciones de B-365. Aquí $r$ recorre **todos** los primos de la franja, sin exigir aristas adicionales del grafo ni pertenencia al mismo grupo.
3. En lugar de los segmentos primarios por $x$ permítanse dos rectas por $Z(x)$ en direcciones primitivas de (2), que contengan $Z(y),Z(z)$ respectivamente. Para cada $p$ se puede prefijar antes de elegir $\theta,\rho$ una lista $\mathcal S_p$ de a lo sumo $M^{0.438}$ etiquetas. Si $r\in\mathcal S_p\cup\mathcal S_q$, entonces $\|\Phi(V)\|>M^{0.30}$. Se pueden incluir en cada lista todos los vecinos del grafo previo de B-365 §4.1 y todos los vecinos en sitios de $d\le M^{0.019}$. Así se cubren las nueve parejas de direcciones si al menos otro de los dos contactos es una arista de $A$ o tiene ese grado acotado.
4. El número de $r$ que cumplen las **dos primeras divisibilidades con las clases originales** es $\le M^{0.084}$ por arista. Si se piden los otros dos contactos en el grafo previo, la cota es $O(L\log M)$.

**Teorema 2.** En la misma elección se puede pedir además que para cada arista de $A$ haya $\gg H_pH_q$ etiquetas **activas** $r\ne p,q$ con
\[
  \nu H_p\le i<2\nu H_p,\qquad
  \nu H_q\le j<2\nu H_q,\qquad (i,j)=1,\qquad
  r\mid i s_p-j s_q,\qquad \nu=1/100 .
  \tag{6}
\]
Cada tal $r$ tiene una pareja única de esos índices y, si se le asigna la clase de $x+i s_p$, cumple las dos primeras divisibilidades con ambas visitas seguras. Para esos índices es imposible la tercera, incluso con ese cambio de clase. El teorema **no** asegura que el residuo elegido inicialmente para $r$ sea el requerido por (6).

**Teorema 3.** Para todo $M$ suficientemente grande hay $\theta,\rho$ comunes y $\asymp M^{0.1641}/\log M$ parejas disjuntas de etiquetas activas que cumplen (3), con sitios centrales seguros y listas disjuntas de $\gg H_pH_q$ candidatos activos de (6). Se pueden elegir las clases de **toda** la franja de modo que en cada pareja los terceros primos con las dos primeras divisibilidades sean exactamente el subconjunto de su lista que se prescriba. Cada sitio de cada etiqueta extrema tiene $\gg L_0$ contactos activos, $L_0=\lfloor M^{0.0001}\rfloor$. Se puede marcar un grafo de contactos seguros con (3), factores distintos en cada etiqueta, grados por incidencia usada entre $\gamma L_0$ y $L_0$ con $\gamma>0$ fijo y muchos sitios por etiqueta extrema, como se precisa en §8.3. El grafo usa $\asymp M^b/\log M$ etiquetas. Aun admitiendo direcciones primitivas de (2) en los tres lados, no hay triángulo de tres sitios distintos sobre ninguna de las parejas señaladas. La construcción tiene $|U|\gg M$. Las etiquetas auxiliares del grafo pueden intervenir en un solo sitio. Esta diferencia con el sistema completo de B-365 es esencial.

## 2. Un recorte para los vecinos auténticos

Aquí y en §§3–5 las clases son arbitrarias. Llamo grande al sitio con $d(x)>\sqrt M$. Hay $O(M^{b-1/2})$ sitios grandes. En efecto, si son $h$ y suman $T$ incidencias, por Cauchy en las etiquetas y unicidad de la etiqueta común a dos sitios,
\[
 T^2\le |\mathcal P|(T+h(h-1)).
\]
Como $T>h\sqrt M$ y $|\mathcal P|\le M^b$, se sigue la cota. Para una arista fija hay por tanto $O(M^{2b-1})$ etiquetas $r$ de (4) con $y,z$ ambos grandes. Cada par de sitios determina a lo sumo una.

**Lema 4.** Salvo $O(M^{0.5809})$ etiquetas $p$, hay a lo sumo $M^{0.501}$ vecinas $r$ de $p$ con $d(x_{pr})\le\sqrt M$.

Adapto el método de [B-241 §§3–4](../curvatura/informe.md) a una sola franja, multiplicando las filas por sus traslaciones. Esta prueba incluye la cuenta de las rectas, para la que importa conservar el sitio verdadero.

Pongo $B=\lceil M^{0.501}\rceil$, $R=\lceil M^{0.4994}\rceil$. En cada $p$ con al menos $B$ de esas vecinas fijo $B$ de ellas y escribo $x_{pr}=c_p+j_rp$. Formo los puntos
\[
 (X,Y)=(p,c_p+jp),\qquad 0\le j<\lfloor M^{0.4179}\rfloor .
\]
Son distintos, de coordenadas $O(M)$. Cada punto tiene $B$ marcas distintas, a lo sumo una por primo, de la forma
\[
 (r,l),\qquad l=j_r-j,\quad |l|\le2M^{0.418},\quad
                     r\mid Y+lX-c_r .
\]
Hay $O(M^{1.0001})$ marcas posibles en total. Voy a probar que hay $O(R^2)$ puntos. Dividiendo por el número de traslaciones se obtiene el lema.

### 2.1. Determinantes

Sea $H(k)=\binom{k+2}2$ para $k\ge0$, cero en otro caso. Considero dos tipos de matrices cuadradas de evaluación de monomios sobre los puntos.

* En el plano uso grado $\le R$, orden $N=H(R)$ y $D=R+1$.
* Sobre una curva de polinomio irreducible racional, entero primitivo, $F$ de grado $d\le R$, uso grado $\le4R$ y orden $N=H(4R)-H(4R-d)$, con $D=d$. En cada punto admitido retiro las marcas para las que $Y+lX-c_r$ divide a $F$ módulo $r$. Exijo que queden al menos $B/2$ marcas por punto.

En ambos casos es imposible un determinante $\Delta\ne0$. Si $v_{r,l}$ filas tienen una marca, la contribución a la valoración en $r$ es al menos $v_{r,l}^2/(2D)-v_{r,l}/2$, en el sentido de que se pueden sumar estas cotas para el mismo $r$. Para recordarlo, homogeneizo con $Z$ y filtro las formas del grado indicado por múltiplos de $(Y+lX-c_rZ)^i$, en su caso en el cociente por la homogeneización de $F$ módulo $r$. La multiplicación por esa potencia es inyectiva en el cociente desde el grado inferior por coprimalidad. La dimensión es $H(k)$ o $H(k)-H(k-d)$ en grado $k$, incluso si baja el grado afín, por primitividad. Hay a lo sumo $D$ posiciones por nivel en una base adaptada. Se levantan las columnas como múltiplos enteros de la potencia correspondiente y se completa en su caso con múltiplos de $F$, de evaluación cero. El cambio en el espacio completo tiene determinante unidad en $r$. Al deshacerlo se deduce para cualquier menor de orden $v=v_{r,l}$ sobre esas filas una valoración al menos $\sum_{i=0}^{v-1}\lfloor i/D\rfloor\ge v^2/(2D)-v/2$. La expansión de Laplace por bloques de filas disjuntas para el mismo $r$ da la afirmación.

Como $\log_M r\ge a$ y las sumas de pisos son no negativas, de $\log_M|\Delta|\ll NR$ se sigue por Cauchy
\[
  B^2/M^{1.0001}\ll D(R+B)/N\ll 1+B/R.
\]
El exponente de la izquierda es $0.0019$ y el de la derecha $0.0016$, imposible. La cota superior para $\Delta$ usa solo la expansión del determinante y las alturas de los puntos.

### 2.2. Curvas con marcas

Por el caso del plano todos los puntos yacen sobre un polinomio no nulo de grado $\le R$. Lo factorizo sobre los racionales y asigno cada punto a un factor que lo contiene. Basta acotar por $100Rd$ los puntos asignados a cada factor $F$ de grado $d$, pues $\sum d\le R$. Supóngase que hay más.

Uso la cota de intersección sobre los racionales de B-241 §3.1. Para polinomios coprimos de grados $d,k$ hay a lo sumo $dk$ puntos racionales comunes. Se obtiene separando las primeras coordenadas de una lista finita con un cambio lineal racional genérico y usando el resultante de grado a lo sumo $dk$. En particular, sobre más de $4Rd$ puntos de $F$ se alcanza el rango $H(4R)-H(4R-d)$, pues un polinomio adicional que se anule daría una intersección excesiva.

Si $d\ge2$ necesitamos altura de $F$ a lo sumo $M^{O(d)}$. En grado $4d$, con $J'=H(4d)$ monomios, el rango $m$ de las evaluaciones es a lo sumo $J'-H(3d)$, así $m/(J'-m)\le7/9$. Comparando los polinomios con coeficientes de $0$ a $T=\lfloor M^{100d}\rfloor$ con los vectores enteros de sus evaluaciones en $m$ filas independientes, hay colisión, pues $(3J'(2M)^{4d})^m<(T+1)^{J'-m}$. La diferencia no nula $A$ es divisible por $F$ por la cuenta de puntos y $A=FC$ con $C$ entero por Gauss. Como en B-241 §3.2, la medida univariante $\mathcal M(f)=|c_f|\prod_\alpha\max(1,|\alpha|)$ para $f=c_f\prod_\alpha(X-\alpha)$ es multiplicativa, está acotada por el máximo en el círculo unidad y domina los coeficientes salvo factor $2^{\deg f}$. La cota por el máximo sale reflejando dentro del círculo las raíces exteriores sin cambiar el módulo en él y tomando el coeficiente principal. Para los coeficientes en $Y$ se obtiene $|F_i(z)C_j(z)|\le2^{4d}J'T$ si $|z|=1$. Tomando $C_j\ne0$, $\mathcal M(C_j)\ge1$ por integridad y en $X$ resulta $\|F\|_\infty\le 2^{5d}J'T$.

Pongo $K=F_Y^2 F_{XX}-2F_X F_Y F_{XY}+F_X^2 F_{YY}$. No es múltiplo de $F$. En efecto $F_Y$ no es idénticamente nulo por irreducibilidad y existencia de puntos racionales. Hay por intersección un punto racional con $F_Y\ne0$. Si $F\mid K$, en la gráfica real local la segunda derivada $-K/F_Y^3$ se anularía en todo un intervalo y la tangente racional sería factor. Excluyo por tanto a lo sumo $3d^2$ puntos con $K=0$. En el resto $0<|K(X,Y)|\le M^{O(d)}$. Si la recta de una marca divide a $F\bmod r$, en el punto marcado $F_X=lF_Y$ y $F_{XX}-2lF_{XY}+l^2 F_{YY}=0$ módulo $r$, luego $r\mid K(X,Y)$. Se pierden a lo sumo $O(d)=o(B)$ marcas de la fila.

Para $d=1$ escribo $F=AX+CY+E$ con altura $M^{O(1)}$ por dos puntos. Si $C=0$ no se pierde ninguna marca. En otro caso una marca perdida obliga a $r\mid C x_{pr}+E$. Para cada sitio con ese entero no nulo hay $O(1)$ primos posibles y en el único cero eventual hay a lo sumo $\sqrt M$ por la regla de admisión de marcas. Se pierden $O(M^{0.418}+\sqrt M)=o(B)$ en la fila.

Quedan en ambos casos más de $4Rd$ puntos con al menos $B/2$ marcas. El rango ya calculado contradice §2.1 y prueba el lema.

## 3. Criba que se usará dos veces

Para una sucesión compleja $a_n$ en $[1,X]$ y $Q\ge2$ uso, con $e(t)=\exp(2\pi\mathrm i t)$,
\[
 \sum_{d\le Q}\sum_{h\bmod d}^{*}
 \left|\sum_n a_ne(nh/d)\right|^2
 \le (Q^2+4\pi X)\sum_n|a_n|^2.
 \tag{7}
\]
El asterisco restringe a las unidades. Las fracciones están separadas en el círculo por $Q^{-2}$. Se compara cada valor de $|f|^2$ para $f(t)=\sum a_ne(nt)$ con la media sobre el intervalo centrado de esa longitud, más la integral de $2|f f'|$ en él. Parseval y Cauchy dan (7).

Vale la misma cota para
\[
 \sum_{d\le Q}\sum_{\chi\bmod d\ {\rm primitivo}}
                  \left|\sum_n a_n\chi(n)\right|^2 .
 \tag{8}
\]
Extiendo por cero en los no invertibles. Para un carácter primitivo la transformada de $\bar\chi$ en $n$ es $\chi(n)$ por la suma de Gauss en $1$. Para $(n,d)>1$ se anula, pues la primitividad implica que alguna unidad congruente con $1$ módulo $d/(n,d)$ tiene carácter distinto de uno. Aquí se usa que la reducción de unidades a un divisor es sobreyectiva por el resto chino. Por Parseval la suma de Gauss en $1$ tiene módulo $\sqrt d$. Sustituyendo y ampliando la suma de cuadrados sobre caracteres a todos los del grupo de unidades después de la sustitución, por ortogonalidad se obtiene el factor $\varphi(d)/d\le1$ ante la suma aditiva. La ortogonalidad en un grupo abeliano finito se deduce descomponiéndolo en cíclicos y sumando series geométricas. En §6 también usaré que cada carácter es inducido por uno primitivo de conductor divisor del módulo, lo que se ve eligiendo en cada potencia prima la menor potencia a través de la que factoriza.

Para $C=\lfloor M^{0.243}\rfloor$, salvo a lo sumo $M^{0.575+o(1)}$ primos $p$ de la franja, todo carácter no principal módulo $p$ cumple
\[
                 \left|\sum_{k\le C}\chi(k)\right|\le C M^{-0.0575}.
                 \tag{9}
\]
En (8) pongo $Q=M^b$, $X=C^5$, y por coeficientes el número de representaciones como producto de cinco enteros de $[1,C]$. Las normas al cuadrado suman $\le C^5 M^{o(1)}$ y $C^5\gg M^{2b}$. Se obtiene para la suma de potencias décimas la cota $C^{10}M^{o(1)}$. Cada fallo en (9) cuesta más de $C^{10}M^{-0.575}$. Aquí y después $\tau(n)=M^{o(1)}$ uniformemente para $1\le n\le M^{O(1)}$, pues para cada $\epsilon>0$ se tiene $j+1\le l^{\epsilon j}$ en todos los primos $l$ salvo finitos, con cociente acotado por primo en los restantes. En particular $n/\varphi(n)\le\tau(n)$.

## 4. Exclusión de altura pequeña

Fijo **antes** del levantamiento cualquier grafo simple $\mathcal B$ de encuentros verdaderos, con $\deg_{\mathcal B}(p)\le 2M^{0.0001}K_p$. Entonces $|\mathcal B|\ll M^{1.0001}$ por B-365 (9). Para $\theta$ uniforme, el número esperado de sus aristas para las que algún $r$ y algún $\rho$ violan la conclusión 1 del teorema 1 es
\[
                              O(M^{0.9995}).
                              \tag{10}
\]
Esta afirmación es uniforme en las clases y no necesita unión escasa.

### 4.1. El coste de dos niveles

Para una terna genuina de (4) pongo $E=M^{0.001}$. Un primer nivel de (5) es
\[
                    A=t(Y(y)-Y(x))-h\xi.
\]
Fijados $A$ y $1\le t\le E H_p$, hay a lo sumo $(t,\xi)$ posibilidades para $h\bmod t$. Análogamente para el otro nivel y $t'\le E H_q$. Para sendos residuos escribo $h=h_0+tu$, $h'=h'_0+t'u'$. Las restricciones de norma dan intervalos para $\theta$ de radios
\[
                   \alpha=E/(ptH_p),\qquad \beta=E/(qt'H_q).
\]
La intersección exige que $q u-p u'$ esté en un intervalo de longitud $2pq(\alpha+\beta)$. Cada entero se representa $O(1)$ veces, por coprimalidad y por $-2\le u\le p+1$, $-2\le u'\le q+1$. La medida por par de residuos es por tanto
\[
 \ll (1+pq(\alpha+\beta))\min(\alpha,\beta)
 \ll pq\alpha\beta=E^2/(tt'H_pH_q),
\]
pues $\alpha,\beta\ge1/M$. Como $\xi\ne0$, $\sum_{t\le E H_p}(t,\xi)/t\le \tau(|\xi|)(1+\log M)$ por suma de divisores. Se aplica lo mismo a $\eta$. Al sumar sobre los $O(E^2)$ pares de niveles resulta el coste
\[
                     \le M^{-0.4179+0.004+o(1)}
                     \tag{11}
\]
por terna. El razonamiento por condiciones necesarias deja libre $\rho$. Incluso sirve cualquier lista de $O(E^2)$ pares de niveles prefijada por terna, sin restricción de tamaño de los niveles.

### 4.2. Contar las ternas antes de elegir la pendiente

Retiro las aristas tocadas por las excepciones del lema 4 y de (9), a coste $O(M^{0.5809+0.4181}+M^{0.575+0.4181+o(1)})$. Para las ternas con ambos sitios $y,z$ grandes basta §2 y (11). Cuestan $M^{1.0001+0.1642-0.4179+0.004+o(1)}$ en esperanza.

En las demás oriento la cuenta desde un extremo $p$ con $d(y)\le\sqrt M$. Sean $\mathcal Q$ sus vecinas en $\mathcal B$ y $\mathcal R$ todas las vecinas originales de $p$ en sitios de ese grado, con tamaños $N\le 2M^{0.4181}$ y $T\le M^{0.501}$. Si $B_*\le C$, por (4) hay
\[
             qv\equiv \pm rk\bmod p,\qquad 1\le v,k\le C,
\]
tomando $v=|\eta|/g,\ k=|\kappa|/g$. Cada pareja $q,r$ determina todos los sitios. El número de parejas se acota superiormente contando las soluciones con multiplicidad. Por ortogonalidad, (9) y Cauchy sale
\[
 \ll C^2\left(NT/p+ M^{-2(0.0575)+0.0001}\sqrt{NT}\right).
 \tag{12}
\]
En efecto, la media de $|\sum_{q\in\mathcal Q}\chi(q)|^2$ es a lo sumo $N(1+M^{b-a})$ por la multiplicidad de residuos. Para $\mathcal R$ se tiene la misma cota con $T$. El carácter principal da el primer sumando.

Multiplicando (12) por (11) y sumando en $p$, el exponente salvo $o(1)$ es a lo sumo
\[
 b+0.486-0.4179+0.004+
 \max\left(0.4181+0.501-a,\ (0.4181+0.501)/2+0.0001-0.115\right)
 =0.99885 .
\]
Junto con las retiradas esto prueba (10). El punto de usar los índices originales fue poder contar en (12) con las listas de vecinos verdaderos fijadas de antemano.

## 5. Qué implica la altura para el tercer lado

Trabajo fuera de la excepción de caja de B-365 §5.1. Basta que la longitud mínima de $\Phi(\mathbb Z^2)$ sea $\gg1$ con constante fija. El coste para $\theta$ de exigir mínimo $\ge1/E_0$ es $O(E_0^{-2})$ por suma sobre $1\le |u|<\sqrt M/E_0$ de la condición $\|u\theta\|_{\mathbb R/\mathbb Z}<1/(E_0\sqrt M)$. En particular,
\[
 r\mid y-z\ne0 \quad\Longrightarrow\quad r\nmid Y(y)-Y(z).
 \tag{13}
\]
Si dividiera las dos coordenadas, al dividir el vector levantado de norma transformada $O(\sqrt M)$ por $r$ se violaría el mínimo.

### 5.1. Primarias

Con las dos primeras divisibilidades y $f_x\in[0.1,0.9]$ escribo
\[
 U_0=Z(y)-Z(z)=i v_p-j v_q=w V,\quad
 i=\xi/t_p,\quad j=\eta/t_q,\quad
 w>0,\quad V\text{ primitivo}.
\]
Por (13), $r\nmid w$, $r\mid V_1$ y $w\le|\kappa|<M^{0.418}$. Para $m=(i,j)$, $W=w/m$ es entero positivo y $m\mid g$, pues $m\mid\xi,\eta$ y $m\mid w\mid\kappa$. Al tomar determinantes, $W$ divide a $(i/m)d_{pq}$ y $(j/m)d_{pq}$. Luego $W\mid d_{pq}$ y por (3)
\[
                     W\le d_{pq}/\ell_{pq}\le M^{0.0011}.
                     \tag{14}
\]
Si $\|\Phi(V)\|\le M^{0.323}$, como $\det\Phi=1$, al tomar determinantes con $v_q$ y $v_p$ se obtiene
\[
 \frac{|\xi|}{m},\,\frac{|\eta|}{m}
 \ll M^{0.209+0.0011+0.323+0.29105-0.582}=M^{0.24215},
 \qquad
 \frac{|\kappa|}{m}\le M^{0.0011+0.323+0.5-0.582}=M^{0.2421}.
\]
Esto contradice $B_*>M^{0.243}$ de §4, pues los dos niveles son cero. El diámetro transformado de la gráfica es $\le2\sqrt M$, luego una recta con ese paso primitivo contiene $O(M^{0.177})<M^{0.178}$ puntos. También se tiene $w\le g M^{0.0011}<M^{0.1761}$. Para la tercera divisibilidad en una etiqueta activa, $y$ y $z$ son seguros al estar sobre los segmentos primarios de $x$, y se aplicaría la dirección $v_r$. Así queda excluida. En ningún momento se ha exigido que las otras dos parejas estén en el grafo.

### 5.2. Nueve parejas de pasos y una lista de vecinos

Retiro además una cantidad esperada $o(M)$ de aristas de $\mathcal B$. Primero impido que dos direcciones de (2), una por extremo, tengan determinante de módulo $<D_{pq} M^{-0.002}$. Para $t,t'$ fijos, escribo $s=pt,\ s'=qt'$. El determinante con signo $s h'-s'h$ es múltiplo de $d_0=(s,s')=(t,t')$. Cada valor permite $O(d_0)$ pares de numeradores, separados por el paso $(s,s')/d_0$ en el rectángulo. Se cuentan $O(D_{pq} M^{-0.002}+d_0)$ pares y cada uno cuesta $O(1/M)$ de medida. Sumando sobre $O(H_p H_q)$ pares $t,t'$ da $O(M^{-0.002})$ por arista por $d_0\ll H_+$.

Ahora $U_0=i v-jv'=wV$ con $v,v'$ primitivas de (2) y $i,j$ enteros no nulos, pues los puntos son enteros sobre rectas de paso primitivo. Defino $m,W$ como antes. Si $\|\Phi(V)\|\le M^{0.30}$,
\[
 \frac{|\xi|}{m},\,\frac{|\eta|}{m}
 \ll W M^{0.209+0.30+0.29105-0.582+0.002}=W M^{0.22005},
 \qquad
 |\kappa|/m\le W M^{0.218}.
\]
Como (5) vale con niveles cero, necesariamente $W>M^{0.022}$. Ya no supongo (14).

Para una terna fija, $t\mid\xi,\ t'\mid\eta,\ w\mid\kappa$ dan solo $M^{o(1)}$ opciones. Para cada una quedan fijados $i,j,m,W$. La red
\[
 \Lambda=\{(u,v)\in\mathbb Z^2:(i/m)u-(j/m)v\equiv0\bmod W\}
\]
tiene índice $W$ y contiene tanto $(s,s')$ como $(h,h')$. Escribo $(s,s')=d_1 e$ con $e$ primitivo **en la red**, $d_1\le d_0$. El determinante debe ser múltiplo de $Wd_1$. Por (2) tiene módulo $O(D_{pq})$ y por cada valor hay $O(d_1)$ posibilidades en el rectángulo, al estar separadas por $e$. En total son $O(D_{pq}/W+d_0)$, incluso cuando $d_0$ y $W$ comparten factores. El coste por terna es $\le M^{-0.4179-0.022+o(1)}$. Al multiplicar por $2M^{0.438}|\mathcal B|$ resulta $o(M)$, como se quería. En particular se pueden incluir las listas del enunciado por $2M^{0.4181}+(K_p+1)M^{0.019}<M^{0.438}$.

Esta prueba muestra la limitación actual de la extensión. El determinante de dos auxiliares puede carecer del factor grande de (3). La cota del lema 4 para la lista completa de vecinas moderadas no basta al multiplicarla por el coste de §5.2.

### 5.3. Cuántos contactos dobles pueden quedar antes de probar la tercera divisibilidad

Para una terna verdadera la probabilidad de las dos primeras divisibilidades con (1) es $\le M^{-0.4179+o(1)}$. Basta (11) con $E=1$ y niveles cero si $f_x$ es seguro, como se exigirá en la selección. Incluso sin esa fase, $t\mid\xi,\ t'\mid\eta$ dejan solo $M^{o(1)}$ elecciones y para cada una se cuentan $O(D_{pq})$ numeradores dobles por el argumento del primer párrafo de §5.2. Tras la retirada del lema 4 hay a lo sumo $2 M^{0.501}+O(M^{0.1642})$ ternas por arista, contando por separado los dos sitios grandes. La esperanza del total en la referencia es por tanto $\le M^{0.0831+o(1)}|\mathcal B|$. Retirar las aristas con más de $M^{0.084}$ contactos dobles cuesta $o(|\mathcal B|)$ en esperanza.

Si se piden los tres lados en la referencia cíclica de B-365 §4.1, sea $T_p(u)$ la cantidad de divisores de $|u|\ne0$ en $[H_p,2H_p)$. El coste anterior por terna es $\ll T_p(\xi)T_q(\eta)/(H_p H_q)$. A su vez
\[
  \sum_{1\le u\le K_p} T_p(u)^2
 \le K_p\sum_{H_p\le t,t'<2H_p}\frac{(t,t')}{tt'}
 \ll K_p\log M
\]
por suma de divisores comunes. Al sumar la mitad de los dos cuadrados en vez del producto, para cada $p$ y cada diferencia no nula $u$ hay $O(K_p L^2)$ posibilidades de $q,r$, pues se elige $x$ en $X_p$ y luego un vecino en cada uno de $x,x+pu$. El grado por sitio en la referencia es $\le L$. El coste total esperado es $O(L^2 M\log M)$ al sumar en $p$. Por tanto se puede retirar a coste medio $\le\epsilon LM$ toda arista con más de $C_\epsilon L\log M$ tales contactos. Se fija $\epsilon>0$ menor que la mitad de la constante de retención en esperanza de §7.1 aplicada a la referencia de §7.2. Esto prueba la conclusión 4 en la selección final.

## 6. Candidatos para las dos primeras divisibilidades

Demuestro ahora dos hechos independientes de las asignaciones de residuos. El primero produce los primos candidatos antes de fijar las pendientes. El segundo permite pedir actividad simultánea a una proporción fija de esos candidatos, aunque dependan de los múltiplos de los dos extremos.

### 6.1. Promedio sobre los dos múltiplos

Sea $\mathcal R$ la parte de $\mathcal P$ en una subfranja fija $(M^\alpha,M^\beta]$, $a\le\alpha<\beta\le b$. Tiene masa recíproca $\log(\beta/\alpha)+o(1)>0$ por B-365 (9). Para $p,q\notin\mathcal R$ distintos, tomo $H_p\le t<2H_p$, $H_q\le t'<2H_q$ y los intervalos de $i,j$ de (6). Afirmo que, salvo $O(M^{0.911})$ parejas de etiquetas, hay
\[
 \gg K_pK_q\quad\text{tuplas }(t,t',i,j,r),\qquad
 r\in\mathcal R,\quad (t,t')=(i,j)=1,\quad r\mid pti-qt'j.
 \tag{15}
\]

Para $d,e$ positivos uso los vectores $a_{p,n}$ que cuentan las representaciones $n=pti$ de los rangos indicados con $d\mid t,\ e\mid i$. Están soportados en $1\le n\le M$, sus soportes para etiquetas distintas son disjuntos y
\[
                 \sum_n a_{p,n}^2\ll M^{o(1)}K_p/(de).
\]
Esto se sigue contando múltiplos en cada intervalo y usando $\tau(n)$ para la multiplicidad. La matriz real simétrica
\[
 C^{d,e}_{pq}=\sum_{r\in\mathcal R}\sum_{n,m}a_{p,n}a_{q,m}
                \big(\mathbf 1_{n\equiv m\bmod r}-1/r\big)
\]
es semidefinida positiva, por expansión en las frecuencias aditivas no nulas módulo $r$. Para cualquier combinación lineal de los vectores se aplica (7) con $X=M,\ Q=M^b$ y peso a lo sumo $M^{-a}$. Por disjunción de soportes la norma de operador es a lo sumo
\[
                      M^{2b-a+0.418+o(1)}/(de).
\]
En la diagonal, una congruencia de dos productos $pti,pt_1i_1$ obliga a $ti=t_1i_1$, pues $r\ne p$ y ambos productos sin $p$ son menores que $r$. La contribución diagonal por primo es $\sum_n a_{p,n}^2-(\sum_n a_{p,n})^2/r\le\sum_n a_{p,n}^2$. Así la traza es a lo sumo $M^{1+b+o(1)}/(de)$ por $\sum_p K_p\ll M$. Al multiplicar ambas cotas se obtiene
\[
             \sum_{p,q}|C^{d,e}_{pq}|^2\le M^{2.5823+o(1)}/(de)^2.
\]
Se imponen las dos coprimalidades con $\mu(d)\mu(e)$ y se usa la desigualdad triangular de la norma euclídea de las matrices. Solo se pagan dos sumas armónicas. El error cuadrático total de (15) respecto de sustituir cada congruencia por $1/r$ es por tanto $\le M^{2.5823+o(1)}$.

El principal por pareja es $\gg K_pK_q$. Para cada condición de coprimalidad, un conjunto finito de primos da la densidad producto de $1-l^{-2}$ por el resto chino y la cola desde $B$ cuesta $O(\sum_{l>B} l^{-2})$ por la cuenta de múltiplos en los dos intervalos. La cota es uniforme al crecer sus longitudes mínimas. Así las excepciones cuestan a lo sumo $M^{2.5823-4(0.4179)+o(1)}=M^{0.9107+o(1)}$.

Para $t,t'$ fijos, cada pareja $i,j$ da a lo sumo un $r$, porque $0<|pti-qt'j|<M$. No hay igualdad entera por $p\nmid qt'j$. A su vez dos soluciones para el mismo $r$ implican $ij'-i'j\equiv0\bmod r$, de donde igualdad entera por tamaño y luego identidad de los pares por coprimalidad y positividad. Por tanto (15) da $\gg H_pH_q$ elecciones de $t,t'$ coprimos, **cada una** con una lista de $m\gg H_pH_q$ primos distintos de (6). Podemos exigir además
\[
                \varphi(t)/t,\ \varphi(t')/t'\ge\eta_0
                \tag{16}
\]
para una constante positiva suficientemente pequeña. En efecto la media de $t/\varphi(t)=\sum_{d\mid t}\mu^2(d)/\varphi(d)$ está acotada por la convergencia del producto de $1+1/(l(l-1))$ y lo mismo vale para $t'$. Se descartan así arbitrariamente pocas elecciones como fracción del total.

### 6.2. Una estimación uniforme para las listas

Sea $s=pt$ de (1) y $B=\lfloor M^{0.419}\rfloor$. Entonces
\[
                  M^{0.791}<s\le2M^{0.79105}.
\]
Salvo a lo sumo $M^{0.771}$ valores de $s$, **toda** lista $\mathcal T\subseteq\mathcal P\setminus\{p\}$ de $m\le M^{0.418}$ primos satisface
\[
 \mathcal E_s(\mathcal T)=
 \#\{rk\equiv r'k'\bmod s:\ r,r'\in\mathcal T,\ 1\le k,k'\le B\}
 \le M^{1.024}.
 \tag{17}
\]
Cada $s$ determina $p$ por $s<M$ y los primos de la lista son unidades módulo $s$.

Para $g\mid s,\ g\le B$ escribo $n=s/g$ y $V_\chi(W)=\sum_{k\le W}\chi(k)$. Primero pruebo que fuera del conjunto excepcional indicado
\[
 \mathcal V(s)=\sum_{g\mid s,\ g\le B}
        \frac1{\varphi(n)}
        \sum_{\substack{\chi\bmod n\\\chi\ne\chi_0}}
                   |V_\chi(B/g)|^8\le M^2 .
 \tag{18}
\]
Es importante incluir los caracteres inducidos, pues $n$ puede ser compuesto. Para un carácter inducido de $\chi^*$ primitivo de conductor $d\mid n$ se tiene
\[
       V_\chi(B/g)=\sum_{h\mid n/d}\mu(h)\chi^*(h)V_{\chi^*}(B/(gh)).
\]
Basta inclusión y exclusión en los primos adicionales, los que dividen $d$ ya dan cero. En los no principales con $p\nmid d$ se tiene $d\le t$ ya que $p>B$. La suma sobre un periodo de $\chi^*$ es cero y la cota trivial de la cola da $|V_\chi|\le t M^{o(1)}$. En (18) esto cuesta $\le M^{1.672+o(1)}$ por $s$.

Para $p\mid d$ sumo la contribución en todos los $s$. Elevar la suma sobre $h$ a potencia ocho cuesta un factor $M^{o(1)}$ ante la suma de potencias octavas. Para $g,d,h$ fijos se cumple $gdh\mid s$ y cada carácter primitivo induce a lo sumo uno por $n$. La suma de los pesos $1/\varphi(s/g)$ sobre esos múltiplos es $\ll M^{o(1)}/(d h)$ por suma armónica. En bloques $D\le d<2D$ con $D\gg M^a$, $D\ll M^{0.79105}$ y $W=B/(gh)\ge1$, (8) para la cuarta potencia da
\[
  \sum_{D\le d<2D}\sum_{\chi^*\bmod d\ {\rm primitivo}}
            |V_{\chi^*}(W)|^8
     \ll M^{o(1)}(D^2+W^4)W^4 .
\]
Los coeficientes de los productos de cuatro enteros se tratan como en §3. Sumando con el peso anterior en $g,h$ y los bloques se obtiene a lo sumo
\[
          M^{o(1)}(M^{0.79105}B^4+B^8/M^a)\le M^{2.77+o(1)} .
\]
Por Markov esto deja $\le M^{0.770+o(1)}$ excepciones a (18).

Vuelvo a (17). Es necesario $(k,s)=(k',s)=g$ y, al dividir por $g$, la ortogonalidad da para ese $g$ la media sobre caracteres módulo $n$ de
\[
           |A_\chi|^2 |V_\chi(B/g)|^2,\qquad
                   A_\chi=\sum_{r\in\mathcal T}\chi(r).
\]
Los principales aportan en total $\le m^2B^2 M^{o(1)}/s\le M^{0.883+o(1)}$. Para cada $g$, $n$ es múltiplo de $p$, así $\mathbb E|A_\chi|^2\le m(1+M^{b-a})$ y $\mathbb E|A_\chi|^{8/3}\le m^{5/3}(1+M^{b-a})$. Hölder con exponentes $4/3,4$ en la suma de medias sobre los no principales y (18) dan a lo sumo
\[
 m^{5/4} M^{0.000075+o(1)}\mathcal V(s)^{1/4}
                       \le M^{1.022575+o(1)}.
\]
La suma sobre los divisores $g$ solo introduce un factor $M^{o(1)}$. Esto prueba (17) sin exigir independencia de la lista respecto de $s$.

### 6.3. Numeradores que activan a muchos candidatos

Fijo $s$ permitido en (17) y una lista de (6) con $m\gg H_pH_q$. Para todo salvo $O(M^{0.562})$ numeradores $h$ en $[1,s)$, cada $\theta$ con
\[
                         |\theta-h/s|\le c/(8M)
                         \tag{19}
\]
activa $\gg m$ etiquetas de la lista.

Para verlo elijo una función real suave $\psi$ con soporte en $[-1,1]$, valores en $[0,1]$ e integral positiva. Para $r$ de la lista defino la función de periodo uno
\[
 F_r(\alpha)=\sum_{\substack{H_r\le u<2H_r\\k\in\mathbb Z,\ (k,u)=1}}
          \psi\left(\frac{\alpha-k/u}{\epsilon_r}\right),\qquad
                 \epsilon_r=\frac{cr}{8M}.
\]
Las ventanas son disjuntas por separación $\ge1/(4H_r^2)$. Luego $0\le F_r\le1$ y su media $\mu_r=\epsilon_r\int\psi\sum_u\varphi(u)$ está acotada inferiormente por una constante positiva, por ejemplo por el promedio acotado de $u/\varphi(u)$ de §6.1.

Para $0<|k|\le B$ se tiene $|\widehat F_r(k)|\le M^{-0.20895+o(1)}$. En efecto la suma de los módulos de las sumas de Ramanujan en esos denominadores es a lo sumo
\[
 \sum_{u\le 2H_r}\left|\sum_{a\bmod u}^{*} e(ka/u)\right|
 \le\sum_{d\mid k} d\lfloor 2H_r/d\rfloor .
\]
Se obtiene expandiendo la coprimalidad por Möbius. Se multiplica por $\epsilon_r|\widehat\psi(\epsilon_r k)|\ll 1/H_r^2$. La cola $|k|>B$ tiene norma absoluta $O(M^{-10})$ por integración por partes un número fijo suficientemente grande de veces, pues $B\epsilon_r\gg M^{0.001}$. Aquí basta la cota por el número total de ventanas para cada coeficiente antes de usar el decaimiento.

Por Parseval discreto sobre $h\bmod s$, separando las frecuencias positivas de las negativas por Cauchy, (17) da
\[
 \sum_{h\bmod s}\left|\sum_{r\in\mathcal T}(F_r(rh/s)-\mu_r)\right|^2
       \ll s M^{-0.4179+o(1)} \mathcal E_s(\mathcal T)+o(1)
       \le M^{1.39715+o(1)}.
\]
En cada signo solo se emparejan frecuencias con $rk\equiv r'k'\bmod s$. Como $m\gg M^{0.4179}$, hay $\le M^{0.56135+o(1)}$ fallos a la cota inferior $\sum_r F_r(rh/s)\ge\frac12\sum_r\mu_r$.

Excluyo además los $h$ con $h/s$ a distancia $\le c/M$ de alguna fracción de denominador $\le2H_+$. Son $O(H_+^2(1+s/M))=O(M^{0.418})$. Si $F_r(rh/s)>0$, hay un numerador $k$ coprimo con $u$ y $|h/s-k/(ru)|\le c/(8M)$. La última exclusión asegura $r\nmid k$ y $0<k<ru$. Por (19) la etiqueta $r$ es activa. Esto prueba la afirmación. El conjunto de numeradores a excluir puede depender de la lista, pero su tamaño es uniforme.

## 7. Elección de la pareja de pasos y de los grafos

### 7.1. Medida positiva con candidatos activos

Para cada pareja $p,q$ se puede tomar una de tres subfranjas fijas disjuntas de §6.1 que no contenga a ninguno de ellos. El coste total de parejas excepcionales de (15) es $O(M^{0.911})$. Retiro además los $p$ con más de una fracción fija muy pequeña de sus $t$ excepcionales para (17). Por §6.2 son $O(M^{0.771}/H_-)=O(M^{0.56205})$ etiquetas. La fracción se toma suficientemente pequeña para conservar $\gg H_pH_q$ elecciones de $t,t'$ de §6.1 con (16) y con $s=pt$ admisible, para cada pareja restante. En el grafo previo estas dos retiradas cuestan $o(M)$ aristas.

Para esos $t,t'$ pongo $s'=qt'$. Son coprimos $s,s'$. Como en B-365 (13) busco
\[
 d=j_0\ell\in[cD_{pq}/4,cD_{pq}/2],\qquad
 \ell\text{ primo de (3)},\quad (j_0,tt')=1.
\]
Hay $\gg D_{pq}$ valores distintos. En efecto el intervalo de $j_0$ por $\ell$ tiene longitud $\gg M^{0.0005}$ y se retiene una proporción fija por (16), con error de inclusión y exclusión $O(\tau(tt'))$. La suma de $1/\ell$ tiende a $\log(0.5815/0.581)>0$ por B-365 (9) y $\ell$ es único en $d$. Se tiene $(d,ss')=1$ por tamaño de los factores y sus rangos. Cada $d$ da exactamente una solución
\[
                hs'-h's=d,\qquad 0<h<s,\quad0<h'<s'
\]
con ambas fracciones reducidas. Se fija $h\bmod s$ y se usa $0<d<s'$ para los extremos. Los $h$ son distintos ya que $d<s$. Los $O(M^{0.562})$ excluidos en §6.3 son $o(D_{pq})$ incluso **dentro de esta cuenta**. La lista se fijó con $t,t'$ antes de elegir $d$.

En (19) se activan ahora $p,q$ pues $d/(ss')\le c/(2M)$. También se activan $\gg H_pH_q$ de los candidatos. Los intervalos de (19) son interiores y disjuntos al variar $t,t',d$ para la misma pareja por unicidad de (1). Su medida total es $\gg H_pH_q D_{pq}/M=1$ en el sentido de una cota inferior fija. Este resultado de medida tampoco requiere hipótesis sobre $U$.

### 7.2. Una misma elección con el rango y los grupos

En esta subsección supongo $|U|=o(M)$. Uso la referencia $\mathcal B$ de B-365 §4.1. En $M/10\le x\le9M/10$, $d(x)\ge2L$, se unen las etiquetas por orden cíclico a sus $\lfloor L/2\rfloor$ sucesoras. La suma de incidencias en ese intervalo es $(0.8\log(b/a)+o(1))M$ y $2L|U|=o(M)$. Por tanto $|\mathcal B|\asymp LM$, $\deg_{\mathcal B}(p)\le2LK_p$ y el grado por incidencia es $\le L$. El orden se fija antes de elegir los parámetros.

Con §7.1 hay $\gg LM$ aristas en esperanza con (3) y muchos candidatos activos. Quito los fallos de §§4–5, con $\epsilon$ como en §5.3, y los factores repetidos en toda una etiqueta según B-365 §5.2. La última cuenta sobre la referencia completa cuesta $o(LM)$ en esperanza, pues (17) de B-365 es condición necesaria para la repetición antes de pedir nuestros candidatos y sus grados son los de esa referencia. Por la cota superior $O(LM)$, en un conjunto de $\theta$ de medida positiva fija quedan $\gg LM$ aristas. Puedo exigir la caja de §5 eligiendo $E_0$ suficientemente grande y la cuota de $\gg J$ parejas con B-365 (4) que se obtiene con probabilidad $1-o(1)$ en su §4.2.

Para cada uno de esos $\theta$ exijo $0.1\le f_x\le0.9$ en ambas cuentas. La pérdida media en $\rho$ es un quinto en cada una. Con probabilidad al menos $1/5$ se conserva al menos la mitad en ambas por Markov. En esta medida conjunta positiva se puede imponer también B-365 (18) para las **dos referencias previas**, $\mathcal B$ y todas las parejas, por su §6. Se reúnen sin duplicación las aristas con candidatos y las de la cuota de $J$ para el grafo amplio.

Desde aquí se aplican sin cambios B-365 §§7.2–10. En particular las marcas auxiliares se fijan entre todas las incidencias seguras con al menos $L$ etiquetas activas antes de las podas. Faltan a lo sumo $L|U|=o(M)$, y en el grafo pequeño la retirada de filas y columnas con muchas ausencias y de sus etiquetas afectadas cuesta $o(LM)$ por el tope de $L$ por incidencia. Las podas de grados por incidencia, segmento y etiqueta cuestan $O(\gamma LM)$ para una constante elegida pequeña. El grafo amplio mantiene al pequeño y tiene $\gg J$ aristas pues $J\gg M^2/|U|\ge L^2M$. Se obtienen
\[
 A\subseteq G,\quad |A|\asymp LM,\quad |G|\gg J,\quad
 \deg(p,x)\gg L,\quad \deg(v)\gg L H_p,\quad\deg(p)\gg LK_p
\]
en cada grafo para las incidencias, segmentos usados de las tres direcciones y etiquetas usadas. En $A$ sigue $\deg(p,x)\le L$. Estas operaciones solo restan aristas del grafo pequeño tras las pruebas de §§4–5 y §7.1.

El rango de B-365 §8 para términos por segmento usa las direcciones **y** los pares de segmentos. En la otra versión, fijadas las parejas y tres direcciones por etiqueta, se comunican coincidencias en $O(n_F\log M)$ incidencias auxiliares para $F=A,G$ con $n_F$ etiquetas. Siguen disponibles los testigos de B-365 §§9–10, incluso externos a $A$. Se conserva su rango $O(n_F/(LK_-))$ para abscisas con $K_-=M^{0.4179}$ y su división en grupos, con los dominios de alturas y congruencias de su §10.1. En particular salvo $o(|A|)$ aristas los extremos de $A$ están en un mismo grupo de $\gg LK_-$ etiquetas y en las realizaciones auténticas con esos datos el movimiento en el grupo es $x\mapsto\pm x+B$. Las exclusiones nuevas se probaron en la realización original, sin deducir a partir del rango una prohibición sobre otros residuos libres. Para esta selección no empleo §11.6 ni su cota auxiliar discutida en el dictamen. Aquí basta el coste $o(LM)$ de la poda.

### 7.3. Qué pasaría si se cambiase un residuo

El punto $x$ elegido está en el intervalo central. En (6), $i s_p,j s_q<4\nu M$ y los dos sitios $y=x+i s_p,\ z=x+j s_q$ son distintos y pertenecen a $I$. Como $0.1\le f_x\le0.9$ son seguros. Elegir para $r$ la clase de $y$ da las dos visitas verdaderas y no hay más visitas de $r$ a esos extremos por $pr,qr>M$. En particular $x$ no está en la clase de $r$. El vector entre los puntos es $i v_p-j v_q$. Por determinantes y $(i,j)=1$ su contenido $w$ divide a $d_{pq}$. Aquí se puede prescindir de la caja común y de (13), lo cual servirá en §8. En efecto $r$ no divide a $d_{pq}=j_0\ell_{pq}$ por el tamaño de sus dos factores. Por tanto $w$ divide a $(y-z)/r$ y es menor que $M^{0.418}$. Como no contiene a $\ell_{pq}$, se deduce $w\le M^{0.0011}$.

Finalmente, tomando determinante con $v_q$ se tiene
\[
                   \|\Phi(i v_p-j v_q)\|\gg i d_{pq}/\sqrt q
                         \gg\sqrt M .
\]
El paso primitivo tiene norma $\gg M^{0.4989}$, lo que excluye un tercer segmento por cualquier dirección de (2) de $r$. Con esto terminan las pruebas de los teoremas 1 y 2.

### 7.4. Extensión a la escala $L_*=M/|U|$

**Proposición 5.** Bajo la misma hipótesis escasa se pueden volver a elegir el levantamiento y los grafos sustituyendo $L$ por $L_*=M/|U|\to\infty$ en los tamaños, grados, rangos y grupos de §7.2, con las conclusiones de los teoremas 1 y 2 y los **mismos intervalos de factores** de (3). Se conserva la conclusión 3 del teorema 1 para cualquier familia prefijada de listas del tamaño allí indicado, con la salvedad de que en esta escala las listas podrían no contener todos los vecinos del grafo previo. La conclusión 4 usa $O(L_*\log M)$ cuando se piden ambos contactos en ese grafo. En §9 también se podrá usar $L_*$.

Más generalmente, sirve cualquier referencia de $\gg L_* M$ parejas auténticas en $[\tau M,(1-\tau)M]$ elegida antes del arco, con $L_*\to\infty$, grado por incidencia $\le C_0 L_*$ y $\tau,C_0>0$ fijos. En esa formulación el máximo por incidencia de $A$ es $C_0 L_*$, y en (6) se puede tomar $\nu=\min(1/100,\tau/8)$. Las constantes pueden depender de estos datos. En el caso $L_*=M/|U|$ sirve $\tau=1/10$ y máximo $L_*$, pues se descartan los sitios de grado menor que $c_1 L_*$ al coste de $\le c_1 M$ incidencias con $c_1>0$ suficientemente pequeño y en los demás se toman $\lfloor c_1 L_*/4\rfloor$ sucesoras en cada sitio central. Para la hipótesis (38) de B-365 se puede tomar $L_*=J/M$ y limitar a los sitios del corte de (38), siendo posible retirar los intervalos extremos de longitud $\tau M$ al coste $O(C_0(\tau+o(1))J)$ por la masa de incidencias allí. En tal caso el propio $A$ lleva una proporción fija de $J$.

**Prueba.** Detallo por qué aquí no hay que disminuir la longitud del intervalo de factores para tratar las repeticiones. La referencia tiene tamaño $O_{C_0}(L_* M)$ por suma de incidencias. Saco los sitios grandes del §2, de coste $O_{C_0}(L_* M^{2b-1/2})=o(L_* M)$ por el número de sitios y el número total de etiquetas. Quito también las excepciones del lema 4 y de (9) con coste
\[
             O_{C_0}\big(L_* M^{0.5809+0.418}
                        +L_* M^{0.575+0.418+o(1)}\big)=o(L_*M).
\]
Cada grado de etiqueta que queda cumple simultáneamente
\[
          N_p\ll_{C_0} L_* M^{0.418},\qquad N_p\le M^{0.501}.
          \tag{19a}
\]
Aquí es importante haber separado los sitios grandes y no haber recontado una misma pareja en dos sitios.

Con la primera cota de (19a) se repite §4. En (12) el sumando principal se multiplica a lo sumo por $O_{C_0}(L_*)$ respecto del cálculo de §4.2 y el otro por $O_{C_0}(\sqrt{L_*})$. Por tanto la pérdida en esperanza es $o(L_*M)$. En §§5.1–5.2 se usan ya estimaciones por arista y en §5.3 basta sustituir el tope por incidencia por $C_0 L_*$. La referencia allí y en la conclusión 4 puede ser la anterior a los recortes, pues esa cuenta de contactos con tres lados en ella solo usa el máximo por incidencia. Las parejas fallidas de §7.1 y los grados de las etiquetas con demasiados $t$ excepcionales cuestan $O(M^{0.911}+L_* M^{0.56205+0.418})=o(L_*M)$ antes del levantamiento.

Con la segunda cota de (19a), el mismo cálculo de sexto momento de B-365 §2 para $B=\lfloor2H_+\rfloor$ da, para $u,v$ unidades módulo $p$, la cuenta
\[
 \#\{u q j\equiv v q' j'\bmod p:\ q,q'\text{ vecinos},\ 1\le j,j'\le B\}
                    \ll N_p B^2 M^{-0.026}.
\]
En efecto, para $A_\chi=\sum_q\chi(q)$, $V_\chi=\sum_{j\le B}\chi(j)$, la media de $|A_\chi|^2|V_\chi|^2$ elevada al cubo es a lo sumo $(\mathbb E|A_\chi|^2)^2 N_p^2\mathbb E|V_\chi|^6$ por Hölder. Los dos momentos son $\ll N_p(1+M^{b-a})$ y $\le B^6 M^{o(1)}/p$ respectivamente, el segundo contando productos de tres enteros, con $B^3>p$. Tras dividir la cuenta por $N_p B^2$ para $N_p>0$, el exponente es a lo sumo $(0.501+2(b-a)-a)/3+o(1)<-0.026$. Una repetición de $\ell$ en $p$ exige, por B-365 (17), $v q t_q-u q't_{q'}=j_0 p t_p$ con los tres coeficientes no nulos de módulos $\le M^{0.002}$. En efecto se eliminan las dos apariciones de $\ell$ en los determinantes con signo, se invierte $h_p$ módulo $s_p$ y se usa $q\nmid u q't_{q'}$. Cada posibilidad contada fija $t_p$ y cuesta $O(M^{b-1})$ de medida por una arista con sus múltiplos fijados. La suma sobre coeficientes cuesta $O(M^{0.006})$, luego el total en $p$ es
\[
            \ll N_p M^{-0.026+0.006+b-a}=o(N_p)
\]
uniformemente. Al sumar se pueden quitar todas las repeticiones de (3) con pérdida esperada $o(L_* M)$. Esto sustituye el paso de cambio de factores de B-365 §11.6.

El argumento de medida y fase de §7.2 se aplica con las dos referencias, la pequeña de tamaño $\asymp L_*M$ y la de todas las parejas. El cálculo de B-365 (18) vale para ambas por la misma suma ponderada por grados previos, ya que cada referencia es de tamaño $\gg M$. Las marcas auxiliares siguen pidiendo el **$L$ original** de §1. El coste de las ausencias y de sus filas y columnas malas es $O_{C_0,\tau}(L_* L|U|)=o(L_* M)$, tomando en los cuadrados $N=\lfloor\tau H_p/100000\rfloor$ para permanecer en el intervalo desde los centros. La poda con umbrales proporcionales a $L_*$ cuesta $O(\gamma L_* M)$. En $G$ se elige la constante menor con dos requisitos, preservar $A$ y gastar menos que la mitad de la cuota de $J$. Se puede porque $J\gg L_* M$ por la referencia. Para el rango, $A$ tiene fuera de cualquier sitio de una etiqueta usada al menos $\gamma L_*K_p-C_0 L_*$ aristas y $G$ conserva la regla adicional de B-365 §7.3. En la prueba por prefijos de su §10.1 se obtiene para el número de iniciales la cota $O(M^{0.1642}/(L_*\log M))$.

En la agrupación racional de B-365 §10.2, (28) y los máximos por sitio dan para los cruces de $A$ el coste $O_{C_0}(n_A L_*+M^{-0.001}L_*M)=o(L_* M)$. Las aristas de grupos pequeños cuestan $O(n_A L_* K_-)=o(L_*M)$ por $n_A\ll M^b/\log M$. En $G$ se usa igualmente la pérdida relativa a $|G|$ y se mantienen las alternativas de su §10.2. **No se ha usado ni inferido aquí $o(M)$ para los cruces racionales a esta escala.** Es la distinción del dictamen de B-365 §8. La cuenta de ciclos de §9 solo necesita esta pérdida relativa y el máximo de grado por incidencia, que puede llevar un factor constante. Queda probada la extensión.

## 8. Un ejemplo de clases verdaderas en muchas parejas

Pruebo el teorema 3. La condición local exigente que se pone a prueba es tener muchos primos activos que visiten a la vez los dos segmentos, con muchos contactos en todos los sitios de ambas etiquetas extremas. La construcción conservará también (3) y la distinción de los factores en las aristas que se marquen. La asignación de las terceras etiquetas deberá ser compatible entre las parejas.

### 8.1. Familias disjuntas de candidatos

Pongo $P=M^b$. Uso como etiquetas extremas primos en $(P/C_0,P]$ para una constante $C_0$ grande fija. Hay $\asymp P/\log M$ por B-365 (9), restando las dos estimaciones de la suma de $\log p/p$ y tomando $\log C_0$ mayor que el error acotado. Eventualmente todos están en la franja. Tomo para los candidatos de §6.1 la subfranja fija $(M^{0.58204},M^{0.58206}]$. Por §7.1, promediando en $\theta$, se obtiene una pendiente común tal que el grafo de las parejas admisibles tiene $\gg (P/\log M)^2$ aristas. Por admisibilidad entiendo que se cumplen (1), (3) y que hay $\gg H_pH_q$ candidatos **activos** de (6) en la subfranja. Al podar por grado menor que $\gamma P/\log M$, $\gamma>0$ suficientemente pequeño, quedan aún $\gg(P/\log M)^2$ aristas. Llamo $D$ a este grafo.

Acoto cuántas parejas de $D$ pueden utilizar un candidato fijo $r$. Para cada residuo $c_0\bmod r$ cuento pares $(p,i)$ con $i$ del intervalo de (6) e $i s_p\equiv c_0\bmod r$. Escribo
\[
             T=i v_p=(c_0,0)+u v_r+v v'_r,\qquad u,v\in\mathbb Z .
\]
Es posible porque $v_r,v'_r$ forman una base de la red de primera coordenada múltiplo de $r$, por índice y determinante. Todos los $T$ tienen norma transformada $O(\sqrt M)$, de modo que sus diferencias tienen coordenadas en esa base de tamaño $O(H_r)$ por determinantes. Los intervalos de $u,v$ tienen longitudes $O(H_r)$ aunque sus centros dependan de $c_0$.

Para $u$ fijo, el entero $\det(T,v'_r)$ está fijado y es múltiplo de $i$. Es de altura polinómica y no se anula. En efecto $v_p,v'_r$ primitivos no son paralelos pues sus primeras coordenadas positivas son menores que $M$ y su igualdad exigiría un múltiplo de $pr$. Hay $M^{o(1)}$ elecciones para $i$. El determinante con $v_r$ también es múltiplo de $i$ y su coeficiente en $v$ es $-r$, unidad módulo $i$. Hay $O(1+H_r/H_-)$ elecciones de $v$ por $i$. Finalmente $T$ determina $p$ por su primera coordenada positiva $\le M$. Por tanto la multiplicidad máxima de un residuo es
\[
               \ll M^{o(1)} H_r(1+H_r/H_-)\le M^{0.20901+o(1)} .
\]
Aquí se usó $H_r\le M^{0.20898}$ por la subfranja elegida. El total de $(p,i)$ es $\ll M^{0.79105}$ por $H_p\asymp H_-$ en las etiquetas extremas, luego cada $r$ sirve como candidato para a lo sumo $M^{1.00006+o(1)}$ aristas de $D$.

Elijo sucesivamente $\lfloor c_0^* M^{0.1641}/\log M\rfloor$ parejas con $c_0^*>0$ fijo suficientemente pequeño para §8.3, sin repetir etiquetas extremas, reservando en cada una una cantidad $\asymp H_pH_q$ de candidatos distintos aún sin usar. Para justificar cada paso, las aristas incidentes en etiquetas extremas ya usadas son $o(|D|)$. En las restantes hay antes de descontar candidatos al menos $M^{2b+0.4179-o(1)}=M^{1.5821-o(1)}$ incidencias de candidatos. Los $O(M^{0.1641+0.4179}/\log M)=O(M^{0.582}/\log M)$ reservados anteriormente consumen a lo sumo $M^{1.58206+o(1)}$ de ellas. Más precisamente, como $H_p\asymp H_-$ en las etiquetas extremas, el promedio de los que quedan permite conservar una fracción fija de $H_pH_q$ por paso. Esto prueba la elección.

### 8.2. Sitios y compatibilidad entre parejas

Fijo cualquier $\rho$. Para cada pareja $e=pq$ elijo de forma independiente y uniforme un entero $x_e$ con
\[
               M/4\le x_e\le 3M/4,\qquad 1/4\le f_{x_e}\le3/4.
\]
Hay $\gg M$ posibilidades. Basta usar una fracción activa de (1) y separar el intervalo en bloques de su denominador $s_p=o(M)$. La fracción reducida recorre una malla y la perturbación respecto de $\theta$ es $\le c$ en todo $I$.

Las etiquetas $p,q$ se asignan al sitio $x_e$ y cada candidato reservado $r$ a $x_e+i s_p$ módulo $r$. Sea $S_e$ la unión, en los dos extremos, de todas las clases de $x_e$ módulo los pasos horizontales de las direcciones primitivas de (2), incluidas las primarias. Para cada extremo hay $O(1)$ direcciones de (2) porque en la base $v_p,v'_p$ sus dos coordenadas enteras son $O(1)$ por determinantes y las cotas de norma transformada. Así $|S_e|\ll M^{0.209}$. Por §7.3 y la unicidad de la visita a cada extremo, cada candidato visita exactamente los dos sitios requeridos de $S_e$ y su dirección de unión tiene norma primitiva transformada $\gg M^{0.4989}$, lo que excluye (2) para ese tercer lado. Para una etiqueta $l$ de la pareja o candidata de ella, la probabilidad de tocar $S_{e'}$ de otra pareja es
\[
                     O(M^{0.209}/l)
\]
condicionando en $x_{e'}$. Su residuo se obtuvo trasladando $x_e$ por una cantidad fija y cada clase de $l$ tiene $O(M/l)$ enteros admisibles. En particular el riesgo total de alguna interferencia de una etiqueta extrema con otra pareja es $O(M^{0.3282+0.209-a})=o(1)$. La fracción esperada de candidatos que interfieren en otra pareja es $O(M^{0.1641+0.209-a})=o(1)$. Hay una elección sin interferencias de extremos y con fracción $o(1)$ de candidatos defectuosos. Quito estos candidatos y las parejas que perdieron más de la mitad de su lista. Como los tamaños de las listas son comparables, quedan $\asymp M^{0.1641}/\log M$ parejas con las cotas pedidas.

Pongo $S=\bigcup_e S_e$ sobre las parejas restantes, $|S|\ll M^{0.3731}$. Desde aquí conservo solo los candidatos que se prescriban en cada lista. Las clases de los demás primos, incluidos los descartados, se elegirán de nuevo. Los extremos de una pareja no tocan $S_{e'}$ de ninguna otra, y un candidato conservado tiene en $S$ exactamente sus dos visitas de (6).

### 8.3. Muchos contactos en cada sitio y factores distintos

Para cada etiqueta extrema $p$ y cada sitio $y\in X_p$ voy a usar $\lfloor L_0/4\rfloor$ nuevas etiquetas activas de $D$ asignándoles la clase de $y$. Las elijo en grupos separados para cada incidencia, incluso para $p,q$ en su sitio común. En total hacen falta $O(c_0^* M^{0.1641+0.4179+0.0001}/\log M)=O(c_0^* P/\log M)$ etiquetas de $D$, con constante independiente de $c_0^*$. Elijo $c_0^*$ para que esta cantidad sea menor que $\gamma P/(4\log M)$. En todo momento excluyo de la elección las ya usadas, todos los extremos y cualquier $r$ con $r\mid y-z$ para algún $z\in S\setminus\{y\}$. Esta última lista tiene tamaño $\le|S|$, pues cada diferencia permite a lo sumo un primo. Cada nuevo primo toca así a lo sumo un sitio de $S$.

Marco las aristas de las parejas base y, en los sitios $0.1\le f_y\le0.9$, las aristas de $D$ inducidas por $p$ y su grupo nuevo. Para evitar repeticiones excluyo también antes de elegir cada grupo los vecinos de $p$ en $D$ que repetirían un factor ya usado en $p$. Un factor $\ell$ dado afecta a $O(M^b/\ell)=O(M^{0.0011})$ vecinos de una etiqueta activa. En efecto hay $O(\sqrt{pM^b}/\ell)$ determinantes positivos de (3) múltiplos de $\ell$. Cada uno determina la primera coordenada del vecino módulo $s_p$ salvo signo por invertibilidad de $h_p$. Eso deja $O(\sqrt{M^b/p})$ primeras coordenadas, cada una de una sola etiqueta. En $p$ llevo a lo sumo $1+(K_p+1)L_0$ factores, luego la nueva exclusión también tiene tamaño $o(P/\log M)$.

Queda disponible una parte de $D$ donde cada vértice, incluido $p$ al añadirlo, tiene $\gg P/\log M$ vecinos disponibles. De ella elijo el grupo de modo que en el subgrafo inducido junto con $p$ haya grado mínimo $\gg L_0$ y ninguna repetición de factor en un vértice. Para verlo muestreo primero independientemente con reemplazo. El riesgo de repetir vértice es $O(L_0^2\log M/P)$. Para $p$, y para cada posición de la muestra condicionada en su vértice, el número de vecinos entre las demás posiciones domina una binomial de parámetro inferior fijo $\delta>0$. La probabilidad de obtener menos de $\delta n/2$ en $n$ pruebas es $\le e^{\delta n/2}(1-\delta(1-e^{-1}))^n$ por Markov aplicado a $e^{-X}$. Esto admite unión sobre las posiciones. El riesgo de dos vecinos con el mismo factor en algún vértice es $O(L_0^3 M^{0.0011}\log M/P)$, al revelar el centro y un vecino y usar la cota anterior para el otro. Si uno de los vecinos es $p$, se revela primero ese vecino. Por tanto se puede elegir el grupo y continuar hasta el último.

El grafo marcado en sitios seguros tiene los grados por incidencia anunciados, incluido el sitio base donde hay una arista extra para cada extremo. Cada etiqueta extrema tiene $\gg K_p$ sitios marcados por el argumento de la malla de B-365 §3 aplicado con la ventana $[0.1,0.9]$ y $t_p$ posiciones en la clase. Incluso en un segmento primario por el sitio base todos sus sitios están en esa ventana. Las etiquetas nuevas tienen el grado requerido en su sitio marcado, pero no se garantiza que tengan otros sitios marcados. En particular, por la cantidad de grupos disjuntos en sitios marcados el grafo usa $\gg (M^{0.1641}/\log M)M^{0.4179}L_0\gg P/\log M$ etiquetas. En los sitios fuera de la ventana se asignaron igualmente las clases, de modo que la cantidad de contactos activos de los extremos es grande en todos sus sitios.

### 8.4. Completar la franja

Elijo para cada primo restante una clase que evite $S$. Esto es posible por $|S|<M^a$. Para garantizar a la vez $|U|\gg M$ tomo las elecciones independientes uniformes entre las clases permitidas. Las etiquetas ya usadas tienen masa recíproca $o(1)$. Hay $O(P/\log M)$ en $(P/C_0,P]$ y $O(M^{0.582}/\log M)$ candidatos reservados en la subfranja inferior. Para $x\notin S$ la clase de $x$ queda prohibida en a lo sumo $|S|$ de los demás primos, considerando $x-z$ para $z\in S$. En cada primo donde no está prohibida tiene probabilidad al menos $1/p$. Uniformemente la probabilidad de cubrir $x$ es por tanto al menos
\[
              1-\exp(-\log(b/a)+o(1)).
\]
Por esperanza existe la terminación indicada. Como las nuevas etiquetas de §8.3 tocan a lo sumo un sitio de $S$, las únicas etiquetas terceras con las dos visitas a los segmentos primarios son exactamente las prescritas. Tampoco hay otras visitas dobles a $S_e$ en sitios distintos por una misma etiqueta tercera. Las prescritas no tienen tercer lado de (2) por la cota de §7.3. Los grupos de §8.3 se pueden fijar independientemente de los subconjuntos prescritos, pues sus etiquetas pertenecen a la franja superior disjunta de la de los candidatos. La construcción da asimismo, con subconjuntos vacíos, un ejemplo sin ningún contacto doble de ese tipo, aun con los mismos grados inferiores y las mismas direcciones de las etiquetas extremas. Esto termina el teorema 3.

## 9. Ciclos cortos que sí se fuerzan dentro de los grupos

Doy una alternativa a la minoración de triángulos. Bajo la hipótesis del teorema 1 hay
\[
                        \gg L^4 M^{1.2137}
                        \tag{20}
\]
ciclos $p,r,q,s,p$ de $A$ con cuatro etiquetas distintas, cuatro sitios distintos y todas sus aristas internas a un grupo grande de B-365 §10. En cada uno, los contactos del lado de $r$ usan un mismo segmento primario de $r$, y análogamente los de $s$. En los otros dos vértices hay una conclusión cuantitativa sobre **la diferencia de niveles**. Para
\[
       a_r=x_{pr},\quad b_r=x_{qr},\quad
       a_s=x_{ps},\quad b_s=x_{qs}
\]
se tiene
\[
 \begin{split}
 Z(a_r)-Z(b_r)&=i_r v_r,\qquad
 Z(a_s)-Z(b_s)=i_s v_s,\qquad
 |i_r|\asymp H_r,\quad |i_s|\asymp H_s,\\
 Z(a_r)-Z(a_s)&=u_p v_p+w_p v'_p,\qquad
 Z(b_r)-Z(b_s)=u_q v_q+w_q v'_q,\\
 |u_p|,|w_p|&\ll H_p M^{-0.01},\qquad
 |u_q|,|w_q|\ll H_q M^{-0.01}.
 \end{split}
 \tag{21}
\]
En particular
\[
                  0<|\det(v_r,v_s)|\ll M^{-0.01}\sqrt{rs}.
                  \tag{22}
\]
Los factores de las cuatro aristas cumplen (3) y son distintos en cada vértice, pero $rs$ **no** puede ser arista de $G$ para $M$ suficientemente grande por B-365 (4).

**Prueba.** Retiro el $o(|A|)$ de aristas que no son internas a grupos grandes. Conservo $\gg LM$ aristas. La suma de $H_r$ sobre todos los segmentos primarios de todas las etiquetas, ponderando cada segmento de $r$ por $H_r$, es $O(\sum K_r)=O(M)$. Luego hay $\gg LM$ incidencias de arista con un segmento de grado $\ge\gamma LH_r$ para $\gamma>0$ fijo pequeño. Para cada una hay $\gg L H_r$ elecciones de una segunda arista en ese segmento a distancia de al menos $\gamma H_r/8$ pasos, porque cada sitio cuesta a lo sumo $L$. Se obtienen $\gg L^2 M H_-$ caminos $p,r,q$ en sitios distintos, con $|i_r|\asymp H_r$ como en (21). Oriento cada uno por $p<q$. Para cada pareja extrema un intermedio $r$ aparece a lo sumo una vez.

En cada $p$ los dos índices de sus puntos levantados sobre la base $v_p,v'_p$ respecto de un punto fijo tienen tamaño $O(H_p)$ por determinantes. Parto cada coordenada en $O(M^{0.01})$ intervalos de longitud $\le H_p M^{-0.01}$. Agrupo los caminos por $p,q$ y por las dos celdas así obtenidas para sus puntos extremos en $p,q$. Hay $O(M^{2b+0.04})$ grupos de caminos. Si su total es $N$, la suma de cuadrados de los tamaños es
\[
        \gg N^2/M^{2b+0.04}\gg L^4 M^{2+0.4179-2b-0.04}
                             = L^4 M^{1.2137}.
\]
Para cada camino hay a lo sumo $2L$ caminos con el mismo $p,q$ que repitan $a_r$ o $b_r$, por el grado de las incidencias extremas. El coste $2LN$ es despreciable porque $N/M^{2b+0.04}\gg L^2M^{0.00475}$. Una igualdad cruzada $a_r=b_s$ es imposible, ya que el sitio pertenecería a $X_q$ y sería $b_r$ por unicidad. Lo mismo vale en el otro sentido. Esto da cuatro sitios distintos y (21), con multiplicidad de recuento acotada para cada ciclo. Las aristas son internas, luego pertenecen todas al mismo grupo.

Al restar los dos vectores de la primera línea de (21) se obtiene un vector de norma transformada $O(\sqrt M M^{-0.01})$ por la segunda línea. Su determinante con $v_r$ tiene módulo $|i_s\det(v_r,v_s)|$. Dividiendo por $|i_s|\gg H_s$ resulta (22). Las direcciones son primitivas distintas por la unicidad del primo en la primera coordenada, así el determinante no se anula.

Para $r$ fijo hay $O(M^{b-0.01})$ posibles $s$ en (22), pues cada valor positivo del determinante permite $O(\sqrt{M^b/r})$ primeras coordenadas, como en §8.3. Hay por tanto $O(M^{2b-0.01})$ parejas de ese tipo. **Alguna pareja** $r,s$ participa en $\gg L^4 M^{0.0595}$ ciclos de (21). Esto no asegura que los ciclos usen los mismos dos segmentos de $r,s$ entre ciclos distintos.

### Primer paso siguiente

Para $r,s$ como en (22), cada vecino común $p$ de sus aristas en dos sitios distintos aporta el vector entero
\[
                 T_p=Z(x_{pr})-Z(x_{ps})=u_p v_p+w_p v'_p .
\]
En (21) los dos $T_p,T_q$ son cortos y $T_p-T_q=i_rv_r-i_s v_s$. Por tanto son iguales en el cociente por $\mathbb Z v_r+\mathbb Z v_s$ de orden $|\det(v_r,v_s)|$. La condición de igualdad se puede probar con una sola coordenada
\[
              \det(v_r,T_p)\equiv\det(v_r,T_q)\pmod {|\det(v_r,v_s)|}
              \tag{23}
\]
porque $v_r$ es primitivo. Para columnas de vecinos reales se necesita además igualdad de los dos segmentos, lo que equivale a igualdad de los términos $h_r x_{pr}-s_rY(x_{pr})$ y $h_s x_{ps}-s_sY(x_{ps})$ con los de $q$. En efecto la igualdad de cada término da una diferencia entera paralela al paso primitivo, y los puntos son seguros. Una coincidencia de (23) sola permitiría cambiar ambos términos.

Ensayaría primero una cota del segundo momento de las multiplicidades de esa **pareja de términos**, restringida a $T_p$ cortos y después de quitar las diagonales que repiten un sitio. En el cálculo se pueden usar las dos identidades
\[
   \det(v_p,T_p)=p w_p,\qquad
   \det(v_r,T_p)\equiv w_p\det(v_r,v'_p)\pmod{\ell_{pr}}
\]
y su análoga para $s$. Los dos módulos son distintos y los multiplicadores de $w_p$ son unidades por $\det(v_p,v'_p)=p$, (3) e invertibilidad de los pasos módulo $\ell_{pr},\ell_{ps}$. Conseguir $o(L^4 M^{1.2137})$ en la suma sobre (22) contradiría (20). El primer control adverso debe distinguir una coincidencia de (23) de la igualdad de ambos términos y mantener los sitios y los $w_p$ efectivos. El ahorro de (22) por sí solo deja la multiplicidad creciente anterior. No he probado la cota superior propuesta.

## 10. Aplicación al umbral y límite del avance

En la referencia original, el recuento de §5.3 antes de la tercera divisibilidad tiene exponente $0.084$, muy por debajo del $0.4179$ que puede tener una lista de candidatos **sin** el residuo original. El teorema 3 separa ambas cuentas con clases reales y da el fallo de deducir el tercer paso de la abundancia de las dos primeras divisibilidades, aun con los grados locales en todos los sitios extremos. Las etiquetas nuevas del ejemplo no forman el conjunto global de etiquetas de grado alto por segmento que da B-365 en la situación escasa. En ésta el teorema 1 muestra que bastaría forzar **un solo** tercer segmento auténtico en una arista de la selección refinada. La unicidad o el rango para realizaciones alternativas no lo fuerza. El teorema de ciclos da una condición necesaria distinta, todavía sin contradicción.

Detallo el margen condicional, como en B-365 §12.1. Si se excluyese toda sucesión con $|U|=o(M)$, por extracción habría $\delta>0$ tal que $|U|\ge\delta M$ para toda elección y todo $M$ suficientemente grande. En $[1,n]$ con una clase por primo de $(n^\zeta,n]$, $0<\zeta<1/e$ fijo, colóquense en último lugar los primos $l$ de $(n^u,n^v]$ donde
\[
 u=0.367880,\qquad v=0.367882,\qquad
 u\sum_{j=0}^9 1/j!-1=1277/907200000>0,\quad
 a(1-v)-v=2669/250000000>0.
\]
Luego $1/e<u<v$ y, para $b_l\in[1,l]$ primer sitio de esa clase, su longitud $M_l=1+\lfloor(n-b_l)/l\rfloor=n/l+O(1)$ cumple $M_l^a>n^v$ uniformemente para $n$ grande. Cada primo anterior $M_l^a<p\le M_l^b$ marca en la fila $b_l+(j-1)l$ exactamente una clase completa $j\equiv1+(c_p-b_l)l^{-1}\bmod p$ de $[1,M_l]$. Habría al menos $\delta M_l$ incorporaciones repetidas en esa fila. Si $D(x)$ es el grado total, $\sum_x(D(x)-1)_+$ cuenta cada incorporación posterior a la primera una vez. Por la estimación de primos de B-365 (9),
\[
 \frac1n\sum_x(D(x)-1)_+\ge\delta\log(v/u)-o(1)=\omega-o(1),
 \qquad
 \frac1n\sum_x D(x)=-\log\zeta+o(1).
\]
Los errores de longitud cuestan $O(\pi(n))=o(n)$. Para $\exp(-1-\omega)<\zeta<1/e$ habría así una proporción fija de huecos. Por monotonía del corte se obtendría $\limsup_n\varepsilon_n\le \exp(-1-\omega)<1/e$. Si hubiese casi coberturas con $o(n)$ huecos y cortes tendiendo a $1/e$, la capacidad sería $(1+o(1))n$, el exceso $o(n)$ y alguna fila final tendría fracción marcada por esa franja anterior tendiendo a cero por la misma suma ponderada. Por eso las condiciones necesarias anteriores son pertinentes también en ese caso. **Ningún valor positivo uniforme de $\delta$ queda demostrado aquí.**

## 11. Relevo, procedencia y controles

**Fuentes.** Ficha B-373 del catálogo en la cabeza indicada al inicio, clave de alcance `c588539096af0e520cc3dc24bd9abc6497c004dc2ae88ecd0a84a3e2488ee2c0`. Leídas y cotejadas las nueve fuentes fijadas, incluidos B-365, su dictamen y B-359. Cotejé los relevos y la evidencia pertinente. Lectura dirigida, parcial fuera de lo pertinente, del estado, del registro histórico y de los antecedentes suplementarios. Para §2 tomé el uso de traslaciones de [pendientes §§2–3](../../../concentracion/ronda5/pendientes.md) y [presionalta §1](../../../concentracion/ronda6/presionalta.md), con la versión de curva de B-241 §§3–4. La prueba de §2 prescinde de las estimaciones externas de puntos en curvas que aparecen en esos antecedentes. Las otras comparaciones suplementarias son con las lecturas de B-359 y B-362 y los informes de B-330, B-353 y B-362. No se usaron servicios externos ni se ejecutó Lean. Esta entrega no constituye revisión independiente ni verificación formal.

No hay remoto configurado. Cotejada por lectura la referencia local `main` hasta `bdb2a2124d5d41667168e59aaadb54f31b366a70`, versiones 170/15/359. La ficha B-373, las fuentes y los controles indicados abajo seguían idénticos a los de esta copia. No se modificaron las fuentes, la coordinación ni el estado.

**Ensayos.** El programa propio hace trece comprobaciones y en el modo de fallo prueba trece alteraciones, cada una con su motivo exigido. Son cálculos exactos finitos. No comprueban por enumeración la hipótesis asintótica ni la obligación de que aparezca una sucesión escasa.

* Se comprueban 37 condiciones racionales, incluidas las potencias de las dos cribas, la holgura de §7.4 y las constantes del traslado. Se contrasta la cuenta de niveles con 56 intersecciones de intervalos de medida total con multiplicidad $61153/469200$. La red de §5.2 usa $s=210,s'=330,W=12$, con $d_0=30,d_1=10$, para detectar la confusión de las dos primitividades.
* Se prueban las valoraciones de un menor de quince filas en el plano y otro de siete en una parábola. Se distingue la reducción que adquiere un factor lineal. Se comparan los dos signos de (12) con clases repetidas módulo 17, la doble inversión de Möbius con 35 matrices, la descomposición de 202 coincidencias en el módulo $204$, la inducción de caracteres en 72 casos y una identidad de Parseval sobre 80 frecuencias evaluada mediante sumas de Ramanujan.
* Para los casos grandes tomo $M=10^{14}$, $\theta=414213562373095048801688724209698/10^{33}$ y $\rho$ que pone fase $1/2$ en el sitio de partida. Los primos son mayores que $\sqrt M$ y cumplen (1). Compruebo la coprimalidad de los pasos de cada arista ensayada y la ventana del determinante de (3). Los primos y los factores **no** se exigen en las franjas de exponentes asintóticas. Tampoco se exige el intervalo corto de $i,j$ de (6).
* Con $(p,t,h)=(10006663,6255,25926321532)$, $(q,t',h')=(10047421,4637,19298164795)$ y $(r,t_r,h_r)=(10228943,3583,15181052472)$, el sitio $x=M/5$ y los pasos $i=1045,j=1073$ dan $y=85408302532925,z=69990953232921$. El determinante de la arista tiene módulo $3511$, el contenido es uno y $\kappa=1507228$ no es múltiplo de $3583$. Se comprueban los dos segmentos **completos** de longitudes 1598 y 2147, el cambio de clase de $r$ que evita ambos y la cuenta de §8.1 con un residuo compartido por dos vectores. En el caso de contraste de determinante $3209$ sí hay tercer segmento, con $\kappa=t_r=5706$.
* El ciclo tiene sitios $50000000000000,53836986838858,42245583672350,45034028889242$, factores señalados $193,5051,223,4007$, diferencias de pasos intermedios $150,211$ y módulo $77$ en (23). Se verifican las cuatro clases, los pasos, los dos niveles y sus congruencias en ambos factores. Es una prueba de las identidades, sin asumir la cota asintótica de los niveles.

**Ejecución.** Desde la raíz de la copia, estos comandos y sus salidas completas se reprodujeron también con `-O` a continuación de `python3`. Las salidas fueron idénticas byte por byte en ambos modos, sin salida de error. Códigos 0 y 10 respectivamente.

~~~text
python3 research/packets/terceros_segmentos/verificar.py
CONTROL_OK (37, '19977/20000', '1277/907200000') ((1507228, 1, 1, 1), (5706, 1, 0, 18)) (1598, 2147, 3743, 1) (56, '61153/469200') (30, 10, 51, 499) (20, 5, 9, 2) (119, 100, 10) (35, 2, '1726/11663') (202, (76, 48, 28, 26, 12, 12)) 72 (80, 916, 62288) (1629663, 2) (77, ((-21370, 212), (-22071, 219)))
python3 research/packets/terceros_segmentos/verificar.py --self-test
VIOLATION: altura de los índices, tercera divisibilidad, residuo que evita ambos segmentos, signo en los niveles, primitividad en la red, recta que divide la reducción, multiplicidad de residuos, dos condiciones de coprimalidad, factores no invertibles, carácter inducido, Parseval con frecuencia cero, segundo índice de la etiqueta candidata, congruencia del ciclo
~~~

Los SHA-256 de las salidas contando el salto final fueron

~~~text
2101105719183e1175ce0e3c2b5816903c260c48420e530885451c909f4e5c7c  positivo
6d94b3ba71f8fb9a0b06629fbcdba0c6ae402de2ffdbc453b7ed0f76c8c96bc8  negativo
~~~

Reproducidos asimismo los nueve programas de entrada de la lista final con los mismos cuatro modos, códigos, prefijos y comprobación de igualdad de salidas. Se usó Python 3.12.14 en Linux x86_64, límite de espacio de direcciones de 2000000000 bytes y límites de CPU y tiempo de pared de 7 segundos por proceso. Los tiempos de pared máximos observados en la última serie fueron 2.278 segundos en los 36 procesos de entrada y 0.495 segundos en los cuatro finales propios. Git 2.56.1. El control `python3 tools/check_public.py` dio código 0 y `3245 archivos, 540 módulos, 342 lemas y objetivos, 231 investigaciones y 5 reservas. Control local OK.` También se ejecutó `git diff --check`. Para los dos ficheros nuevos sin añadir al índice se usó además `git diff --no-index --check /dev/null` seguido de cada ruta, sin diagnósticos de espacios en blanco.

**Huellas SHA-256** de las nueve fuentes fijadas en la ficha, los ocho textos suplementarios, los nueve controles de entrada y el verificador de esta entrega.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
bb9665c5c5a24d4cc8b68da5da4d96a9e9acf47a53a1f8b0f77fe1bd7aeb2ae5  research/packets/segmentos_propios/alcance.md
10dc5bbe2cdc5edcdcee9f4313cc4a1dc9458b69d9fb8b94b9497a25b95ee658  research/packets/segmentos_propios/informe.md
ddef5eef29e11882591b92e2466ab7802831ebc4c0ab867f1808f354e2d3d34d  research/reviews/lectura_segmentos365/informe.md
185a8a83d6d7ec806df5d82aff7d6b6bd12777f7c5054e6f4067773e6abd8196  research/packets/arcos_incidencias/alcance.md
9f9d13f9b5b21eea4dd42da558d72de15afa34a5b217c54f0a641da728d82661  research/packets/arcos_incidencias/informe.md
76a8c49d69912f32fd5ddc974f94a6840ded26e56294f9216cae4aa8c84d9c4f  research/packets/rango_sin_segmentos/alcance.md
57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c  research/packets/anclas_rigidas/alcance.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6  research/packets/curvatura/informe.md
d54cbd560f6cf041edd68bfa4aa7c2ec73024a0cc6815809f308dd664e768f22  research/reviews/lectura_arcos359/informe.md
ad677b74ae3306937fc4194d35a747e6b92b08374664958d8d83d9fabc3d40d0  research/reviews/lectura_rango362/informe.md
533910a3a20dac2f15be1c577f38afd5025a629eb32008d99d65ebd6e0a876c3  research/packets/rango_sin_segmentos/informe.md
811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429  research/packets/anclas_rigidas/informe.md
08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4  research/packets/vecinos_fijos/informe.md
c6ab564027f058d8281463b956d3f39dbda435ad7f930621739fc864c4376c39  concentracion/ronda5/pendientes.md
65fb2bb3501ca174b5e421301df481190df5433becd4aabfc184107e44a81ace  concentracion/ronda6/presionalta.md
7c05b7d0efa76fd843c999c1d5c75694967c359b98a1bec2d77987c853ce7270  research/packets/segmentos_propios/verificar.py
5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7  research/packets/arcos_incidencias/verificar.py
8cb7580c0d49869e6f879335a0db9f62a1ee7790cdc1c0ca7b1763242e75af13  research/packets/rango_sin_segmentos/verificar.py
08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6  research/packets/anclas_rigidas/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
7867f714618db6dba76072b1ac8d68e7b400cd2e9828e7d2ea39fd6add8b6e74  research/reviews/lectura_segmentos365/control.py
2460373b67ab4644d525718fcd3d25a697095fec1731a4752b29951a432a4e56  research/reviews/lectura_arcos359/control.py
7bfd1660afddb8e703ce4508855d7a9a14d1d6ac1fa85deb230443e2462f0362  research/reviews/lectura_rango362/control.py
c74fc50bc15f528ee0d5b51ef43e0b6472a5f743c32a9d4cbe2c4ce83e54464e  research/packets/curvatura/verificar.py
ad46fc986ee55b46cc15615dd7c0dfe24f08a0beb80cd4960fccf5a2198c9a56  research/packets/terceros_segmentos/verificar.py
~~~
