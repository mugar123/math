# Revisión independiente de los dos criterios de retorno

28 de diciembre de 2026. Revisor interno de IA `/root/review_returns`, sin historial de los investigadores. Se leyeron los enunciados, las demostraciones y el antecedente sobre fases. El programa de la revisión se escribió sin usar los experimentos de los autores.

**Dictamen.** Acepto el [criterio de letras finitas](../team/810/orquestador/retorno_por_tipos.md), el [criterio métrico](../team/810/orquestador/retorno_metrico.md) en su versión corregida y la aplicación «Detección mediante fases». Las cuatro objeciones de alcance se han resuelto. Las tres conclusiones son condicionales. Sigue sin demostrarse la existencia de las particiones, los recortes o las fases requeridos para una tabla arbitraria del 810.

## 1. Qué se cuenta

Según [el enunciado formal](../sources/ErdosProblems/810.lean), se pregunta por una densidad absoluta positiva para **todo** orden grande, en grafos simples con a lo sumo tantos colores como vértices. Se incluyen ciclos con cuerdas y se permiten coloraciones que no sean propias. Los textos revisados trabajan con inyecciones parciales y una ley de colores que puede depender del orden. No añaden una reducción general a sus hipótesis de retorno.

En una tabla propia de lado $n$ con al menos $\alpha n^2$ celdas y $m\le L n$ colores usados, cada color ocupa a lo sumo $n$ celdas. Por tanto $m\ge\alpha n$, y con $z$ uniforme la dispersión se cumple para $C=1/\alpha$ y la masa de marcas es al menos $\alpha/L$. Una pareja de marcas distintas del mismo color tiene dos filas y dos columnas distintas. Si sus dos cruces están ocupados, las cuatro celdas forman un rectángulo con repetición. Para una tabla arcoíris solo contribuyen a $\Lambda(A)$ las parejas con $x=u$, cuya masa es $\mathbb E_z|D_z|/n^2\le 1/n$. Es esta cota la que contradice un límite inferior positivo. En la formulación abstracta se usa exclusivamente la cota por posición, que permite coincidencias entre colores.

En lo sucesivo $x,u$ son filas uniformes independientes entre sí y de $z$. Todas las normas de corte llevan las probabilidades de las variables indicadas. Usaré la consecuencia de (1) válida para $f\ge0$
$$
 \mathbb E_{z,x}1_{x\in D_z} f(x,p_zx)
 \le C\mathbb E_{x,y} f(x,y).
$$
También se puede fijar $y$ y sumar las probabilidades sobre $x\in I$, lo que da $C|I|/n$. El primer uso controla descartes. El segundo evita perder un factor inverso al tamaño de una parte al estimar los cruces.

## 2. Objeciones transmitidas y respuesta

El [original métrico](versions/retorno_metrico-input.md) está archivado. El cotejo de las dos versiones da exactamente cuatro párrafos modificados. Revisé de nuevo los cuatro.

1. **Dominio de la distancia, línea 18.** La condición 1 permite una fila $u$ sin marca. La fórmula solo usa $p_zx$, de modo que está bien definida para $x\in D_z$ y $u\in X$. Así lo especifica ahora el texto.
2. **Recorte con margen, línea 35.** La positividad de la masa inicial no garantiza distancia positiva a la frontera. En $G=[0,1]$ se puede tomar $g=1/2$ constante y partir en $[0,1/2)$ y $[1/2,1]$. Incluso con todos los desplazamientos cíclicos uniformes y $A=P=1$ no queda ninguna marca cuya bola de radio positivo se contenga en su parte. El ejemplo revisado exige la masa, los tipos, la inclusión de la bola cerrada de radio fijo y el cumplimiento del umbral para $U$. Con ellos la clase de filas y el hecho de mantener la columna garantizan que el promedio se conserva.
3. **Prohibición local, línea 179.** La versión nueva distingue la prohibición por sí sola de su conjunción con dispersión y densidad. En la identidad con $A(x,y)=1_{x\le y}$ y todas las diagonales marcadas, cada pareja distinta tiene exactamente un cruce activo. Si se retienen $m\ge\delta n$ marcas repartidas en $r$ tipos, hay $\sum_s m_s^2-m\ge\delta^2n^2/r-n$ desacuerdos ordenados del mismo tipo. Esta cantidad impide (2) para $\epsilon<1$ con $r$ fijo. Aquí se necesita $C\ge n$. El ejemplo solo descarta la implicación local.
4. **Cuantificadores en las fases, línea 189.** La masa $\delta_1$ debe fijarse antes de elegir una lista, su longitud y $\epsilon$. En particular, el umbral para $U$ usa esa masa antes de elegir la lista definitiva y la escala. El texto exige ahora una sola constante para toda sucesión de listas de longitud acotada elegidas en función de $n$. El número de tipos sí puede depender de la sucesión y la precisión.

