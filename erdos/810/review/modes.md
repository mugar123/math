# Revisión de los modos persistentes, los huecos y las recoloraciones

28 de diciembre de 2026. Revisión adversarial interna por `/root/review_modes`, agente sin historial de los autores. Los cálculos de este informe se hicieron con un [programa independiente](modes-check.py). No se emplearon los experimentos de los autores.

**Dictamen.** Acepto los resultados parciales de las cuatro notas en las versiones consignadas abajo y la observación del apartado 9 de [la revisión de los mosaicos](tiles.md). La objeción al paso de la recurrencia de entropía está resuelta. No quedan objeciones abiertas sobre estos enunciados. Este dictamen no acredita prioridad ni constituye una formalización en Lean.

La [pregunta 810](https://erdosproblemaday.com/problem/810) exige una misma densidad positiva para todos los órdenes suficientemente grandes. La condición excluye colores repetidos en cualquier ciclo de cuatro vértices distintos, tenga cuerdas o carezca de ellas. Para entender el alcance de las hipótesis de tabla, una bipartición aleatoria conserva en media la mitad de las aristas. En cada parte, el número de parejas de vecinos de igual color, sumado sobre los centros, es a lo sumo el número de parejas en la parte opuesta. Cada una tiene a lo sumo un centro de ese tipo, pues cualquier vecino común adicional cerraría un ciclo prohibido. Por tanto se pueden borrar los grupos de tamaño mayor que una constante grande $D$ perdiendo $O(n^2/D)$ aristas. Con multiplicidad acotada en cada extremo se puede conservar una fracción fija y hacer propia la coloración eligiendo un emparejamiento por color de forma voraz. Rellenando con líneas vacías se obtiene una tabla cuadrada. Ni la casi totalidad de las filas por color ni las condiciones adicionales de dispersión y rango resultan de esta reducción.

## 1. [Una máscara para todas las potencias](../team/810/orquestador/recurrencia_intercambios.md)

En la proyección por clases de filas la columna sigue siendo visible. El refinamiento por signos del test de corte gana más de $1/j^2$ en energía porque el producto de los dos multiplicadores tiene norma a lo sumo uno y es medible en la proyección nueva. Esto acota el número de partes a cada nivel fijo. La diagonalización de las energías se puede hacer por niveles enteros, exigiendo error menor que $1/j$ para la energía del nivel $j$ al empezar a usarlo. La identidad (4) se sigue por Pitágoras. No se toma un supremo en niveles crecientes en el paso de los términos mixtos. Fijada la partición de nivel $j$, cada clase $I$ de $u$ aporta al test sobre $B(x,y)$ los factores
$$
 d_z(x) A_{\mathcal P_j}(u_I,p_zx),\qquad 1_{\{y\in p_z(I\cap D_z)\}},
$$
con $u_I\in I$. Sólo después del límite superior en $n$ se deja crecer $j$.

Intenté forzar una pérdida por las clases pequeñas. En $\Psi$ la masa de una casilla es a lo sumo $C/n^2$ incluso en una clase unitaria, por la cota de marca aplicada antes de sumar en $u$. La masa total es al menos $\delta^2$ por convexidad, y cada uno de los dos fallos de densidad menor que $t$ cuesta a lo sumo $Ct$ porque el valor proyectado en el cruce coincide con el de la marca en la misma columna. Así la constante $b$ precede a la elección de $j$. El cambio de los dos factores a $W$ cuesta a lo sumo $2C\|W-A_{\mathcal P_j}\|_2$. Tras perder a lo sumo $b/4$ en clases pequeñas, en las demás se multiplica el peso por $|I|/n\ge b/(4k)$ para recuperar una parte de $\Lambda(W,W)$. El resto es no negativo. Esto da el signo estricto de (2).

En las dos aplicaciones de Cauchy se conserva el dominio de $p_z$ en las cuatro variables. El cambio de las dos imágenes da el operador doble con la misma ley en ambos factores. En particular se obtiene $|\Lambda(B,B)|^4\le\|TF_B\|_2$. La medida espectral positiva de $F_B$ tiene masa a lo sumo uno. El momento de orden $2l$ domina la potencia $l$ del segundo momento, lo que da $a^{8l}$. Para $L_D$ basta el primer momento en valor absoluto y se obtiene $a^{2l}$. El argumento vale simultáneamente para cada $l$ sin cambiar la máscara.

En (5) fijar $w$ deja exactamente un test de corte por término, de coste $M^2$. El resto admite los tres multiplicadores de la norma triangular. En el ejemplo de cola singular, después de elegir $m$ se puede descartar un umbral $\eta$ con $m\eta^2$ pequeño. Las funciones singulares conservadas tienen norma uniforme acotada por $\|k\|_\infty/\eta$ y el error cuadrático medio domina el error de la prueba.

El filtro de grado $m$ tiene multiplicador $s(1-s^2/C_0^2)^m$ para $0\le s\le C_0$. Cada término de grado positivo en $K_w^*K_w$ separa los extremos del camino al fijar los vértices interiores. La suma de los costes de sus coeficientes es $C_0(2^m-1)$. Por tanto la sustitución en (3) es válida para cada $m$ fijo. Cauchy en $(x,y)$ elimina el único factor común y produce dos copias independientes de $w$. Quedan factores separados por coordenada, dando el **producto puntual** de (7). La identidad de la norma de caja se obtiene sumando primero el producto en los cuatro vértices de un rectángulo y luego su cuadrado en los dos índices de enlace. El orden de los límites en (8) permite escoger un $m$ fijo que contradiga (7) en la subsucesión. No se necesita uniformidad de la pérdida exponencial en $m$.

## 2. [Dispersión alternante](../team/810/orquestador/dispersion_alternante.md)

El cambio de base actúa por congruencia sobre las formas. Para una forma sin condicionar y $x\ne0$, $\Pr(Lx=0)=q/n$. El núcleo no trivial contiene al menos $q^2-1$ vectores no nulos por paridad del rango, de modo que condicionar cuesta un factor acotado. Para $r$ vectores independientes hay $rd-r(r+1)/2$ coeficientes libres en las columnas prescritas. Pasar a $r$ puntos afínmente independientes usa $r-1$ diferencias y una traslación. En particular, las solicitudes dobles de celdas distintas tienen probabilidad $O(n^{-2})$ por símbolo. Esto permite la inclusión-exclusión uniforme con un número acotado de celdas aun cuando se distingue el prefijo anterior a $i$ del resto.

En las filas independientes la selección inicial sólo condiciona $v_i,t_i$. La evaluación de $L_i$ conserva la ley uniforme en el hiperplano sin el origen. Dado $t_i$, los dos productos en los cruces tienen media aritmética $t_i$ en el cuerpo. Los dos pertenecen a $S$ exactamente cuando coinciden. El factor de supervivencia de las dos marcas da la integral de la nota. La estimación de variación por sustitución de una terna cuenta tanto las marcas cambiadas como las parejas supervivientes con cruce cambiado. Son $O(n^2)$ sumandos de tamaño acotado antes de dividir por $n^3$. La desigualdad de Efron y Stein para las $n$ ternas independientes da varianza $O(1/n)$. La estimación de corte usa el cuarto momento no negativo de los rectángulos y la ortogonalidad de caracteres.

Para los octaedros ordinarios, al dejar libre un símbolo de aparición única las otras tres permutaciones forman una biyección fija incluso si se repiten. El segundo momento del número de coincidencias se controla con las probabilidades de prescribir una y dos imágenes. Los patrones restantes son $O(n^2)$ y cada uno tiene a lo sumo $n$ copias. Markov con una constante grande deja probabilidad positiva compatible con los demás sucesos.

El núcleo poblacional se puede separar usando independencia afín en los cuatro argumentos $x,u,p^{-1}y,p^{-1}v$, que son uniformes independientes para un origen uniforme y $p$ fija. El sumando excepcional tiene masa $O(1/n)$. En la traza décima del promedio centrado, la cancelación de un índice solitario sólo requiere condicionar en todos los demás, sin intercambiar factores. La dimensión $n^4$ deja una esperanza $O(1/n)$. En cada palabra mixta el término con el núcleo acotado se controla en Hilbert–Schmidt por la norma de operador del promedio centrado. Para el excepcional bastan las sumas absolutas por filas y columnas. Si $k_5$ es el núcleo empírico, la masa de $(k_5-C_*)_+$ tiende a cero. La truncación y el error se propagan a cualquier potencia posterior por sumas a lo sumo uno. En $k_l>2C_*$ el error positivo cubre al menos la mitad de la masa. Así se controlan caminos con su multiplicidad, incluidos los que quedan al restringir las clases de símbolos.

Se puede entender $n$ símbolos como una paleta. Incluso para exigir que todos aparezcan, en una realización densa se pueden separar a lo sumo $n$ marcas unitarias de clases que tengan sobrantes y asignarles los nombres faltantes. Se refina la partición en colores. Los octaedros sólo pueden disminuir. Los pasos parciales de cada clase se dividen en subpasos con dominios disjuntos, así que las multiplicidades de caminos tampoco aumentan. La máscara queda fija y cada media cambia en $O(1/n)$ por las $O(n^2)$ parejas afectadas. El ejemplo usa órdenes $7^d$ con $d$ par y tiene infracciones de densidad normalizada positiva.

### Comprobación propia de las esperanzas a tamaño finito

Para explicar el control exacto, pongo $D=sn(n-q)$. Un símbolo adicional solicita a la vez las dos marcas diagonales fijadas con probabilidad $q/D$, pues se prescribe una diferencia no nula en un hiperplano de $n/q-1$ opciones, una traslación y un umbral. Lo mismo vale en los dos cruces si ambos están permitidos, pues sus productos son entonces iguales. Las solicitudes de casillas adyacentes se excluyen. Si se pide además que $r$ cruces permitidos permanezcan vacíos, la probabilidad media de conservar ambas marcas y cumplir ese requisito es
$$
 b_r=\frac1n\sum_{i=1}^n
 \left(1-\frac{2+r}{sn}+\frac{q(1+1_{r=2})}{D}\right)^{i-1}
 \left(1-\frac r{sn}+\frac{q1_{r=2}}{D}\right)^{n-i}.
$$
Sea $t_j$ la esperanza con $j=0,1,2$ indicadores $A$ en los cruces y unos en las demás posiciones de prueba, manteniendo las marcas en la definición de $\Lambda$. En los tres $t_j$ la diagonal aporta
$$
 \frac{n+(n-1)sn/q}{n^3}\big(1-(1-1/(sn))^n\big).
$$
Una vez fijadas dos solicitudes en filas distintas, sean $I,J$ las probabilidades de que esté permitido el primer cruce y de que lo estén ambos. Cada una de las dos clases de filas de la tabla siguiente aporta a $(t_0,t_1,t_2)$ su peso por $(b_0,I(b_0-b_1),J(b_0-2b_1+b_2))$. Escribo $z=(n/q^2-1)/(n/q-1)$ y $w=(n/q^2)/(n/q-1)$.

| Filas distintas | Peso incluidas ambas solicitudes | $I$ | $J$ |
|---|---|---|---|
| Independientes | $(n-1)(n-q)/(n^2 q^2)$ | $z+(s-1)w$ | $z$ |
| Dependientes | $q(n-1)/(n^2 qs)$ | $1$ | $1$ |

En las dependientes el umbral debe ser cero y se impone una sola ecuación no trivial a la traslación. En las independientes $z,w$ son las probabilidades de una evaluación nula y de un valor no nulo fijo. El programa comprueba la fórmula en orden 49 enumerando las 882 ternas y sus 56 742 parejas ordenadas de solicitudes. Para el centrado de la nota se usa $t_2-2pt_1+p^2t_0$ con $p$ acotado por sumas alternadas. Las partes enteras inferiores de esta esperanza multiplicada por $10^{12}$ son $2\,137\,027\,209$ en orden 49 y $-7\,204\,650$ en orden 2401. Este cálculo de control afecta a las esperanzas y no acredita por sí solo las propiedades simultáneas de una realización.

## 3. [Rango de los cruces con dos huecos](../team/810/orquestador/rango_huecos.md)

Para rango $r$ fijado, el error de Frobenius mínimo al cuadrado es la suma de los cuadrados de los valores singulares posteriores a $r$, por Eckart–Young. Minimizar tras añadir $nr$ da exactamente $K$. La equivalencia con una cola de energía positiva sigue descartando a lo sumo $\rho n^2/2$ del coste en un sentido. En el otro, si la cola empieza por encima del umbral, los primeros $\lfloor an\rfloor+1$ términos ya pagan $n$ cada uno.

En las proyecciones sobre las gráficas, $\|P_X-P_Y\|_F^2=2(n-\operatorname{tr}P_XP_Y)$. Los dos bloques no diagonales tienen el mismo coste. La matriz $E_Y^\top C_X$ es contracción y está factorizada mediante $X-Y$ entre dos contracciones. Por la caracterización minimax, cada valor singular es a lo sumo el mínimo de uno y el valor correspondiente de $X-Y$. Esto comprueba el factor exacto en (2). El filtro racional tiene multiplicador $s/(1+s^2/n)$, con máximo $\sqrt n/2$. El recorte pierde a lo sumo $t^2/4$ en una entrada de valor $t$ y $\|B\|_F^2\le\langle A,B\rangle_F$. También $s^2/(1+s^2/n)\ge\min(s^2,n)/2$, que confirma (3).

En el lema de entropía son importantes dos uniformidades.

* Si una fila próxima tiene norma normalizada al menos $\theta$, su producto normalizado con la fila de referencia, usando $B$ en la próxima, es al menos $\theta^2-\sqrt{2\epsilon}$. La suma de los cuadrados de esos productos es a lo sumo uno. El mismo cálculo sirve para columnas. Si la predicción se anula, la fila o columna verdadera tiene norma menor que $3\theta$. En otro caso las cuatro normas superan o igualan $\theta$. Para el segundo cambio de coordenada se cuenta cada fila predicha a lo sumo $J$ veces al sumar sobre filas verdaderas de norma al menos $\theta$. Cada columna tiene a lo sumo $J$ vecinas admisibles. Así se obtiene $6\theta+J\epsilon+J^2\epsilon$ con un mayorante **independiente de la predicción**.
* La ley de la muestra condicionada en el producto sigue siendo uniforme independiente tras aplicar las permutaciones coordenada a coordenada. Las distancias están en $[0,2]$, así que Hoeffding y la unión sobre ambas listas de parejas cuestan a lo sumo $4n^2\exp(-k\epsilon^2/32)$. El error esperado del candidato verdadero se acota por $\sqrt L\,s$ usando el espectro en $[-1,1]$. En las coordenadas buenas se suman dos errores empíricos de $\epsilon/4$ y un error de estimación de $\epsilon/4$. Los fallos cuestan $o(1)$ en la media sobre **cualquier** emparejamiento, aun elegido tras ver la palabra, pues cada coordenada aparece a lo sumo una vez.

Para el índice oculto, la regla de la cadena da un $j$ determinista. La ley conjunta de índice, prefijo, muestra y mensaje tiene divergencia respecto a la ley con índice fresco igual a la información condicional indicada por independencia inicial. Para un test acotado por uno en valor absoluto, Pinsker en logaritmos naturales da diferencia a lo sumo $\sqrt{2I}$. La predicción sólo usa esos datos. En el índice real se puede suprimir el paso $j$ en sus marcas, que son puntos fijos. En el fresco se conserva ese paso. En ambos casos la palabra restante es independiente del índice de prueba, de modo que el coste medio del mayorante universal es a lo sumo $C_1\|G\|_1$. La diferencia de paridad da $2\gamma$ en valor absoluto salvo error evanescente. Elegir $\theta,\epsilon,K,M$ en ese orden evita circularidad. La cota obtenida es para $s^2$.

Finalmente, $m\ge\rho n$ garantiza la cota de masa por marca. El cambio de coordenadas por $p_i$ lleva la suma a $\mathbf1-H_i$ más un error de cuadrado de Frobenius a lo sumo $n+2n^2(1-|D_i|/n)$. Aquí $\mathbf1$ es la matriz de unos. Absorberla en la parte de rango bajo de una descomposición óptima de $H_i$ y usar $(u+v)^2\le2u^2+2v^2$ da el coste anunciado. Los términos $O(n)$ se absorben frente a $n^2/\log^2 n$. La consecuencia de rango medio requiere la hipótesis adicional sobre las filas ausentes.

## 4. [Entropía de las recoloraciones](../team/810/obstruccion/entropia_giros.md)

**Objeción resuelta.** La [versión de entrada](versions/entropia_giros-input.md) infería $W_j\ge\sum_{d=0}^j e^{-2\lambda d}$ de una recurrencia que descontaba también el término inicial. La conclusión intermedia falla en el tablero completo de orden cinco. Sea $P$ un par uniforme sin reposición, con $\lambda=1$ y $h_1=\log 24$. Entonces
$$
 W_1=625/576<10/9<1+e^{-2}.
$$
Comuniqué la objeción y la reparación al principal. Cotejé la corrección del apartado 1. Para $t=2\lambda\ge1$ basta $W_j\ge1$. Para $0\le t<1$, la exponencial completa da $W_{j+1}\ge (1-t)W_j+1$. La progresión de razón $1-t$ sí se itera con coeficientes no negativos y domina $(j+1)/(1+t(j+1))$, incluyendo $t=0$. Esto recupera (4) sin cambiar la conclusión.

En (3) la diagonal bajo la ley producto es necesaria. La afinidad de las dos leyes de filas se apoya en la intersección de los vecindarios. Su cuadrado se acota por el producto de las dos masas de cruce. Al promediar se obtiene $\operatorname{tr}G^2$, que domina el cuadrado de la forma cuadrática sobre el vector constante unitario. Jensen en cada columna y luego sobre columnas produce los dos exponentes de entropía. Tras fijar un prefijo, las siguientes dos celdas intercambiables tienen igual ley marginal. La divergencia promediada es $h_j-h_{j+1}$, y el coste del cruce bajo la ley real promediada es $\lambda$, pues se elige un par distinto uniforme del conjunto. La inclinación por $\exp(-1_F)$ y $-\log(1-z)\ge z$ dan la recurrencia usada en la corrección.

Al descontar el orden de la clase aparece $-\log(s!)$ adicional. Para $s\ge2$ vale $2s\lambda=4b/(s-1)\le8b/s$, y la clase unitaria no aporta conflictos. Condicionar sólo en los tamaños permite aplicar el argumento a cualquier dependencia entre colores. Subaditividad, convexidad de $s\log s$ y dos aplicaciones de Jensen al término de conflictos dan (1). Para $m\le Cn$, $a\ge\alpha n^2$, el término de tamaños es $O_C(n\log n)$ y $\log(a/m)\ge\log n+\log(\alpha/C)$, suficiente para (2).

En el paso a rectángulos no degenerados conté por separado los conflictos de línea. Si hay más de $\rho n^3/2$ en las filas, los grupos de tamaño menor que $\rho n/2$ generan a lo sumo $\rho n^3/4$. Cada celda de grupo grande paga a lo sumo $n/2$ parejas en la suma ponderada por tamaños. Hay por tanto al menos $\rho n^2/2$ celdas codificables por índices acotados, tras indicar listas y soportes. Para columnas vale la misma cuenta. La paleta de (6) es un conjunto fijo de a lo sumo $Cn$ nombres. En el régimen restante se aplica (2) a la ley uniforme sobre el conjunto contado si es no vacío. Elegir primero $\rho$ y después $n$ da margen para sumar las dos estimaciones.

### Emparejamientos y recuento hereditario

Comprobé la dependencia del [emparejamiento fraccionario](../team/810/obstruccion/giros_equilibrados.md), apartados 2 y 3. Al congelar los pesos de una ronda fallida, la cota puntual de $W$ y la de Frobenius de cada $W_i$ permiten conservar un test grande hasta ganar $(\nu\rho\tau/2)^2$ en energía normalizada. El redondeo del factor de fila mantiene la ganancia con el tamaño **inicial** de la partición de la ronda. En el dual, los tipos se imponen al agrupar y el hueco opuesto se trata invirtiendo el orden de las diagonales. El coste total adicional es a lo sumo $9\nu n^2+Dn$ antes de prohibiciones. Suprimir $\nu n^3/D$ giros de pesos a lo sumo $D/n$ deja la pérdida total de $11\nu n^2$ para $n$ grande, suficiente para el $\epsilon/10$ de la aplicación.

En la muestra independiente se fija $Q$ antes de aumentar $n$ y se toma $n\ge QB$. La masa se concentra por Chebyshev y los excesos esperados de grado suman a lo sumo $4n^2\sqrt Q$ por Cauchy. Borrar hasta grado $Q$ cuesta a lo sumo la suma de excesos iniciales. La linealidad se conserva y la regularización sobre copias añade una incidencia por pendiente y por copia de cada vértice deficitario. Dos puntos en abscisas distintas determinan una única recta. Ninguna arista vieja contiene dos copias de un mismo vértice.

Cotejé directamente la versión regular de Pippenger y Spencer en [Kang, Kelly, Kühn, Methuku y Osthus, teorema 2.3, p. 4](https://arxiv.org/pdf/2106.13733v3#page=4). Para uniformidad cuatro y tolerancia $\epsilon/4$ se fija $\eta>0$ con codegrado permitido $\eta Q$. Basta tomar $Q\ge1/\eta$ junto a los umbrales anteriores. Restringir la coloración a una copia deja un emparejamiento de tamaño al menos $(a-\epsilon n^2/2)/(1+\epsilon/4)>a-\epsilon n^2$. El redondeo superior de $s$ es válido. La unión sobre familias concretas contenidas en la muestra da el factor $1/2$ que se absorbe en $K$ por $s\ge1$.

En los papeles $h,h'$ la posición y el color diagonal determinan el giro, pues fijan una coordenada de cada marca de ese color. El papel $h'$ intercambia las coordenadas usadas por $e,f$ respecto de $h$. Así la propiedad de las líneas de ambas recoloraciones sigue de las inyecciones por papel. En $e,f$ basta conocer $j$ para recuperar $h$ y luego la otra diagonal. Cualquiera de las cuatro posiciones admite $O_C(n)$ giros. Las elecciones de dos soportes, la multiplicidad $D^b$, las listas prefijadas y el factor $K^s$ al dividir cuestan en conjunto $\exp(O(n^2))$ con constante previa a $L'$. Por ello se puede fijar $L'$ y después $\rho$. La estimación deja abierta la posibilidad de familias excepcionales, además de no controlar directamente los colores de la tabla inicial.

## 5. [Constante óptima del apartado 9](tiles.md)

Apliqué literalmente las hipótesis reales de (8) de [Giros escasos](../team/810/obstruccion/giros_escasos.md). La igualdad de las tres sumas da $a_x-a_u=b_y-b_v=c_i-c_j=d$. En $12P$ la expansión es
$$
 4z^2-4z(x+y)-2x^2-2y^2+8xy .
$$
Al sumar sobre las tres elecciones de coordenada distinguida a la que se resta $d$, se cancelan los términos en las coordenadas originales y los lineales en $d$. Queda $12d^2$. Para $d=0$ la suma se anula marca por marca. En los tres papeles activos faltan $r$ posiciones por papel, con $P\ge -L^2$ por su expresión como diferencia de cuadrados. Por ello la suma de incrementos al cuadrado no supera $3L^2r$.

En el testigo de orden cuatro encontré exactamente los seis giros indicados, con inyectividad separada y sin ningún rectángulo completo. Las etiquetas prescritas anulan las ocho sumas originales y dan seis incrementos de módulo uno. Como $r=2$, se alcanza igualdad positiva y el coeficiente tres es óptimo. Sobre la misma tabla, filtrando por igualdad real en cada una de las $3^{11}$ asignaciones ternarias, sólo el testigo y su negativo alcanzan igualdad positiva.

## Reproducción y alcance numérico

Con Python 3.12.14 y la biblioteca estándar, desde la raíz del proyecto se reproduce la [salida](../outputs/modes-review.txt) mediante

~~~sh
python3 -B review/modes-check.py | cmp - outputs/modes-review.txt
~~~

El [programa](modes-check.py) usa enteros y fracciones, sin semillas. Comprueba las cinco particiones y 512 máscaras de signos de una ley no uniforme de orden tres, tres potencias pares, el filtro $m=2$ y la identidad de Schatten con la norma de caja. Además del cálculo alternante, compara la traza décima y el cuadrado de Hilbert–Schmidt para todas las muestras de tres mapas de una ley sobre tres permutaciones. En la prueba matricial se verifica (2) contra el coste $K$ completo mediante el discriminante de la matriz de Gram en dimensión dos. De las 195 625 parejas examinadas, 130 448 tienen valores singulares al cuadrado estrictamente a ambos lados del umbral. El control de prefijos usa 2 916 combinaciones de palabras, muestras e índices. Los ensayos de entropía con 1 479 leyes de clase, 10 569 marginales y 423 leyes bicolores comparan, tras eliminar denominadores, exponenciales de múltiplos enteros de las entropías. Se incluye el contraejemplo a la primera versión y la enumeración del apartado 5. Ninguno de estos ensayos establece por extrapolación un límite en $n$.

## Huellas SHA-256

Se identifican los textos revisados, la única entrada sustituida, las dependencias locales cotejadas y los controles propios. La huella del artículo externo consultado en memoria en la versión 3 de arXiv es `07e7cfde48f29a51369d37b72ee7cd42535eb412c58f43d5faad06862d8a24b5`.

~~~text
1e7eef2d01268921fa0e1447dba8a00469a0f6ca5b380d8ab65785ee3dfa1ee8  team/810/orquestador/recurrencia_intercambios.md
f891bcf8d8bc40f824a5d9408126bcc54f981caee139c5d6fcb35685a655037d  team/810/orquestador/dispersion_alternante.md
b8957ed02540fac08ab729d26e9fe2494801ed9c727bd42aae87de44eddd30a4  team/810/orquestador/rango_huecos.md
8a14b72f5915a77aa837c03b2edaf0782eae9785607b304dd847cd1cebb037bb  team/810/obstruccion/entropia_giros.md
04edf89553557907caa563afbf6e544bc3bb302bf31c2dadd72f736187ae6a1c  review/tiles.md
cae195578a65177c2f0bcc953a007ba8b2c37f4a9a1190630be6c2c356eb7a13  review/versions/entropia_giros-input.md
d320ce7d33e05a830c0577d471b1a76f69d510d4679df33da2a7c5bc299077e3  team/810/obstruccion/giros_equilibrados.md
e77a09569fcbd0dab602e1c2463d74ce239f8abc8467b59e29646f4201e3441a  team/810/obstruccion/giros_escasos.md
fffc08d0c8e04b5ebd5d9c047daf6b740e837fc880dbe1552545eee31fb15d64  notes/two-swap-paths.md
47d2fba02a3456a39bf92cf9bad09f5ea274718c12cf49cdd89306eb733e3417  notes/swap-entropy.md
42c6784760e3dcff2eaf781d4a7d4443781bc6aa0f01b9705706a7d236520ca3  sources/810.html
c6b0a3194286fe13236ea59f8d52c5e8fed6f406d1ad987b43f602847b1350f0  review/modes-check.py
5fe79143111f4b97189fb9b48ba6f2bcd3c18fcd79ca18a8c3a648e3d053311c  outputs/modes-review.txt
~~~
