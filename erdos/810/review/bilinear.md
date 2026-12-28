# Revisión independiente de los cruces bilineales en característica dos

28 de diciembre de 2026. Revisión por un subagente de Codex ajeno a la autoría de los candidatos, sin el diálogo de investigación. Examino [el lema de momentos](../notes/alternating-moments.md), [el lema de límites](../notes/alternating-limits.md) y [el teorema de cruces](../notes/bilinear-crossings.md) en las versiones identificadas al final.

**Dictamen.** Acepto los tres argumentos en sus hipótesis respectivas y las aplicaciones indicadas. No quedan objeciones pendientes. Fijados $\alpha>0$ y $C$, la densidad media tiende a cero si hay al menos $2^{\alpha n}$ filas distintas en $\mathbb F_2^n$, los desplazamientos vienen de una aplicación bilineal alternante con salida en $\mathbb F_2^k$, $k\le Cn$, y se exige disyunción exacta para toda pareja de filas distintas. El conjunto de filas y sus dominios se pueden elegir de forma dependiente.

**Alcance.** Confronté este resultado con el [enunciado de Formal Conjectures](../sources/ErdosProblems/810.lean) y la [reducción por permutaciones](../notes/commutators.md). En el 810 se permiten coloraciones que repiten colores en un vértice, cuentan los ciclos con cuerdas y se pide una densidad común para todos los órdenes suficientemente grandes. Para el grupo $G$ generado por las permutaciones de la reducción, no se ha probado que $G/Z(G)$ sea un espacio binario de tamaño polinómico en el número de filas. Tampoco proporciona una ley bilineal general para los cruces. **El 810 sigue abierto en estos resultados.** Este dictamen documenta una revisión matemática y computacional interna. No acredita prioridad ni verificación en Lean.

## El lema de momentos

### Forma alternante, cotas y entropía

Trabajo con bivectores de $W$, o equivalentemente formas alternantes sobre $W^*$. Una base adaptada a la imagen de la matriz exhibe un único bloque no degenerado y ceros fuera de él. Esto justifica el soporte mínimo incluso en característica dos. Si se proyecta por una recta contenida en el soporte, se puede escoger su generador como primer vector de una base simpléctica del bloque. Desaparece exactamente un par, luego el rango baja dos. Una proyección inyectiva en el soporte conserva el rango. Al hablar de subespacios disjuntos entiendo que su intersección es cero.

Para dos soportes en suma directa, la imagen de la suma de las formas es esa suma directa. Dados los rangos acotados y la suma $a$, todas las descomposiciones de esta clase se buscan dentro de $\bigwedge^2 U(a)$. Hay un número acotado $D$ de ellas. La suma de los cuadrados de la convolución restringida a tales pares es a lo sumo $D\|b_1\|_2^2\|b_2\|_2^2$. Basta aplicarlo a dos pares y usar Cauchy–Schwarz. Esto cubre las cuádruplas de soportes disjuntos dos a dos aunque los cuatro juntos tengan relaciones lineales.

Si hay intersección, fijo la pareja y un vector común $u\ne0$. Proyectar por su recta permite sumar términos adicionales porque los pesos ya son absolutos. Cada fibra en $k$ clases de $L$ tiene tamaño a lo sumo $k2^C$. La proyección de $L$ satisface la hipótesis con $2C$, pues una dimensión $d>0$ se levanta a $d+1\le 2d$, y el núcleo para $d=0$ es trivial. Bajan ambos rangos implicados. El coste al volver a sumar en $u$ queda acotado mediante
$$
 \sum_{u\ne0}\|b_i1_{\{u\in U(a)\}}\|_2^2
 \le (2^{r_i}-1)\|b_i\|_2^2.
$$
Los aumentos de constantes ocurren una cantidad acotada de veces. No se pierde un factor de dimensión ambiente. El argumento es homogéneo en los coeficientes. Al elevar al cuadrado el polinomio, la convolución tiene rango de soporte acotado por la suma de los dos rangos y sigue en un número acotado de clases. Parseval y el cuarto momento dan por inducción cotas para las potencias de dos. Hölder cubre cada momento mixto fijo. Este paso precede al uso de la difusión.

Si hay $M$ frecuencias de rango acotado en $k$ clases, su espacio generado tiene dimensión a lo sumo $Cn+k$. El momento $2s$ de los coeficientes constantes $M^{-1/2}$ da $M^s 2^{-Cn-k}\le C_s$. El orden de los límites, primero $n$ y después $s$, permite concluir $\log_2 M=o(n)$ sin controlar el crecimiento de $C_s$.

En cualquier ley $p$ sobre las relaciones de suma cero con marginales $p_i$, Jensen aplicado a $\prod_i\sqrt{p_i(a_i)}/p(a_1,\ldots,a_m)$ en el soporte de la ley da $2H(p)\le\sum_i H(p_i)+O(1)$. La constante es uniforme en la ley. Se puede condicionar y promediar. En sentido contrario, cuando la masa de una familia de términos es al menos $c>0$ y se toma la probabilidad proporcional al peso, se tiene
$$
 2H(p)\ge 2\log_2 c+\sum_i \bigl(H(p_i)-\log_2\|b_i\|_2^2\bigr)
$$
por la no negatividad de la entropía relativa respecto de $|b_i|^2/\|b_i\|_2^2$.

### Subespacios pequeños y restricciones comunes