La nota de letras finitas mantuvo su huella de entrada.

## 3. Proyecciones y orden de elecciones

Compruebo el argumento común. En dos espacios finitos con ley producto sea $P_{\mathcal I}$ la esperanza condicional que promedia la primera coordenada por partes y preserva la segunda. Para multiplicadores reales se puede maximizar la norma de corte con signos por linealidad en cada uno. Si un test de $f-P_{\mathcal I}f$ supera $1/j$ en valor absoluto, al registrar el primer signo se obtiene $\mathcal J$ tal que el producto de los signos es medible en la proyección nueva. Cauchy y Pitágoras dan
$$
 \|P_{\mathcal J}f\|_2^2-\|P_{\mathcal I}f\|_2^2
 =\|(P_{\mathcal J}-P_{\mathcal I})f\|_2^2>j^{-2}.
$$
En letras la suma de energías se acota por uno, pues los indicadores son disjuntos. En el caso métrico hay a lo sumo $j$ pruebas de norma supremo uno en la etapa $j$, por lo que bastan $j^3$ refinamientos en esa etapa. Todo nivel fijo tiene un número acotado de partes aun con una ley de $z$ arbitraria.

Extraigo una subsucesión de convergencia para cada energía a nivel y prueba fijos. Para la prueba $i$, los límites $e_{i,j}$ aumentan hacia $e_{i,\infty}\le1$. Puedo retrasar el paso al nivel $m$ hasta que las energías de las primeras $m$ pruebas en ese nivel estén a distancia menor que $1/m$ de sus límites a nivel $m$. Así $j(n)$ crece y la energía de cualquier prueba fija converge a $e_{i,\infty}$. La diferencia cuadrática entre proyecciones en los niveles $j(n)$ y $j$ fijo tiende a $e_{i,\infty}-e_{i,j}$. Esto justifica el doble límite en $L^1$ por Cauchy. Para las medidas basta truncar la serie de $d_*$, cuya cola tras $m$ términos es a lo sumo $2^{1-m}$, y aproximar cada prueba continua en norma uniforme.

El refinamiento posterior $\mathcal I$ puede depender de las propias funciones y no tiene por qué estar encajado en el nivel lento. Para un residuo $R$ de corte pequeño,
$$
 \|P_{\mathcal I} R\|_1 \le |\mathcal I|\,\|R\|_\square .
$$
Por cada parte se usa como primer multiplicador su indicador y como segundo el signo de su media en cada columna. Si $\mathcal I$ refina el nivel fijo, el promedio de ese nivel es invariante al proyectarlo en $\mathcal I$. Descomponer por la proyección lenta y usar la contracción en $L^1$ prueba (5) de letras y (6) métrica. La cota es uniforme para todo tamaño máximo fijo de $\mathcal I$. Puede elegirse primero el nivel de partida y **después** conocer ese tamaño máximo, porque solo el término que tiende a cero se multiplica por él.

## 4. El núcleo métrico y el límite con un conjunto malo arbitrario

