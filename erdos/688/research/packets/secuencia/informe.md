# B-89 · Un conjunto de correcciones sin orden y rareza para menús fijos

Codex-secuencia, 26 de diciembre de 2026. Argumento escrito para revisión. Uso [OR](../orden/informe.md) con sus [precisiones](../orden/alcance.md) en los §§1–3. Los §§4–6 son independientes de OR.

**Resultados.** Una subasignación real sin orden y de masa a lo sumo el presupuesto de OR determina simultáneamente la franja. El decodificador es exhaustivo. La cota exacta de recuento deducible solo del juego es el volumen de una bola de Hamming ponderada. Para menús binarios prefijados se puede reducir el radio de recuento de $2w$ a $w+o(1)$ si hay $o(n)$ huecos, donde $w=\log(1/c)-1\ge0$. Hay además una estimación de rareza más fuerte que el recuento por bolas. Para $c$ fijo entre $0.36$ y $1/e$ (extremo superior excluido), cobertura completa y dos opciones arbitrarias distintas, fijas y equiprobables en cada primo por encima de $n^{0.97}$, la fracción extensible es
$$
 \le \exp\{-n^{ec}\exp(-O_c(\sqrt{\log n}))\}.
$$
La misma potencia límite vale con cualquier número fijo de opciones uniformes. En $1/e$ se obtiene $\exp(-\Omega(n(\log\log n)^2/\log^2 n))$. El resto de clases se puede elegir después. No se presupone que los menús procedan de coberturas.

## 1. Certificado simultáneo

Sea $P=\{p:n^c<p\le n\}$, $c$ separado de cero, $L=\log n$, $s(I)=\sum_{p\in I}1/p$, $C(I)=\sum_{p\in I}\lceil n/p\rceil/n$. Cada fila es una clase en $[1,n]$. Sea $F$ la familia de restricciones a cualquier $I\subset P$ que admiten extensión con $h\le zn$ huecos. Se puede intersectar con menús públicos. Para $z\le1/50000$ la masa de fallos garantizada por OR es a lo sumo
$$
 b=2(\log(1/c)-1+z)+z\log_2(1/z)+O((\log L)^2/L).
$$
En efecto $W/n=\log(1/c)-1+h/n+O(1/L)$ por recuento y Mertens, y la expresión crece en este intervalo. Se interpreta $0\log(1/0)=0$. Basta anunciar primero $I$ y completar. En adelante $b$ puede ser cualquier garantía válida. El decodificador no necesita saber la constante del error.