Para $J=Y+V$ el cociente $R=p(Y\mid J,T)/p(Y\mid T)$ satisface $\mathbb E[1/R]\le1$ en la ley conjunta, sumando sólo en el soporte condicional. Esto acota la parte negativa de $\log_2 R$. La cota de información mutua controla entonces su parte positiva. Dos aplicaciones de Markov, primero a las partes positivas de los logaritmos de los cocientes para $Y,V$ y después a la masa mala dado $(J,T)$, justifican el umbral fijo $K$ dependiente del error elegido. En las parejas buenas $(j,t)$, la ley condicional de $Y$ coincide con la trasladada de $V$. En al menos media unidad de masa ambas marginales dadas $t$ dominan la ley condicional dividida por $K$. Así se obtienen las constantes $1/(2K)$ y $1/(4K)$ de la nota.

Si $w^2$ es la mezcla de las dos marginales, una dirección que pertenece a una base tiene correlación de $w$ con su traslado igual al promedio de $2\sqrt{p_0p_1}$ dados los demás bits. El cuadrado de este promedio está acotado por el doble de la entropía condicional del bit. La suma de estas entropías no supera la entropía total, pues condicionar en todos los demás bits reduce cada término de la regla de la cadena. Se obtienen a lo sumo $32K^2 H(w^2)$ direcciones independientes buenas. El soporte de la mezcla tiene tamaño $2^{o(n)}$ uniformemente en $t$ por las dos cotas **incondicionales** de cardinalidad. Esto es importante si hay muchos valores de $T$.

En el argumento por tipo fijo el espacio $B$ tiene dimensión acotada. Elegir una inyección $\phi$ por tupla conserva exactamente la entropía conjunta. Para cada $i$, especificar $X_i=\phi|_{U_i}$ en lugar de la forma $a_i$ cambia la entropía como máximo en una constante, también condicionalmente. Las imágenes de todos los levantamientos que se usan a continuación tienen a lo sumo $2^{o(n)}$ valores, porque los $X_i$ determinan $\phi$. Combinando las dos desigualdades de entropía anteriores se obtiene (6) para toda función de $\phi$. La difusión y la cota de momentos con un único factor restringido prueban la propiedad de escape para cada $0\ne v\in U_i$.

Usé dos precisiones sobre esta propiedad. La cota es uniforme sobre los espacios de dimensión a lo sumo $d_n=o(n)$, escogiendo un máximo para cada $n$. Un trasladado cabe en un espacio de dimensión a lo sumo $d_n+1$. Además, si un suceso tiene probabilidades $p$ y $q$ en dos leyes $P$ y $Q$, entonces $D(Q\Vert P)\ge q\log_2(1/p)-1$. Por tanto se transfiere el escape de una ley producto a la conjunta si la entropía relativa **de la conjunta respecto del producto** está acotada. Este argumento permite probar escape respecto de espacios que dependen de otra variable sólo cuando se tiene la cota de información mutua necesaria.

Escribo $\Delta=\sum_i H(Z_i)-2H(Z)$ en el grafo simple de pares. Se tiene $0\le\Delta=O(1)$ y $I(X_i;Z\mid Z_i)=O(1)$, pues $Z_i$ es función tanto de $X_i$ como de $Z$. Para $e=ij$, sea $A$ la lista de las demás aristas de $i$. Si $e$ va al final en la cadena, el término en $i$ da $I(Z_e;Z_{-e}\mid A)\le\Delta$. Si sólo $A$ precede a $e$, el término en $j$ da $I(Z_e;A)\le\Delta$, porque ninguna arista de $A$ es incidente con $j$. Por ello $I(Z_e;Z_{-e})\le2\Delta$ y la entropía relativa al producto de las marginales es a lo sumo $2\binom m2\Delta$. Esta deducción evita sustituir independencia conjunta por independencia dos a dos.

Una combinación fija no trivial de vectores de los $D_e$ escapa bajo el producto independiente de los $Z_e$, condicionando en todos menos uno de los sumandos no nulos. Por transferencia también escapa en la ley real. Una relación lineal exacta resultaría imposible, lo que prueba la suma directa $D$ y el escape de cada vector suyo no nulo. Para las aristas no incidentes con $i$, la información mutua de su lista con $X_i$ es acotada por (7) y la cota de entropía relativa al producto. Un vector en $U_i\cap D$, quitadas sus componentes incidentes, tendría imagen común a ambas listas. Si fuese no nulo, la entropía de esa imagen tendería a infinito porque su masa puntual máxima tiende a cero. Esto da $U_i\cap D=\bigoplus_{e\ni i}D_e$.

Si $u_i+u_j\in D$, se corrigen las componentes incidentes con $i$ o $j$ una sola vez. La suma de los dos vectores corregidos sólo usa aristas ajenas a ambos. Su imagen tiene información mutua acotada con la imagen de cada sumando. El lema de los desplazamientos con condicionamiento constante contradice el escape salvo que la suma sea cero. Los dos levantamientos corregidos se igualan en $D_{ij}$. Queda justificada la intersección nula de las imágenes de $U_i,U_j$ en $B/D$.

### Relación residual y eliminación del condicionamiento

El posible resto en $B/D$ exige un argumento adicional. En $\mathbb F_2^4$ hay 56 familias de cinco planos disjuntos dos a dos que cubren los quince vectores no nulos. En cada familia la suma de las cinco formas no nulas de sus cuadrados exteriores es cero. Se puede ver sin enumerar, pues el bivector de un plano de base $u,v$ es la matriz
$$
 uu^\top+vv^\top+(u+v)(u+v)^\top.
$$
Al sumar en todos los planos, cada entrada diagonal vale $8$ y las demás $4$ antes de reducir módulo dos. La conclusión buscada para las tuplas de masa apreciable no sería válida como enunciado sobre tuplas individuales.