Los hechos de análisis usados son válidos para espacios métricos compactos con medidas de probabilidad borelianas. Para precisar su alcance, $C(G)$ es separable en la norma uniforme, por ejemplo usando la subálgebra racional generada por distancias a un conjunto numerable denso y aproximación uniforme. Una diagonal sobre las integrales de una familia densa produce un funcional positivo de masa uno y por representación de Riesz una medida límite. De aquí la compacidad secuencial de $\mathcal P(G)$ para $d_*$ y, de la misma manera, la de las leyes en $\mathcal P(G)\times G\times\{0,1\}$. La densidad de las continuas en $L^1(\nu)$ se obtiene aproximando indicadores por regularidad entre un compacto y un abierto. Estas aplicaciones no requieren regularidad de $U$ ni una densidad de los histogramas respecto de una medida de referencia.

Para $t$ fijo el núcleo $K_t$ tiene mínimo $a=e^{-\operatorname{diam}(G)/t}>0$. La continuidad conjunta de $p_t$ se sigue por continuidad uniforme del núcleo y convergencia débil. El mismo argumento con el cociente, uniformemente acotado para ese $t$, da continuidad conjunta de $F_t$ y $J_t$. La cota independiente de $t$ en (3) sí requiere otra idea. El anillo de radios $jt,(j+1)t$ admite una cubierta por a lo sumo
$N^{\lceil\log_2(2(j+1))\rceil}$ bolas de radio a lo sumo $t/2$. En una de masa $m>0$ el denominador es al menos $m/e$, así que su contribución es a lo sumo $e^{1-j}$ para $F_t$ y a lo sumo $e^{1-j}(j+1)t/\rho$ para $J_t$. El solapamiento solo aumenta la cota. Las dos series convergen al multiplicar por el número polinómico de bolas.

La condición de ley de $(\mu,v)$ se comprueba por la identidad
$$
 \int h(\mu,v)\,d\nu=\int\left(\int h(\mu,b)\,d\mu(b)\right)d\nu .
$$
En cada tablero vale al condicionar en la parte de filas del nivel lento y en la columna. Para $h$ continua la función interior es continua en $\mu$, así que la identidad pasa al límite. Aquí sería peligroso suponer que cualquier independencia condicional pasa a un límite débil. Se preserva esta identidad específica.

La medida que añade una segunda muestra $b$ con peso $K_t(v,b)/p_t(\mu,b)$ tiene marginal $(\mu,b)$ exactamente $\nu$, por cancelación al integrar en $v$. Su otra marginal es $F_t\nu$. Para $f$ continua la diferencia entre las dos integrales es a lo sumo
$$
 \omega_f(s)+2\|f\|_\infty C_G t/s
$$
para cada $s>0$, separando las distancias mayores que $s$ con $J_t$ de radio $s$. Primero se hace tender $t$ a cero y después $s$. La cota uniforme de $F_t$ da (4) para $f$ medible acotada al aproximarla en $L^1(\nu)$.

Se incluye $1_U$ en la ley límite antes de fijar la escala. La submedida donde la última coordenada es uno tiene respecto de $\nu$ una derivada $f\in[0,1]$ por Radon–Nikodym. Se aplica (4) a esa única función. Para concluir (7) basta elegir el error límite menor que $\xi/(2C)$ y pasar a los tableros a $t$ fijo, probando la función continua $(\mu,v,e)\mapsto e(F_t(\mu,v)-1)$. La otra condición de (7) se consigue simultáneamente por (3).

**Prueba de tensión del orden de los límites.** En $[0,1]$ sean $\mu_n=(2\delta_0+\delta_{1/n})/3$ y $t_n=1/(n\log2)$, con $\delta_x$ la masa de Dirac. El núcleo entre los dos puntos vale $1/2$. Se obtiene $p_{t_n}(\mu_n,0)=5/6$, $p_{t_n}(\mu_n,1/n)=2/3$ y $F_{t_n}(\mu_n,0)=21/20$. Para el indicador de la primera posición el exceso integrado es $1/30$ para todo $n$. El paso de la nota evita exigir convergencia uniforme sobre leyes variables.

## 5. Recortes y denominadores