Para $V\ne\varnothing$ dentro de $F$ escribo $V_{pa}=\{x\in V:x_p=a\}$. Defino $d(V)$ como el máximo de cero y
$$
 1/p + \min(d(V_{pa}),d(V_{pa'})) \qquad(a\ne a',\ V_{pa}, V_{pa'}\ne\varnothing).
$$
La recursión disminuye el cardinal. Equivale a maximizar el mínimo peso de camino de un árbol binario lleno de consultas con hojas realizables, permitiendo parar en cualquier nodo. Se ve por inducción en la raíz y esto da monotonía por inclusión. Las etiquetas no se repiten en una rama. Contra cualquier predictor se sigue siempre una arista discrepante y se obtiene una palabra realizable. Así $d(F)\le b$. Recíprocamente, para cada $p$ hay a lo sumo una rama con $d(V_{pa})>d(V)-1/p$. Proponerla, o cualquier valor si falta, cobra cada fallo con una caída de al menos $1/p$. Esto demuestra la optimalidad en el juego con orden libre.

Dada $x\in F$, empezar con $V=F$ y elegir cualquier $p$ con
$$
 d(V)-d(V_{p x_p})\ge \tau_p/p, \qquad 0<\tau_p\le1.
$$
Guardar $(p,x_p)$ y pasar a esa rama. Al terminar el conjunto $S$ de primos guardados satisface $\sum_{S}\tau_p/p\le d(F)$. El lector intersecta **a la vez** las condiciones recibidas sobre $F$. En la familia resultante la única rama con dimensión estrictamente mayor que $d(V)-1/p$ es la correcta para cada $p$, por la parada y la unicidad anterior. Tomando $\tau_p=1$ no hay pérdida ni permutación que enviar. Esto cambia la regla de OR. Simular en otro orden las correcciones de su regla original no está justificado.

Dos formas de estabilidad son útiles.

* Con prioridad pública fija se puede comprimir cualquier muestra parcial realizable, buscando caídas solo entre las etiquetas de la muestra y conservando $F$ entero como universo. Suprimir cualquier conjunto de datos no guardados no cambia la secuencia, por inducción sobre la primera elección que podría cambiar. Las predicciones simultáneas recuperan toda la muestra. Si dos muestras se contradicen en un bloque pero coinciden fuera, al menos una guarda un dato de ese bloque, pues borrarlo entero de ambas daría el mismo certificado si ninguna lo usara.
* En un bloque $p\le Q$ con $\tau_p=1-\eta$, $0<\eta<1$, la rama correcta terminal supera en más de $\eta/Q$ la dimensión de cualquier competidora no vacía. Si $V'\subset V$ es otro estado terminal con el mismo refuerzo y $d(V)-d(V')\le\eta/Q$, su palabra coincide en todo el bloque. En efecto su rama correcta supera $d(V')-(1-\eta)/p\ge d(V)-1/p$. Sin anidamiento no se afirma proximidad.

Enumerar extensiones y familias es finito y puede ser prohibitivo. La reconstrucción no requiere que exista un único miembro de $F$ compatible con el certificado. Cuenta también la regla de parada.

## 2. Bits y limitación exacta del juego

Sean $k_p$ los tamaños de los alfabetos públicos. El propio conjunto de §1 con $\tau=1$ cuesta, por índice enumerativo, a lo sumo
$$
 \left\lceil\log_2\sum_{S\subset I:s(S)\le b}\prod_{p\in S} k_p\right\rceil
$$
bits (usar $d(F)$ por $b$ evita constantes desconocidas). Por bloques $I_j\subset(P_j,Q_j]$ disjuntos que particionan $I$, con $N_j$ etiquetas y $e_j$ guardadas, basta enviar los $e_j$ en $\lceil\log_2(N_j+1)\rceil$ bits cada uno, seguido del rango del soporte en $\binom{N_j}{e_j}$ posibilidades y el índice mixto de sus valores en $\prod_{S\cap I_j}k_p$ posibilidades, redondeando cada longitud hacia arriba. Se cumple $\sum e_j/Q_j\le b$. Así se cobra la localización y se elimina el posible factor $e_j!$ de un orden arbitrario. Una prioridad elegida por el autor no necesita transmitirse.

Para contar palabras o enviar un índice global se mejora a
$$
 |F|\le B_I(b):=\sum_{S\subset I:s(S)\le b}\prod_{p\in S}(k_p-1). \tag{1}
$$
En un orden público codificar solo los fallos del predictor, indicando el rango del valor entre los distintos del propuesto (se propone dentro del alfabeto). El lector intercala los aciertos. Para el índice global pueden enumerarse las palabras y después recuperar el certificado canónico. La familia abstracta de todas las palabras que difieren de una referencia en masa $\le b$ alcanza (1) y admite la propuesta constante en todo orden. Ni refuerzo ni desempate pueden mejorar universalmente ese número a partir del juego. En particular para un bloque binario de $N$ etiquetas con $bQ\le N/2$, (1) cuesta a lo sumo $\lceil N H_2(bQ/N)\rceil$ bits por el binomio aplicado con probabilidad $bQ/N$, donde $H_2$ es la entropía binaria. Para $b$ fijo positivo la franja $(n/2,n]$ entera cabe en el presupuesto eventualmente y puede costar $\sim n/(2\log 2)$ bits con alfabetos completos por el teorema de los números primos. Es una barrera abstracta.

Para clases reales, si existe siquiera una asignación con $h_0$ huecos, cambiar arbitrariamente un conjunto $S$ de clases deja a lo sumo $h_0+nC(S)$ huecos, quitando sus filas antiguas. Esto da una bola interior condicional para un umbral relajado. En particular en $S=(n/2,n]$ se pueden necesitar esos bits extra aun admitiendo solo $O(n/L)$ huecos adicionales. No se afirma existencia en el umbral original.

### Ahorro en bits sobre una cola completa

Para precisar la escala de (1), tomar $I=(n^r,n]\cap P$ con $c\le r$ fijo y $b>0$ fijo. Si $k_p=k\ge2$ constante, poner $q=1-1/k$, $a=\exp(-b/q)$ y suponer $r<a$. Si $k_p=p$, poner $a=\exp(-b)$ y suponer también $r<a$. La diferencia entre los bits brutos y el logaritmo binario de (1), sin redondear, es respectivamente
$$
 \log_2\frac{\prod_I k_p}{B_I(b)}=
 \begin{cases}
 \Theta(n^a/L)&(k_p=k),\\
 \Theta(n^a)&(k_p=p).
 \end{cases}
$$
Esto cuantifica el ahorro garantizado por el juego y alcanzado en su ejemplo abstracto. No se sustituye un presupuesto con error $o(1)$ por su límite dentro de una potencia sin modificar el error del exponente.

En efecto, la razón inversa es la probabilidad de caer en la bola bajo letras uniformes independientes. Para $y_\pm=e^{\pm D}n^a$, con $D$ fijo grande, las masas de las colas son $\log(1/a)\mp D/(aL)+O(1/L)+O_D(L^{-2})$ por Mertens. Para la cota inferior de probabilidad basta forzar coincidencia con el centro hasta $y_+$. El precio en bits es $O(n^a/L)$ o $O(n^a)$ por Chebyshev. En el caso completo la masa restante ya cabe y en el caso constante su masa media de fallos queda por debajo de $b$ en $\gg 1/L$, con varianza $O(1/(y_+ L))$, de modo que basta perder otro factor dos por Chebyshev.

Para la cota superior contar solo $p>y_-$, abreviando $y=y_-$. Con $k$ fijo la media supera $b$ en $\gg 1/L$ y Hoeffding da $\exp(-\Omega(y/L))$. Con alfabetos completos hacen falta coincidencias de masa $\gg 1/L$. Su logaritmo de función generadora en $\theta=ayL/2$ es a lo sumo
$$
 \sum_{p>y}\frac{e^{\theta/p}-1}p
 \le \theta e^{\theta/y}\sum_{p>y}p^{-2}
 =O(n^{a/2})=o(y).
$$
Markov da $\exp(-\Omega(y))$. Esto concluye ambas estimaciones.

## 3. Menús dependientes del pasado

Si la próxima etiqueta y sus opciones dependen del pasado y la probabilidad máxima condicional de cada valor es $\le1-q$ con $q>0$, en cada turno el fallo tiene probabilidad condicional al menos $q$. Para un conjunto fijo de etiquetas en orden adaptativo, la probabilidad de extensión es a lo sumo
$$
 \inf_{t\ge0}e^{tb}\prod_{p\in I}(1-q+qe^{-t/p}).
$$
En efecto dividir la exponencial de menos $t$ veces la masa acumulada de fallos por el producto de los factores ya usados da una supermartingala. En el éxito esa masa es $\le b$. Para un subconjunto $J$ prefijado se puede contar solo sus fallos. Si $q s(J)-b\ge\xi>0$ y $p>y$ en $J$, Hoeffding condicional da $\exp(-2\xi^2/\sum_J p^{-2})\le\exp(-\Omega(\xi^2 y\log y))$, pues la suma es $O(1/(y\log y))$ por Chebyshev y bloques diádicos. Así en una cola completa de exponente inferior $r$ se puede usar cualquier $y=n^a$ con $r\le a<1$ y $q\log(1/a)$ estrictamente mayor que el límite superior de $b$. Los siguientes apartados requieren menús fijos e independencia.

## 4. Distancia a las mezclas extensibles

Fijar $J\subset P$ y en cada $p\in J$ entre dos y $k$ residuos distintos, $k$ constante. Escoger independientemente y uniformemente uno por primo. Se admiten también leyes independientes con cualquier átomo de probabilidad $\le1-\rho$, $\rho>0$ fijo, usando $\rho=1/2$ en el caso uniforme. Escribir $O=P\setminus J$. Para $K\ge1$ entero poner $B=\rho^{-K}$. Para cada posición $x$ sean $m(x)$ el número de menús que pueden cubrirla y $r(x)$ la probabilidad de que sobreviva a $J$. En $A=\{m\le K\}$ se cumple $r(x)\ge 1/B$ por independencia. Además
$$
 |A^c|/n\le k C(J)/(K+1).
$$
Para la mezcla $X$ usar el peso
$$
 Z_x=1_A(x)1_{\{x\text{ sobrevive a }X\}}/r(x)
$$
con valor cero fuera de $A$. Su media es $1_A(x)$. Para una fila $T$ exterior o para el intervalo completo $T_0$, sea $E_T=\sum_{x\in T}(Z_x-1_A(x))$.

Sea $t\le n$ un umbral de control para las filas exteriores. Defino
$$
 R=\frac{|E_{T_0}|+\sum_{q\in O,q\le t}\max_{T\text{ de }q}|E_T|}n,
 \qquad D(X,Y)=\sum_{p:X_p\ne Y_p}\lceil n/p\rceil/n.
$$
Para **toda** mezcla $Y$ extensible con $\le zn$ huecos se cumple
$$
 1-C(O)-\frac{kC(J)}{K+1}-R
 \le B(z+D(X,Y))+(B-1)C(O\cap(t,n]). \tag{2}
$$
En efecto, al volver de $Y$ a $X$ manteniendo la extensión se pierden a lo sumo $nD(X,Y)$ puntos. La suma total de $Z$ es al menos $|A|-|E_{T_0}|$. Los puntos de peso positivo deben quedar en filas exteriores o en los huecos. Una fila controlada pesa a lo sumo su longitud más $|E_T|$, las demás a lo sumo $B$ veces su longitud. Esto prueba (2) sin hacer un recuento de las posibles extensiones.

**Concentración simultánea.** Para $J$ no vacío poner $u=\min J$. Tomar $M_{T_0}=\lceil n/u\rceil$ y $M_T=\lceil n/(uq)\rceil$ para cada fila de $q$. Por coprimalidad, el número $l_p$ de puntos de $T\cap A$ tocados por el menú de $p$ es $\le k M_T$. Además $\sum_{J} l_p\le K|T|$. Cambiar una respuesta modifica $E_T$ en a lo sumo $Bl_p$. La desigualdad de diferencias acotadas y la unión sobre a lo sumo $n^2+1$ pruebas dan, con probabilidad $1-O(n^{-4})$,
$$
 |E_T|\le 2 B\sqrt{k K L M_T |T|}\quad\text{en todas las pruebas}.
$$
En particular, uniformemente para $n^c\le t\le n$,
$$
 R\ll B\sqrt{k K L}\left(u^{-1/2}+\frac{\sqrt{t/n}}{L}\right). \tag{3}
$$
En efecto $\sqrt{M_T|T|}/n\ll 1/(q\sqrt u)+1/\sqrt{nq}$ y $\sum_{q\le t}q^{-1/2}\ll\sqrt t/\log t$ por suma diádica sobre primos. Para $T_0$ basta $O(u^{-1/2})$. La constante implícita admite un mínimo fijo positivo para $c$.

**De distancia a rareza.** Sea $f(X)$ la mínima distancia $D$ a las mezclas extensibles, salvo familia vacía donde la probabilidad buscada es cero. Si (2)–(3) fuerzan $f\ge d>0$ con probabilidad al menos $1/2$, entonces $\mathbb E f\ge d/2$. La distancia a un conjunto es 1-Lipschitz para $D$. Aplicando otra vez diferencias acotadas, ahora a $f$, para $J\subset(y,n]$ se obtiene
$$
 \Pr(X\text{ extensible})\le
 \exp\left(-\frac{d^2}{2\sum_{J}(\lceil n/p\rceil/n)^2}\right)
 \le \exp(-\Omega(d^2 y\log y)). \tag{4}
$$
Aquí $\lceil n/p\rceil/n\le 2/p$. El error polinómico de (3) **no** se suma a (4). Solo se usó para asegurar una media grande.

## 5. Consecuencias

**Masa de libertad y bits binarios.** Tomar $t=n/L^2$, $K$ fijo. Por Mertens y Chebyshev $C(O\cap(t,n])=O(\log L/L)$, $C(I)=s(I)+O(1/L)$ uniformemente, y (3) es $o(1)$. Si se extienden todas las combinaciones con $z=o(1)$, tomando $Y=X$ en (2) se deduce
$$
 (1-k/(K+1))s(J)\le w+o(1),\qquad w=\log(1/c)-1.
$$
Haciendo crecer $K$ tras el límite, $s(J)\le w+o(1)$ uniformemente. Más generalmente con $z$ fijo se añade $Bz$ a la derecha antes de pasar al límite. Si $s(J)\ge w+\xi$ con $\xi>0$ fijo y $z=o(1)$, elegir $K$ grande fijo fuerza distancia positiva y (4) aun con $y=n^c$. Esto vale también si se analiza solo una subfamilia de los primos aleatorios, dejando libres todos los demás.

En menús binarios fijos sobre $I$ sea $G$ el conjunto de palabras extensibles. Un conjunto $J$ que realiza todas las restricciones binarias de sus coordenadas en $G$ tiene la cota anterior. El número de palabras de $G$ no supera el número de tales conjuntos. En efecto al separar la última coordenada en dos familias de prefijos, la unión realiza restricciones sin esa coordenada y la intersección permite añadirla a cada conjunto que realiza. Por inducción se cuentan al menos el cardinal de la unión más el de la intersección, con base inmediata en cero coordenadas. De aquí $|G|\le B_I(w+o(1))$ para alfabetos binarios, con índice global de $\lceil\log_2 |G|\rceil$ bits si no es vacío. Este radio mejorado es de recuento, sin afirmar una subasignación simultánea del §1 de ese peso.

**Cola a potencia casi óptima respecto al umbral de masa.** Sea $0.36\le c<1/e$ fijo, $\alpha=ec$, $z=0$, $K=\lceil\sqrt L\rceil$, $y=n^\alpha\exp(-D_0\sqrt L)$ y $J=P\cap(y,n]$. Se toma $t=y$ y no quedan filas exteriores sin controlar. Como $\alpha>0.97$, se puede olvidar la aleatoriedad hasta $y$ en el enunciado inicial. Por Mertens
$$
 1-C(O)=1-\log((\log y)/(cL))+O(1/L)
 = D_0/(\alpha\sqrt L)+O_{D_0}(1/L).
$$
El término $kC(J)/(K+1)$ es $O_k(1/\sqrt L)$ con constante independiente de $D_0$. En (3), $B=\exp(O_\rho(\sqrt L))$ y $\alpha<1$, luego $R=o(1/\sqrt L)$ en el suceso indicado. Escogiendo $D_0$ fijo bastante grande sirve $d=1/(B\sqrt L)$ en (4). Esto da la cota anunciada. Para $z=o(1)$ sin tasa, cualquier $a\in(0.97,ec)$ fijo da $\exp(-\Omega_a(n^a L))$ usando $y=n^a$ y un margen fijo en masa.

**Extremo $c=1/e$.** Tomar $y=t=n/L$, $J=P\cap(y,n]$, $K$ fijo con $k/(K+1)<1/2$. Entonces $C(J)=\log L/L+O(1/L)$, $1-C(O)=\log L/L+O(1/L)$ y (3) da $R=O_{k,K,\rho}(1/L)$. Sirve $d=(\log L)/(4BL)$ para $z=o(\log L/L)$, que da la segunda estimación inicial por (4).

## 6. Comparación y controles

[Revelación](../../../concentracion/ronda3/revelacion.md) ofrece listas tras conocer una semilla y da rareza bajo clases uniformes en el alfabeto completo. [Entropía](../../../concentracion/ronda3/entropia.md) obtiene para cobertura exacta una cota uniforme en el corte, más fuerte en sus factores secundarios y en el extremo. Aquí se permiten menús predeterminados incluso de tamaño dos, donde una lista de tamaño dos podría no restringir nada. Para una elección uniforme en todos los residuos se puede sortear primero un par uniforme sin reposición y después un bit justo por primo, independientemente. Esto transfiere nuestras cotas a ese caso, con las pérdidas expuestas. Las tasas de §5 para $c$ fijo no son uniformes al tender $c$ a $1/e$.

[Acopladas](../acopladas/informe.md) se plantea generar perfiles de coste pequeño en dos bandas bajas desde tablas de una subfranja. Aquí el certificado recupera la palabra exacta extensible y puede usar posiciones de cualquier banda. No produce una tabla económica desde una banda prescrita ni se utiliza aquella propuesta como premisa.

El control local en [verificar.py](verificar.py) agota las familias no vacías sobre alfabetos $(2,2,2)$ y $(3,2)$ con pesos enteros $(2,3,5)$ y $(3,1)$, todas sus palabras, prioridades naturales y factores $1,2/3$. Contrasta (1), reconstrucción y borrado. Para $n=11,34,35,36,101,1001$ usa los tres menús binarios del programa, extensión por 3, $K=1,2,3$ y todas las parejas de mezclas, comprobando medias, oscilaciones y (2) con todos los exteriores controlados. También se comparan volúmenes exactos con restricciones a colas de $(3,5,7,11)$ para tres alfabetos y todos los radios realizables. El modo negativo reduce en uno la bola del cubo lleno. Se observaron código 10 y `VIOLATION:` al alterarla, y código 0 con `CONTROL_OK` en la ejecución normal. El recibo local de ejecución no certifica el análisis asintótico. No hay revisión independiente ni prueba Lean de este paquete, ni exclusión de una cobertura aislada.