Sea $S:\bigoplus T_i\to T$ la suma y $J$ el bloque diagonal de los bivectores proyectados en sus soportes. Se tiene $SJS^*=0$ y $J$ es invertible. Por tanto $\ker S$ contiene una imagen de dimensión $\dim T$. Esto da el factor dos de (8). En el espacio mínimo $P$, quitar cualesquiera dos $P_i$ deja una familia generadora. Si el resto generase un espacio propio $Q$ de dimensión positiva, la suma de las dimensiones de las intersecciones allí sería estrictamente menor que $2\dim Q$. Las dos piezas omitidas aumentarían ese total a lo sumo en $2(\dim P-\dim Q)$. Si $Q=0$ ambas piezas tendrían que ser $P$, en contra de la intersección nula.

Con $Y=\phi s$, las restricciones $Y|_{P_i}$ están determinadas por $X_i,Z$. En (6) con $(Y,Z)$ se resta $\sum_i I(X_i;Z)\ge 2H(Z)$, lo que da $\sum h(P_i)\le 2h(P)+O(1)$. La submodularidad de $h$ es condicional y usa que dos restricciones determinan la de la suma, y que la de la intersección es función de ambas.

Comprobé en particular el signo al sumar las pendientes. Fijada la cadena de la nota, la minimalidad de la razón en el paso $j$ y la submodularidad dan
$$
 h(P_i\cap Q_j)-h(P_i\cap Q_{j-1})
 \ge h(Q_{j-1}+(P_i\cap Q_j))-h(Q_{j-1})
 \ge \rho_j(\dim(P_i\cap Q_j)-\dim(P_i\cap Q_{j-1})).
$$
Las pendientes son crecientes en sentido amplio por comparación con la razón de dos tramos consecutivos juntos. Con $b_0=0$ se obtiene
$$
 O(1)\ge\sum_j\rho_j(b_j-b_{j-1})=
 \rho_l b_l+\sum_{j<l}(\rho_{j+1}-\rho_j)(-b_j)
 \ge \rho_l-\rho_1 .
$$
Aquí $b_l\ge0$, las pendientes son no negativas y todo $-b_j$ intermedio vale al menos uno. Como $\dim P$ es fija, esto da $h(P)=\rho_1\dim P+O(1)$. Los excesos $h(P_i)-\rho_1\dim P_i$ son no negativos y su suma es acotada por (8). Sumas e intersecciones conservan la propiedad por submodularidad y la identidad de dimensiones. Esto prueba (9), aunque la cadena elegida varíe con $n$.

En una colección minimal de otras piezas cuya suma corta $P_i$, cada una de las dos partes de una partición no trivial genera un espacio de intersección nula con $P_i$. Se puede hacer la partición porque hay al menos dos miembros. Así (9) da las dos cotas condicionales de información para $Y(v)=Y(u)+Y(w)$. El espacio pequeño obtenido depende de $Z$. Aplicar aquí el escape directamente dejaría una laguna.

Comprobé la eliminación de la dependencia en tres pasos.