En letras $a,b,r,\xi$ están fijados antes de elegir $\mathcal I_0$. Con $\sum_t\|h_t^*-p_{0,t}\|_1\le ab\xi/(4C)$, el argumento del apartado 3 y la desigualdad triangular dan las dos cotas (7) de letras, dejando margen para el término evanescente. En el caso métrico se elige $t$ antes de invocar los tipos para $\epsilon=t\log 2$. Entonces $a$ y una cota $r$ para los tipos ampliados ya se conocen. Los valores $p_t$ pertenecen a $[a,1]$, de manera que basta multiplicar el número original por $1+\lceil 1/a\rceil$. La continuidad uniforme para este $t$ y la desigualdad de Markov convierten la aproximación en esperanza para $d_*$ en (8) métrica, incluso con el supremo en el argumento del núcleo. Se usa adicionalmente la desigualdad triangular a través de $\mu_{\mathcal I_0}$ para comparar el refinamiento con $\mu_*$.

Al tratar los tipos se ha extendido su indicador a una partición de **todas** las parejas $(x,z)$. Es legítimo ignorar partes de colores de probabilidad cero. Las elecciones son primero $j$ grueso, luego la partición de filas por intervalos de las frecuencias $q_{j,s}$, después $K,s_*$ y finalmente $j'$ fijo. No se controla el tamaño del nivel lento de colores al aplicar un test de corte. Solo se usa su residuo y su cercanía al nivel fijo $j'$.