1. Para $j\notin e$, el condicionamiento $Z_{-e}$ contiene a $Z_j$. Al poner $Z_e$ al final de la cadena en $I(X_j;Z\mid Z_j)$ se obtiene (10). Al añadir una pieza $P_j$ a la suma $Q$ ya tratada, la diferencia de levantamientos en un vector de la intersección es un vector **fijo** de $D$, antes de aplicar $\phi$. Eliminada su parte en $D_{-e}=\bigoplus_{f\ne e}D_f$, queda $z\in D_e$. La suma de las imágenes ajustadas es $\phi(z)$, función de $Z_e$. Cada sumando aporta información acotada sobre ella dado $Z_{-e}$. Si $z\ne0$, el lema de desplazamientos la concentra en un espacio pequeño elegido por $Z_{-e}$, imposible porque $I(Z_e;Z_{-e})=O(1)$ y $\phi(z)$ escapa. Las diferencias están, por tanto, en $D_{-e}$. La corrección lineal en la intersección se extiende a $P_j$ con valores allí.
2. La información mutua de dos variables con una tercera puede crecer al juntarlas. El control decisivo para las dos restricciones corregidas $A,B'$ con parte común $J$ es
$$
 I(A;B'\mid Z_{-e})\ge H(J\mid Z_{-e})\ge H(J\mid Z),
 \qquad I(A;B'\mid Z)=H(J\mid Z)+O(1).
$$
La última igualdad usa (9) para $Q,P_j$, pues todos los cambios de sección son conocidos dado $Z$. Por la regla de la cadena, el término adicional al juntar $A,B'$ en (10) es la segunda información mutua menos la primera. Está acotado superiormente. El pegado conserva (10) y la compatibilidad módulo $D_{-e}$ con cada sección usada. Las piezas que no tocan $e$ generan todo $P$.
3. En $s_i(v)$ se eligen simultáneamente las correcciones en cada $D_e$ incidente con $i$ por suma directa. La sección pegada para las aristas restantes ya incluía $P_i$, de modo que se mantiene la compatibilidad requerida. El vector $v_*\in U_i$ sigue levantando $v\ne0$. Si $R=\phi(v_*)$ y $A$ recoge cualquier prefijo de aristas anterior a $e$, la cadena da
$$
 I(R;Z_e\mid A)\le I(R;Z_e\mid Z_{-e})+I(Z_e;Z_{-e}).
$$
Sumando se obtiene $I(R;Z)=O(1)$. El espacio de concentración de $Y(v)$ se amplía con $\phi(v_*-s(v))$, conocido dado $Z$. Queda de dimensión $o(n)$ y contiene $R$ con probabilidad al menos $3/4$. Bajo el producto de las marginales de $R,Z$ esa probabilidad tiende a cero. La comparación de entropías relativas da la contradicción.

Así $T=0$. En $(D\wedge B)/\bigwedge^2D$ la componente con primer factor $D_{ij}$ sólo puede proceder de $A_i,A_j$. La igualdad entre ambas la sitúa simultáneamente sobre las imágenes disjuntas de $U_i,U_j$ en el segundo factor, luego se anula. Dentro de $\bigwedge^2D$ cada término mixto de dos aristas diferentes de una estrella aparece en un único $A_i$, así que también se anula. Los bloques por arista coinciden y tienen soporte completo por minimalidad de $U_i$. Esto termina el argumento sin exigir que esos bloques pertenezcan a $L$.

## Límites, productos de Wick y ausencia de átomo

### Representantes y espacios de Hilbert

**Precisión resuelta.** En la [versión inicial](versions/alternating-limits-input.md) pedí explicitar el alcance de «representante». La [versión corregida](../notes/alternating-limits.md) fija en la sección sobre la norma de operador y en el cálculo de momentos representantes soportados literalmente en una clase lateral en cada índice. Volví a leer ese cambio y sus usos. La precisión es suficiente.

Por ejemplo, tómese $L=0$, $W$ de dimensión $n=m+1$ y $S=e\wedge W$ con $e\ne0$. El coeficiente $2^{-3m/4}$ en cada elemento no nulo de $S$ y cero en los demás representa el vector cero del espacio de Hilbert ambiente, pues su norma cuadrática tiende a cero. Sin embargo su polinomio es
$$
 2^{-3m/4}(2^m1_{S^\perp}-1)
$$
y su cuarto momento tiende a uno. La perturbación no está en una clase de $L$. Por eso se necesitan representantes escogidos en el cálculo de momentos. Para probar convergencia contra funciones acotadas de Lipschitz sí basta la norma cuadrática.

La completitud del espacio ambiente se obtiene por la diagonal descrita en la nota. En las intersecciones anidadas del ultrafiltro sólo se usan diferencias con cotas sumables. El requisito de índice al menos $j$ garantiza que en cada coordenada sólo haya un número finito de aproximaciones admisibles. La difusión ordinaria implica la versión con supremos y ultrafiltro, pues un fallo permitiría elegir dimensiones relativas decrecientes a cero con masa separada de cero sobre una subsucesión. En la otra dirección, si fallase el lema de momentos a lo largo del ultrafiltro, se elegirían $\epsilon_j\downarrow0$ y cotas de masa decrecientes a cero para los factores de la lista finita. Escoger índices crecientes $n_j$ en la intersección de las primeras $j$ condiciones y la condición de fallo daría difusión ordinaria y fallo simultáneo en esa subsucesión.

La restricción a una clase de $L$ es una proyección contractiva que preserva la difusión. Dos sucesiones de clases coinciden o son disjuntas en un conjunto del ultrafiltro. La suma hilbertiana usada en la nota es la clausura de sus sumas finitas. No hace falta identificarla con todo el espacio ambiente.

En un producto $\star$ de rangos $s,t$, el número de descomposiciones de cada resultado es acotado en función de $s+t$. Para un espacio $E$, si $U(b)\oplus U(c)$ lo corta, o lo corta $U(b)$, o $U(c)$ corta $E+U(b)$. En la segunda alternativa se usa el supremo para el segundo factor en dimensión $\dim E+s$, uniforme en $b$. La cota cuadrática de la convolución restringida permite extender el producto por continuidad. La suma directa conjunta de los soportes caracteriza cualquier parentización. Proyectar a una clase conserva el subespacio generado por productos, primero en sumas finitas y después por continuidad. También conserva su complemento ortogonal. La inducción por rango da la densidad de las combinaciones lineales de productos cuyos factores son primitivos, cada uno en una sola clase.

Si una matriz (2) de un primitivo tuviese norma al menos $a>0$ en un conjunto del ultrafiltro, se podría elegir allí un bloque con ese umbral, pues las clases de las filas y columnas se corresponden biunívocamente. Para un vector singular unitario izquierdo $u$, la suma de $|u(b)|^2$ en las filas cuyos soportes cortan $E$ está acotada por $a^{-2}$ veces la suma de los cuadrados de esas filas de la matriz. Esta última es a lo sumo una constante por la masa restringida del primitivo. El mismo argumento vale a la derecha. Los dos vectores, prolongados por cero donde no se eligió el bloque, dan clases difusas de norma uno. Su producto tiene producto escalar al menos $a$ con el primitivo, contradicción. La prueba necesita la posibilidad de usar clases distintas de $L$.

Un ejemplo que fuerza esa distinción se obtiene con planos coordenados disjuntos y $L$ formado por sumas de un número par de sus bivectores. Para el espacio de todas las sumas coordenadas se cumple la hipótesis con $C=1$. En efecto, una combinación anulada por el cociente por $E$ tiene rango a lo sumo $2\dim E$, así que su peso binario es a lo sumo $\dim E$. Todo subespacio binario de dimensión $k$ contiene un vector de peso al menos $k$, tomando unos en $k$ coordenadas independientes. La misma cota vale para $L$. Los bivectores individuales están en la clase impar, y el producto $\star$ de dos factores en esos planos cae en $L$, que no contiene frecuencias de rango dos.

### Momentos agrupados y leyes

La expansión de los productos impone suma cero y suma directa dentro de cada grupo. Tras el lema de momentos la tupla determina un grafo simple y una forma por arista. Los soportes son las intersecciones por pares y cada forma es la restricción al bloque correspondiente en el vértice. No hay un multiplicador por orden de los factores. Recíprocamente, con soportes en suma directa global y sin aristas internas a los grupos se recupera una tupla admisible.

La retirada de la suma directa global merece atención porque al retirarla pueden aparecer representaciones adicionales. Para un grafo y unos rangos fijos, la contracción de valores absolutos está acotada por el producto de las normas euclídeas de las listas incidentes, por Cauchy–Schwarz sucesivo en cada arista. Si las representaciones con defecto global tuvieran masa apreciable, la restricción en un solo extremo daría difusión marginal de cada soporte. Tomar pesos proporcionales al producto absoluto da $\sum_i H(Z_i)\le2H(Z)+O(1)$ como en la primera sección. El grafo aún es simple, de modo que el argumento de $\Delta$ vuelve a dar entropía relativa acotada respecto del producto de las aristas. Bajo éste basta exponer las aristas en orden. Cada nuevo soporte corta la suma anterior con probabilidad despreciable porque la dimensión anterior es acotada. Esto contradice que la ley elegida esté concentrada en las representaciones defectuosas. El error así acotado es absoluto, incluso con signos.

En un vértice de grado al menos dos, al separar una arista, la matriz incidente es (2) compuesta con la agregación por la suma directa de los demás términos. Cada columna de esta agregación tiene a lo sumo un uno y cada fila un número acotado de unos. El producto tiene norma de operador $o(1)$. Al contraer por esa arista se usa $\|AB\|_{\rm F}\le\|A\|_{\rm op}\|B\|_{\rm F}$. La fusión puede crear aristas paralelas pero no lazos, porque antes de la fusión sólo había una arista entre los vértices. La cota de Cauchy–Schwarz restante admite aristas paralelas. Sobreviven los emparejamientos sin aristas internas, cada uno con el producto de covarianzas de (3).

La expansión de los exponenciales gaussianos cancela exactamente los términos dentro de cada grupo. En dos grupos se obtiene la isometría por ortogonalidad de Fourier. Un emparejamiento no nulo entre grupos tiene que igualar rangos, lo que conserva el rango total. Las combinaciones lineales nulas en la representación de coeficientes tienen por tanto imagen nula. Para cada aplicación se puede trabajar en la familia gaussiana generada por las aproximaciones numerables escogidas.

La determinación por momentos sólo se aplica a los vectores de primitivos. Para cada orden fijo hay cotas uniformes de momentos de órdenes superiores, lo que garantiza la integrabilidad uniforme. La compacidad relativa de las leyes por la cota de segundo momento y la unicidad de la ley gaussiana con los momentos obtenidos identifican el límite a lo largo del ultrafiltro. Para un producto $\star$ fijo se desarrolla el cuadrado de la diferencia con el polinomio de Wick evaluado en los primitivos finitos y usando las covarianzas límite. El término cuadrático, los términos mixtos y los monomios de primitivos se rigen todos por (3), usando grupos unitarios donde corresponda. Se obtiene convergencia de la diferencia a cero en $L^2$. No se presupone que los momentos determinen una ley polinómica de grado superior. El paso a combinaciones finitas, clausura y cola exponencial se puede hacer probando funciones acotadas de Lipschitz y usando Parseval. Como se empezó con una subsucesión débilmente convergente, el límite identificado es el de esa subsucesión.

La rotación de dos familias gaussianas independientes conserva conjuntamente la ley. Para cada rango, pasar al límite de polinomios en $L^2$ deja únicamente los modos $-r,\ldots,r$. En ese espacio de modos la evaluación en un ángulo fijo es acotada por $\sqrt{2r+1}$ veces la norma en el círculo. Así la versión trigonométrica coincide en cada ángulo fijo con el límite rotado. En la banda $|\operatorname{Im}\theta|\le c/4$, el crecimiento máximo $e^{cr/4}$ combinado con el decaimiento de la norma $O(e^{-cr/2})$ deja una serie sumable, incluso con el factor $\sqrt{2r+1}$. Existe una versión analítica casi seguramente. Una trayectoria no idénticamente nula tiene conjunto de ceros de medida cero. Fubini y la estacionariedad conjunta, aplicada también al suceso medible de anulación idéntica, permiten fijar el ángulo cero. El valor allí y el valor en $\pi/2$ son funciones de familias independientes. Si $p$ es la masa en cero, se sigue $p=p^2$. La media no nula excluye $p=1$.

La difusión es indispensable para este lema. Con un único plano fijo de forma $a$, $L=\langle a\rangle$ y coeficientes uno en $0,a$, el polinomio vale cero con probabilidad $1/2$ a pesar de la media uno y la cola de rango finita.

## Fases y filas del teorema bilineal

### Estimación de fase y fuentes externas

El operador se factoriza por la esperanza condicional sobre las clases del radical, seguida del operador en el cociente y la inclusión isométrica. Las dos leyes en coordenadas duales heredan (2) porque levantar un espacio afín conserva la codimensión. El cuadrado de la norma de Hilbert–Schmidt de $K_a K_a^*$ da la traza de la nota, con ambas copias de $x$ distribuidas por $\mu_1$. Si $\lambda$ es la norma de operador, la probabilidad de $x+x'\in S_0$ es al menos $3\lambda^4/4$, ya que fuera de $S_0$ el integrando es a lo sumo $\lambda^4/4$. La masa puntual de la diferencia no excede la máxima de $\mu_1$.

Si fallase todo decaimiento exponencial, por $\lambda\le1$ se tendría una sucesión de rangos crecientes con $-\log_2\lambda=o(r)$. Entonces $|S_0|\ge 2^{\eta r-o(r)}$. Al cuadrar el promedio con los signos de Fourier y usar Jensen se obtiene la probabilidad de suma en $S_{j+1}$ de al menos $\gamma_j^2/2$. Es legítimo tomar $l\to\infty$ con $\gamma_l=2^{-o(r)}$, pues
$$
 1+\log_2(1/\gamma_l)=2^l(1+\log_2(1/\gamma_0)).
$$
El cociente entre tamaños consecutivos es a lo sumo $2^{r/l}$ en algún paso anterior.

Cotejé los dos resultados externos que se invocan como teoremas.

* [Ben-Sasson, Lovett y Zewi, arXiv:1111.5884v1](https://arxiv.org/abs/1111.5884v1), §2, teorema 2.2, líneas 333–336 de la copia local. Aplicado a $A=S_j$ y $S=S_{j+1}$, sus parámetros son $K=2/\gamma_j^2$ y $C=2^{r/l}$. Da $|A'|\ge |A|/f(K,C)$ y $|A'+A'|\le g(K,C)|A|$. La segunda cota usa el tamaño **original**, por lo que la constante de doblamiento admisible es $fg=2^{o(r)}$. La prueba ponderada de la nota sólo utiliza esta forma sobre conjuntos.
* [Gowers, Green, Manners y Tao, arXiv:2311.05762v2](https://arxiv.org/abs/2311.05762v2), conjetura 1.1 y teorema 1.2, líneas 23–25 y 61. La cobertura por a lo sumo $2(fg)^{12}$ clases de un mismo subgrupo $H$ de tamaño $\le|A'|$ da una clase que contiene al menos $2^{-o(r)}|A'|$ elementos de $A'$. Se deducen a la vez densidad relativa $2^{-o(r)}$ como cota inferior y $\dim H\ge\eta r-o(r)$.

En el promedio de $|\widehat\mu_2|^2$ sobre $v+H$ queda un signo $(-1)^{v\cdot(y+y')}$ en el suceso $y+y'\in H^\perp$. Acotándolo por uno y condicionando en $y'$ se obtiene $2^{-\eta\dim H}$. Es incompatible con el promedio inferior $2^{-o(r)}$ de la clase hallada. La contradicción secuencial da constantes uniformes en la dimensión y las leyes para $\eta$ fijo.

### Restricciones y selección

La primera restricción a una clase del espacio generado por los valores de la forma hace inyectiva la parametrización dual. Si las filas están en $a+F$, al pasar de $a+i$ a $i$ se traslada su dominio por $B'(a,i)$. La identidad de la nota utiliza tanto $B'(a,a)=0$ como la simetría. Conserva todas las prohibiciones. Para la reducción de salida, con $t$ uniforme en $U'$ y $g_i$ ya trasladada en la fila, se tiene
$$
 \widehat{(g_i(t+\cdot)|_{U''})}(\psi)=
 \sum_{\chi|_{U''}=\psi}(-1)^{\chi(t)}\widehat g_i(\chi).
$$
Las fases distintas son ortogonales bajo el promedio en $t$. Se usa un **mismo** $t$ para todos los dominios. La identidad de los segundos momentos sólo exige promediar cada fila por separado. El rango de toda extensión proyectada es el rango de la nueva frecuencia. La pérdida de dimensión de salida es la nulidad de la proyección sobre $L$. Si el soporte toca $E=F^\perp$, el rango cae al menos dos por paridad, de modo que la ganancia en el peso $2^{-r}$ incluso excede la requerida para $J(E)$ cuando el coeficiente es no nulo.

Por Parseval la energía es a lo sumo uno. En un corte, la pérdida esperada del logaritmo de las filas es la entropía del índice elegido con pesos dados por los tamaños. Los tres presupuestos se suman del modo siguiente.

* La primera operación carga a lo sumo $\dim E$ en esperanza condicional. La suma de esas **cargas** por trayectoria es a lo sumo $Cn/M$, por la pérdida de dimensión de salida. La pérdida efectiva del logaritmo en una rama puede ser mayor.
* Para la segunda, $\dim E<bnJ(E)$. Al promediar en el árbol, los incrementos de energía de las demás operaciones tienen esperanza no negativa. La suma esperada de los incrementos de la segunda es a lo sumo uno. El coste esperado queda por tanto acotado por $bn$.
* Para la tercera, $h_2(p)/p$ decrece, con derivada $\log_2(1-p)/p^2$. Si $t=\eta s$, entonces
$$
 \frac{h_2(2^{-t})}{2^{-t}t}
 =1+\frac{2^t-1}{t}\log_2\frac1{1-2^{-t}}
 \ll 1+\log_2^+(1/t).
$$
Como $s\ge1$, el coste relativo a $ps$ se acota uniformemente por $O(\eta(1+\log_2^+(1/\eta)))$. La elección de $\eta$ independiente de $n$ es válida y el coste esperado es a lo sumo $bn$ por la dimensión de entrada consumida. Cuando $p=1$ sólo se toma la rama que reduce dimensión.

El árbol es finito, ya que cada paso reduce dimensión de entrada o número de filas sin incrementar la otra cantidad. Por Markov la probabilidad de perder más de $\alpha n/2$ bits es a lo sumo $6b/\alpha<\delta/2$. La densidad terminal tiene media al menos $\delta$ y está en $[0,1]$. Queda una rama con las dos garantías simultáneas. En ella se siguen usando el $n$ inicial y las constantes fijas $M,b,\eta$.

Para $h_i(x)=\mathbb E_j f_j(x+B'(i,j))$, la lista de coeficientes de cada frecuencia se obtiene al aplicar el operador de fase a la lista correspondiente de los dominios. La cota cuadrática lleva un factor $e^{-2cr}$, suficiente para (5). Jensen fila a fila acota la masa en rangos $\le R$ que tocan $E$ por $2^R\dim E/(bn)$. La difusión es uniforme en la elección de fila. Las filas cuya suma ponderada de (5) excede $8C_1^2/\delta$ tienen masa a lo sumo $\delta/8$. Si las demás tuvieran densidad inferior a $\delta/4$, la media sería a lo sumo $3\delta/8$, contradicción.

En la fila seleccionada el coeficiente constante es la densidad final de la rama. Se puede pasar a una subsucesión en la que converge a un número positivo y la ley tiene límite débil. La evaluación uniforme se conserva al restringir al subespacio $L$, ya que toda forma lineal sobre él tiene el mismo número de extensiones. El lema de límites es aplicable. Pero en el dominio de la propia fila sólo contribuye a $h_i$ el índice $i$, con peso $1/|A'|\to0$. Todo intervalo cerrado $[0,\epsilon]$, con $\epsilon>0$, tiene por tanto masa límite al menos $\delta/4$ por la desigualdad de Portmanteau. Al decrecer $\epsilon$ se obtiene el átomo prohibido.

El paso por subespacios necesita la condición exacta de cruces. Las masas de las ramas pueden ser exponencialmente pequeñas en la instancia original. También importa la tasa de filas. Si $A$ son los $n$ vectores de una base, la forma escalar con entradas uno fuera de la diagonal y cero en ella, junto con $D_i=\{0\}$, da densidad $1/2$ para todo $n$.

## Aplicaciones y precisiones bibliográficas

Con $D_i=P_iE_i$, la disyunción equivale a separar $P_iP_jE_j$ de $P_jP_iE_i$. Aplicar $P_i^{-1}P_j^{-1}$ da el conmutador en el orden de la nota. Si $G/Z$ es elemental abeliano de exponente divisor de dos, los conmutadores son centrales y se multiplican en cada argumento. Sus cuadrados son triviales porque los cuadrados de los elementos son centrales. El subgrupo derivado es un espacio binario, y la aplicación de conmutador es alternante en $G/Z$.

Bajo las hipótesis $r\to\infty$, $|\Omega|,|G/Z|\le r^C$, una densidad media $d>0$ permite retener al menos $dr/2$ filas de densidad al menos $d/2$. Dentro de una clase de $G/Z$ los $E_i$ son disjuntos, así que hay a lo sumo $2/d$ de estas filas por clase. Quedan al menos $d^2r/4$ clases distintas. Se elige una órbita del derivado ponderando las densidades por el tamaño de las órbitas. Al ser abeliano el derivado, en esa órbita el estabilizador es común y el cociente actúa regularmente. Así $k\le C\log_2 r$ y $\log_2 r-O_d(1)\le n\le C\log_2 r$. Ampliando $C$ a uno si fuese menor, sirven $k\le2Cn$ y tasa $1/(2C)$ para $r$ grande.

Si un grupo fijo de permutaciones de letras tiene cuadrados y conmutadores centrales, esta propiedad se conserva en los subgrupos de sus potencias. Los tamaños del grupo y del espacio de palabras crecen a lo sumo exponencialmente en la longitud. Una tasa de filas positiva los acota por potencias de $r$. Para desplazamientos por pares de tipos, los vectores coordenados de las letras dan una codificación inyectiva. La tabla simétrica con diagonal cero se extiende a una aplicación alternante por posición, y la concatenación mantiene la dimensión de salida lineal en la longitud.

**Referencias revisadas.** En el [texto de entrada](versions/bilinear-crossings-input.md) la tercera autora del artículo de dualidad aparecía como Ron-Zewi. La versión revisada da Zewi, la firma de la copia de arXiv consultada. También precisa la definición de [de Rancourt, Dodos y Tyros, arXiv:2602.03298v3](https://arxiv.org/abs/2602.03298v3). Comprobé los dos cambios. Para $B(i,j)=i\wedge j$, al codificar $(i,x)$ por $(i,x+Q(i))$, los lazos de una diferencia son $v=i+j$ y las demás aristas son $Q(v)$ si y sólo si $x+y=B(i,j)$. Con $v\ne0$ esto da la familia $\mathcal C^\circ$ de (1.6), incluidas las cliques de un vértice con lazo. Se trata de la definición 1.1(i), líneas 104–107 y 150–156. La versión HJ del problema 1.8 sólo compara grafos anidados. Para filas en un subconjunto $A$, la densidad en el espacio de grafos lleva además el factor $|A|/2^n$. La relación terminológica es correcta. En el cuadrado exterior completo una sola recta $E$ deja un núcleo de dimensión $n-1$, lo que impide usar la hipótesis (1) del lema de momentos con $C$ fijo.

## Comprobaciones finitas

Usé Python 3.12.14 y la biblioteca estándar. Desde la raíz del proyecto ejecuté los dos controles con las comparaciones de salida siguientes.

~~~sh
set -o pipefail
python3 -B experiments/bilinear_crossings.py | cmp - outputs/bilinear-crossings.txt
python3 -B review/bilinear-check.py | cmp - outputs/bilinear-review.txt
~~~

El [programa original](../experiments/bilinear_crossings.py) conserva los factores de normalización al comparar sumas sin dividir en ambos miembros de la identidad del operador y al agregar las energías en todas las filas. Los dominios elegidos al azar sirven para estas identidades algebraicas, que valen incluso sin disyunción. Para el segundo momento tras restringir usa todos los traslados comunes. La clasificación de frecuencias por los valores en una base y la cuenta de núcleos concuerdan con la restricción dual. La enumeración de las simetrías del cuadrado incluye parejas ordenadas con las dos permutaciones iguales.

Mi [control independiente](bilinear-check.py) sólo ejecuta el programa original al final para cotejar su [salida archivada](../outputs/bilinear-crossings.txt). Los restantes cálculos se hicieron sin importar su implementación. La [salida independiente](../outputs/bilinear-review.txt) incluye estos controles.

* Se cuentan las imágenes de las aplicaciones lineales completas y se restringen sus tablas de signos. Se probaron todas las proyecciones de todas las formas en dimensiones cuatro y cinco y las de las ocho sumas de planos coordenados disjuntos en dimensión seis. En las tres dimensiones se comprueban todos los pares de rangos $2,2$ y en dimensión seis todos los de rangos $2,4$. Hay 20 y 336 descomposiciones de cada resultado de rango máximo respectivo. En las 56 familias de cinco planos se clasifican los subespacios que cumplen (8) y se comprueba en ellos la generación al omitir dos piezas.
* En las comparaciones de entropía, para frecuencias $k_i$ de suma $N$ se usa $2^{NH}=N^N/\prod_i k_i^{k_i}$. Se prueban 183 680 combinaciones de amplitudes y bases para la cota de correlación de desplazamientos. Se verifican 1 512 casos de las desigualdades de información y la cadena del pegado, incluidas leyes con dependencia de paridad. En dimensión tres, un patrón minimal del caso de cinco planos consiste en un plano y las cuatro rectas exteriores a él. Sobre los 168 automorfismos del espacio ambiente se prueban tres sistemas de pesos y ocho condicionamientos, obteniendo 6 144 comparaciones de submodularidad y 45 pasos de pendientes.
* Se calculan 1 834 trazas por multiplicación de matrices y por Fourier, 7 336 pasos de umbral del espectro y 36 680 promedios en clases. Para las 42 aplicaciones lineales sobreyectivas del cuadrado exterior de tres bits a dos bits se prueban todos los subespacios de entrada y todos los dominios de salida de una fila. Hay 172 032 términos de operador y 16 800 energías de frecuencias restringidas. Se comprueba el coste binario de la tercera operación del árbol en 2 721 casos con $\eta=1/1024$ y $b=1/64$, tomando la menor codimensión admisible en cada caso.
* Para reproducir la primera línea del experimento con semilla 8101228 se emplean polarización y autocorrelación. Si $R(z)=\sum_i|D_i\cap(D_i+z)|$, la energía sumada sobre las filas, después de restringir la entrada a $F$ y promediar en traslados de salida, es
$$
 \frac1{|U||F|^2}\sum_{x,y\in F} R(B(x,y)).
$$
En efecto, cada carácter en la transformada de $R$ recibe el promedio de la fase, igual a la fracción de $x\in F$ en el radical de la forma restringida. Se recuperaron los 84 casos, 64 núcleos no triviales, 3 036 energías restringidas y 78 mejoras estrictas.
* Se reconstruyen los momentos cuarto y sexto al añadir un signo independiente por paso, para los tamaños del uno al 256. Además se forman 16 productos agrupados de polinomios con coeficientes de ambos signos. Con $N$ repeticiones de tres coordenadas y $2d$ factores, el promedio sin normalizar es un polinomio de grado a lo sumo $d$ en $N$, pues cada signo utilizado debe aparecer un número par de veces. Para un patrón fijo de coincidencias de índices, elegir sus distintos bloques de tres da un factorial descendente en $N$. El coeficiente dominante se extrae mediante diferencias de las evaluaciones exactas de Fourier y se compara con una enumeración separada de emparejamientos de Wick sin aristas internas. En grado impar el promedio es cero.
* Con permutaciones obtenidas por preservación de la adyacencia del cuadrado y con inversas explícitas, se recuperan 5 184 pares compatibles de 16 384. En la acción de dos cuadrados sobre su producto y sobre una copia separada del primero, las órbitas del derivado tienen tamaños $2,2,4,4,4,4$. Se comprueban bilinealidad, acción en el cociente y la condición de cruce para los 1 638 400 pares de marcas. Se prueban asimismo 1 048 576 pares de grafos de cuatro vértices con lazos opcionales.

Estas cuentas finitas no certifican el paso al ultralímite, la analiticidad ni la conclusión asintótica. Esas partes están cubiertas por el razonamiento anterior.

## Versiones examinadas

Huellas SHA-256 de las dos entradas modificadas, las tres notas revisadas, los apoyos consultados y los controles con sus salidas.

~~~text
1696de2688a34ae1f854ebce871044da5c2550a786ab46d2a560a42afa6ac035  review/versions/alternating-limits-input.md
badcd8e1cc761edd5e661300d4bd0dceee5272bbaa00ae2a8d95ea2686fee194  review/versions/bilinear-crossings-input.md
0158b1732a5c168de77c07c0dd71e0cc562253fd7d1106556d4fb8bf6c73ce2d  notes/alternating-moments.md
25022a6aa1d5c365bb7ed5a237b1111be49430e1bdf5cb28cc9c71c2afbb8656  notes/alternating-limits.md
6df0fa9e08bb48576a37cdab6e52fef0aae841d3683d2d0e78a4e30b7e3ce705  notes/bilinear-crossings.md
7a3539d49f79de94a9286e369bb7454bd2b9a32ffd8c77cab52a7feac0c96726  experiments/bilinear_crossings.py
dcb85adcb65bd83c12d7ef77ef43b24c830ea3256589ca963c6606985adb673e  outputs/bilinear-crossings.txt
aacc6f902d04f50d14f27959784d7cb52848b22a37d6735663b2ab79cc89768a  notes/commutators.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
3e71ea196facf139f9e4686f8371505051b3a15a7f0292cc1674ae887623f88c  sources/1111.5884.txt
350a7725f68eeccd0e2efd8b55b6fbbf95374d81aba7c7a9d5493fdbd2c0164b  sources/2311.05762.txt
eea08f598208424359c7d93bbbe7d00745a16e7f6e907072bd177c20c1687cc8  sources/2602.03298.txt
ba90ffadf040cbc37845ed3609737071d704cfbf38c51e933ebcc50b395b37f1  review/bilinear-check.py
6726f7489d531f056b712fc6d45984228bfbc41cec3c69297f7e04435ca60661  outputs/bilinear-review.txt
~~~