Para ambos argumentos las partes pequeñas cuestan como máximo $K s_*=\delta/32$. Cada tipo que se descarta por frecuencia $r_{IZs}<b$ aporta menos de $b$ en promedio en su rectángulo, y se pierde como máximo $rb=\delta/128$. Además,
$$
 \frac2b\sum_s\|q_{j',s}-q_{j,s}\|_1
 \le \frac2b\left(\frac{b\delta}{512}+\frac{b\delta}{512}\right)
 =\frac{\delta}{128}.
$$
En letras, por dispersión la condición $P<\kappa$ cuesta a lo sumo $C\mathbb E A1_{P<\kappa}\le C\kappa=\delta/8$ si $P$ es el promedio condicional. En la variante general es una hipótesis. Las frecuencias iniciales menores que $2a$ afectan a lo sumo una fracción $2ka$ de cada parte inicial en cada columna, con coste $2Cka=\delta/128$. La desviación mayor que $a$ cuesta $\le b\xi/2$ en letras y $\le b\xi$ en el criterio métrico. Al restar los costes de $3\delta/4$ y $\delta$ respectivamente queda en ambos casos al menos $\delta/2$.

En las parejas retenidas del mismo tipo ampliado, los denominadores de columna son al menos $a$ y difieren en a lo sumo $a+a+a$, por las dos desviaciones y la amplitud del intervalo. Su cociente queda entre $1/4$ y $4$. Los numeradores en letras son iguales por (2), incluidos los ceros. En el criterio métrico sus cocientes están entre $1/2$ y $2$. El peso está acotado por $1/(s_*ab)$, constante fija una vez elegidos los niveles. Las excepciones de medida $o(1)$ cuestan por tanto $o(1)$ en peso.

En los ejemplos por renombrado, la igualdad de las diagonales marcadas después del cambio de letras y su invariancia por $\lambda_z$ aseguran el retorno a la diagonal **de cada columna**. En el modelo métrico, aplicar la isometría a una de las distancias hace común el punto cruzado, y la desigualdad triangular inversa da el error por distancia entre diagonales. Una partición finita de diámetro a lo sumo $\epsilon$ existe por compacidad. Si la identidad de intercambio falla en $o(1)$ de las ternas, todos los pares diagonales podrían estar entre las excepciones. Por ello importa conservar explícitamente la condición de punto fijo de las diagonales, como hacen las dos notas.

## 6. Dos sustituciones en variables distintas

Para la masa total se fija $z$ y se cambia la suma en $x$ por la de $y=p_zx$ sobre su imagen. La inyectividad parcial y el tamaño común de $X,Y$ conservan el factor $1/n$. Tras fijar $I,s$ y la letra de la marca, el conjunto permitido para $u$ y toda la información restante sobre la marca de $x$ producen multiplicadores separados de $u$ e $y$. En el caso métrico se discretiza únicamente el parámetro $g(x,y)$ del numerador con una red finita. El denominador original puede permanecer exacto en el multiplicador de $y$. Para un error uniforme de núcleo $\gamma$ el coste de discretizar y deshacer la discretización es a lo sumo $2\gamma/(s_*ab)$. Se toma primero el límite en $n$ a red fija y luego $\gamma\downarrow0$. Esto da el primer cambio por corte.

El segundo cambio al promedio en $\mathcal I$ se estima en valor absoluto. Para $u,y$ fijos la masa en $z$ procedente de $x\in I(u)$ con $p_zx=y$ es a lo sumo $Cs_I$. Se cancela $s_I$ antes de integrar, por lo que la cota restante es $C/(ab)$ por el error medio, sumado sobre letras o maximizado en el parámetro métrico. El coste es a lo sumo $\xi$. Una vez cancelado el denominador de columna se obtiene, con $m_{zIs}=|M_{z,I,s}|/n$,
$$
 \mathbb E_z\sum_{I,s}\frac{m_{zIs}^2}{s_I r_{IZs}}
 \ge \mathbb E_z\left(\sum_{I,s} m_{zIs}\right)^2
 \ge \delta^2/4.
$$
Para cada $z$ los $s_Ir_{IZs}$ suman uno. Las clases de denominador cero no contienen marcas conservadas. La estimación compara la masa real con la expresión anterior después de dos sustituciones. No exige que la masa directa iguale el término de Cauchy en cada tablero.

Para la pérdida por **un cruce** se fija ahora $y$. Para cada $z$ queda a lo sumo un $x$ admisible. Se mantienen sus restricciones y para $u$ se amplía por positividad, conservando el bloque, el tipo y la cercanía de las dos frecuencias de nivel fijo. Al fijar una parte de $\mathcal Z_{j'}$, tanto esa cercanía como $1_U(u,y)$ son funciones de $u$. El resto depende de $z$ una vez fijados parte de filas, tipo y letra o punto de la red. Para la pérdida por distancia se mayoriza el indicador por $\min(1,L_z(x,u)/\rho)$, continuo en el parámetro de la red. Se puede aplicar el corte en $u,z$ al residuo $d_s-q_s^*$. El número de partes es fijo y el promedio posterior en $y$ no multiplica la cota por $n$.

En el siguiente cambio $q_s^*\to q_{j',s}$, a $u,y,z$ fijos se usa a lo sumo un tipo de la marca de $x$. El coste es
$$
 \frac1{s_*ab}\sum_s\|q_s^*-q_{j',s}\|_1\le\xi.
$$
La cercanía conservada y la oscilación en $I$ dan $q_{j',s}\le r_{IZs}+b\le2r_{IZs}$, lo que elimina la frecuencia de tipo. Por dispersión queda a $u,y$ fijos la suma con coeficiente $2C/|I|$ del núcleo dividido por su promedio en $I$, con el indicador o la penalización correspondientes. En letras, entre las filas de $I$ hay exactamente $|I|p_{I,h(u,y)}(y)>0$ con la letra de $u$, y la suma normalizada sin penalización vale uno. En el modelo métrico corresponde a $F_t$ o a $J_t$. Se obtienen ambas fórmulas (10).

**Cierre de las constantes.** En letras sirve $\eta=\kappa\delta^2/(320C)$. La fracción de $U$ es a lo sumo $2\eta/\kappa$. Los dos sentidos cuestan a lo sumo $5(4C\eta/\kappa+\xi)+o(1)$. Al restarlo de la masa queda al menos $(93/512)\delta^2-o(1)$ con ambos valores de $W$ al menos $\kappa/2$. En la nota métrica, $C|U|/n^2\le\xi/10$. Los costes por $U$ y por distancia en el primer sentido son como máximo
$$
 2(\xi/10+\xi+\xi)+\xi=26\xi/5,\qquad 2\xi+\xi=3\xi
$$
más términos evanescentes. Así $41\xi/5$ cabe en los $12\xi$ de la nota. La comparación inversa por ocho deja al menos $\delta^2/4-109\xi-o(1)$ con ambos valores de $W$ al menos $\kappa$. En ambos casos se convierte masa ponderada en probabilidad multiplicando por $s_*ab$, y después se multiplica por el cuadrado del correspondiente umbral de $W$. Una subsucesión con $\Lambda(W)\to0$ queda excluida. La constante resultante puede depender de la subsucesión elegida para llegar a la contradicción.

Como contraste, la métrica discreta en las letras también recupera cualitativamente el criterio finito. Basta restringir a las marcas de $D'_z$ con $P\ge\kappa$, de masa al menos $5\delta/8$, y usar $\rho=1/2$, una sola clase de filas y umbral $\kappa/2$. Las dos distancias son iguales salvo las excepciones de (2). Esta deducción requiere reducir $\eta$ hasta que $2\eta/\kappa\le (5\delta/8)^2/(10^5 C)$. La prueba directa permite el valor mayor comprobado arriba.

## 7. Detección mediante fases

El [antecedente sobre fases](../notes/phase-return.md) pide detección con dos multiplicadores adicionales arbitrarios. Para los datos comunes, tomar ambos iguales a $1_{x\in D_z}$ en su variable respectiva da la hipótesis usada aquí. La nueva nota enuncia directamente el supuesto para su propia ley de inyecciones parciales. La prueba no necesita la segunda hipótesis del antecedente sobre pesos simétricos ni las estimaciones de caracteres de sus aplicaciones.

Un fallo de corte mayor que $1/j$ tiene un test concreto, incluso si el supremo sobre las fases no se alcanza. Redondear los tres factores dentro del disco unidad con error a lo sumo $1/(10j)$ cambia el producto a lo sumo $3/(10j)$ por telescopado. Se puede usar una malla de $\lceil 64j\rceil$ intervalos iguales en vueltas para la fase y una red finita del disco para los dos multiplicadores. La proyección nueva recoge las tres elecciones. Cauchy, aplicado al valor absoluto de la correlación compleja con el residuo real, da una ganancia de energía de al menos $(7/(10j))^2>1/(4j^2)$. Conservar todos los datos anteriores mantiene el encaje aun si reaparece una fase con otra malla.

Para la incorporación $\ell\ge1$ de una fase, cada casilla pertenece a la banda de frontera con probabilidad $\delta_1 2^{-\ell}/(8C)$ bajo rotación uniforme. Una rotación cuesta como máximo esa fracción y preserva la calidad del redondeo. La suma de los costes de marcas es a lo sumo $\delta_1/8$ por dispersión. A etapa $j$ fija hay un máximo fijo de incorporaciones y longitudes de intervalo acotadas inferiormente. Es posible elegir $\rho>0$ menor que todos los márgenes de esa etapa, independientemente de $n$.

Se aplica el argumento diagonal del apartado 3 a las proyecciones $P_j$ del tablero. Sea $W=P_{j(n)}$ y sea $T(B,H)$ la forma bilineal del supuesto. La simetría por intercambio de las filas y la detección en la subsucesión dan
$$
 \Lambda(A)-\Lambda(W)=T(A-W,A)+T(A-W,W)=o(1).
$$
Las tres funciones probadas son reales y acotadas en valor absoluto por uno. Se fija $\kappa=\delta_1/(16C)$ antes de elegir $j$ por aproximación en $L^1$, suficiente para que $U=\{P_j\ge2\kappa,\ W<\kappa\}$ cumpla el umbral con $\delta=\delta_1/2$. La lista de esa etapa se completa a dimensión fija con unos. Si se trabaja en una subsucesión se puede asimismo completar con unos en los órdenes omitidos. Su toro con la métrica del máximo es compacto y doblante, como se ve cubriendo en cada coordenada por arcos de radio mitad.

Para **cada** precisión, las marcas que se pierden por $P_j<2\kappa$ tienen masa a lo sumo $2C\kappa=\delta_1/8$ por el promedio condicional. Junto con las fronteras se conserva al menos $3\delta_1/4$. Acercarse en todas las fases y mantener la clase de filas dentro de una columna conserva el átomo de $P_j$. Al restringir el recorte tampoco aumentan las excepciones de (2) en medida ambiente. Se aplican las dos condiciones del criterio métrico con $\delta_1/2$, sin dependencia circular entre el número de fases y el tamaño permitido de $U$.

## 8. Comprobaciones reproducibles y versiones

Usé CPython 3.12.14 y solo la biblioteca estándar, sin semillas ni dependencias de los programas del equipo. Desde la raíz del proyecto se reproduce la [salida](../outputs/returns-review.txt) del [programa](returns-check.py) con

```sh
python3 -B review/returns-check.py | cmp - outputs/returns-review.txt
```

* Se enumeran las 512 máscaras de tres por tres y las cinco particiones, con pesos $1,2,4$ en la primera variable. Se comprueban 12 800 cotas de proyección del residuo y 19 456 comparaciones entre niveles. La razón máxima observada entre norma $L^1$ proyectada y corte fue $11/8$, lo que impide suprimir sin justificación el factor de complejidad.
* Para las métricas de camino y estrella de cuatro puntos se recorren los 286 histogramas de masa entera diez, cinco escalas $t=1/(k\log2)$ y los 16 subconjuntos. Se comprueban el transporte normalizado y las cotas finitas con 45 760 pruebas de subconjuntos. Se reproduce también el exceso $1/30$ del ejemplo de escala móvil.
* Se verifica la renominación cíclica de la nota en 8 280 ternas de órdenes dos a trece. Para $y=u+z$ la traslación de letras $v\mapsto v-y^2-1+zu$ produce $xu+z(x+u)$. Al abarcar todas las filas, los valores de la columna recorren uniformemente una clase lateral del subgrupo generado por $y$ y ambos núcleos dan entrada uno. Con bloques propios el núcleo métrico superó uno en 602 casos.
* Un segundo banco usa isometrías involutivas del cubo de ocho puntos, dominios parciales y 30 colores de masas desiguales con coincidencias en las casillas. Se ensayan los dos núcleos y una etiqueta binaria. La dispersión da $C=2$. Se contrastan las dos sustituciones con sus errores finitos de corte y de media, la fórmula de la masa tras cancelar, la desigualdad de Cauchy y 384 cotas de entrada. En el caso binario aparecen 50 parejas ordenadas de pesos desiguales, con cociente máximo $10/7$. El programa calcula fracciones exactas y expresa las masas largas mediante intervalos racionales de ancho $10^{-6}$.
* Las 262 144 pruebas con raíces cuartas dan 492 máscaras con un test de correlación mayor que $1/4$. Se comprueban la ganancia de energía y la identidad bilineal. La búsqueda se limita a esos testigos. Para las mallas se enumeran 3 072 rotaciones racionales y se verifica la conservación de átomo en 1 680 cruces próximos no diagonales. El ejemplo triangular de orden 32 con cuatro tipos da 224 desacuerdos.

Estos controles finitos no prueban convergencia. La revisión es matemática y computacional, sin verificación en Lean ni dictamen de prioridad.

### Huellas SHA-256

```text
a29c7b7ddf0bdc2519af76aca513edb9db144c6e745f469ba878c6569b7213f5  team/810/orquestador/retorno_por_tipos.md
156db35f3b0c5dbf1751bbd5b6e5d8bf8cec803a2339d87ff8bbd7864dce7b40  team/810/orquestador/retorno_metrico.md
a46b0df79af041e689b755f55747913eebdd84858f89cd5f530a12e6c8e8d677  review/versions/retorno_metrico-input.md
c34115d1d650fe3cbf73fcc5e9448bdd5c2b312892ea32fb0722027cad5e5741  notes/phase-return.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
e1c6cfb53b48acf5945b3e11d5c99d83441a1af2be39712060ecedcfed289568  review/returns-check.py
4aa7d8d79143e2fbcd24e9dbd7f46edd97fd506c18a503d9c7cf0b832df3554d  outputs/returns-review.txt
```
