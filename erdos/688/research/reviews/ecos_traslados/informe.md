# Lectura independiente de B-211 · Los desplazamientos del exceso

Codex, `lectura_ecos`, encargado como revisor de `ecos_traslados` el 26 de diciembre de 2026. Inicio a las 19:17 UTC. Base local `a5373caf7303e2cb09b3167bf3de9e76159cbd48`, copia `c3e3ecf7a61060d0c324b3a9bd54458f6d628147`, versiones 49/7/82. La única diferencia al iniciar era la reserva en el catálogo. Sin remoto configurado.

## 1. Reconstrucción en frío

Registrada a partir de la ficha, el estado, el relevo y la presentación de los resultados del autor, antes de recorrer las demostraciones y el programa. No es una lectura ciega del título ni de las conclusiones esperadas.

Fijo $1/e<u<v<1/2$. En cada $n$ y para **cada** elección de un residuo por primo $n^u<p\le n^v$, cuento las clases sobre $[1,n]$ y solo después identifico los extremos cíclicamente para los desplazamientos. Escribo $D$ para el grado, $U=1_{D>0}$, $g=D-U$, $w=E g$, $s=\sum 1/p$, $R(h)=E g(x)g(x+h)$. La media es sobre los $n$ enteros. Espero $R(0)=s^2-w+o(1)$ por el segundo momento. En cualquier sucesión con $w\to0$ la suma de $R$ sobre retardos distintos, incluido el cero, debe ser a lo sumo $s+o(1)$ **uniformemente** para cardinal acotado, incluso si se eligen al final. Para los demás queda $s-s^2+o(1)$. Hay que comprobar hasta qué cardinal creciente vale lo mismo, si se suma sobre mapas afines distintos y bajo qué hipótesis se consigue una cota estricta de $0{,}75935$ en un retardo de orden grande para $R(h)/s^2$. El límite $1-\log 2$ corresponde a tomar la banda extrema, no a cualquier par fijo interior.

Mi primer ensayo es promediar $D$ con pesos de probabilidad $a$ sobre traslaciones. El segundo momento del promedio debe ser $s^2+s\sum a^2+o(1)$. Al restar al menos el cuadrado de la media de la unión queda un tope $s\sum a^2+O(w)+o(1)$ para el segundo momento del exceso promediado. Habrá que dividir por $\sum a^2$ y controlar las colisiones al sumar direcciones. Intentaré romper la desigualdad con divisibilidad al envolver, torsión corta, elección adaptativa de filas y concentración localizada. Para el modelo sin pasos comprobaré si una misma realización cumple los controles **a la vez** para todos los mapas y subfamilias y si la corrección entera conserva la señal.

La prueba se detiene al decidir los límites y los criterios condicionales. En el #688 una cota $w\ge c>0$ en toda asignación de una sola banda interior para todo $n$ grande obligaría a gastar al menos $(1+c)n$ incidencias en una cobertura que la contenga. Eso excluiría cortes fijos entre $e^{-1-c}$ y $u$, y por monotonía daría $\limsup\varepsilon_n\le e^{-1-c}$. Hay que separar esa implicación de la existencia del solapamiento que la activaría. Un modelo sin pasos prescritos solo puede delimitar el método.

## 2. Dictamen y fuentes

**Favorable como prueba escrita**, con las precisiones de alcance de esta lectura. Revisé de principio a fin el [informe de B-211](../../packets/ecos_traslados/informe.md) y su [verificador](../../packets/ecos_traslados/verificar.py). Las referencias numéricas siguientes son las del autor.

| Bloque | Decisión |
|---|---|
| §§1–2 | Acepto (1)–(9), incluidos los errores finitos, las colisiones y los dos regímenes de cardinal creciente. |
| §§3–4 | Acepto (10)–(19), en particular el límite superior **estrictamente** menor que $0{,}75935$ solo con la masa y el orden prescritos. |
| §5 | Acepto la inclusión en un subgrupo común de orden a lo sumo tres para $C\ge0{,}7594$. Acepto (20)–(21). La transferencia simultánea a $Z_q$ requiere un repertorio común con $\lvert\mathcal H\rvert w=o(1)$ para que la excepción garantizada sea despreciable. |
| §6 | Acepto ambas implicaciones condicionales. No se demuestra la hipótesis de ninguna. |
| §§7.1–7.5 | Acepto (22)–(25) para indicadores auxiliares. El momento normal que multiplica a $u^{32}$ en §7.3 es $31!!$. |
| §§7.6 y 8 | Acepto la obstrucción exacta para ese ciclo y la cota de Parseval para primos distintos. Distingo abajo el recibo original del integrado. |

Las [listas de la ronda 3](../../../concentracion/ronda3/listas.md) dan la comparación de excesos. La [afinidad de la ronda 5](../../../concentracion/ronda5/afinidad.md) y su [dictamen](../../../concentracion/ronda5/revisiones/afinidad.md) ya daban el caso acotado y la constante antigua, con hipótesis ligadas al corte límite. En particular, su (5) se recupera dividiendo (6) por $s^2$, pasando $R(0)$ a la derecha y tomando el límite con soporte acotado. B-211 da una tasa, un conjunto más amplio de permutaciones, un argumento entero y un contraste de escalas. Leí las seis fuentes de la tarjeta y el control heredado. Para el recuento elemental cotejé [B-72 §1](../../packets/adversaria/informe.md), para la comparación [B-102 §1](../../packets/distancia/informe.md) y para las incidencias la [ronda 8](../../../concentracion/ronda8/campoTernas.md), [B-70](../../packets/armonicosp/informe.md) y [B-196 §6.1](../../packets/choque_entre_bandas/informe.md). El contraste con B-204 usa su [alcance](../entera_cuarta/alcance.md) y §§1–5 de su dictamen. No revisé como resultados propios las extensiones posteriores de B-204, la bibliografía indirecta ni las formalizaciones. Las implicaciones examinadas se reconstruyen aquí sin depender de ellas.

## 3. Recuentos, promedios y cajas

**§1.** El dominio ampliado admite cualquier conjunto de $M$ primos en $(n^{u_0},\sqrt n]$ con $u_0>1/3$ fijo y $s$ separado de cero. Cada potencia prima en $(m,2m]$ aporta al menos un factor de su primo al binomial central, sumando los incrementos de los pisos en la valoración. De ahí $\sum_{d\le X}\Lambda(d)=O(X)$ por intervalos diádicos. En $\log(\lfloor X\rfloor!)$ sustituir $\lfloor X/d\rfloor$ por $X/d$ cuesta $O(X)$. Dividir por $X$, comparar con la integral de $\log t$ y restar la serie convergente de potencias superiores da $\sum_{p\le X}(\log p)/p=\log X+O(1)$. Por partes entre los extremos declarados se obtiene $\log(v/u)+O_{u_0}(1/\log n)$, también en bandas variables. Separar en $\sqrt X$ da $\pi(X)=O(X/\log X)$, luego $M/\sqrt n=o(1)$ incluso en la raíz.

Al contar $D(D-1)=g^2+g$ se pierden la diagonal $\sum p^{-2}$ y a lo sumo $M(M-1)/n$ por redondeo. Si $0<h<n$, para cada par distinto se suman los dos intervalos de longitudes $n-h,h$ con saltos $h,h-n$. Su error absoluto en sitios es a lo sumo dos. En la diagonal hay a lo sumo dos primos divisores **por tramo**, incluso si uno divide a $n$. De ahí $2M^2/n+4n^{-u_0}+4/n+s n^{-u_0}$, y el $M/n$ de (2) cubre el error de $ED$ en la identidad. El centrado en (3) cuesta como máximo $(2s+M/n)(w+M/n)$ y los dos productos mixtos a lo sumo $2w$. La suma total de $R$ cuenta cada par de sitios una vez y vale $nw^2$.

Para (4), dividir la ecuación levantada por $\gcd(A,C)$ solo en los tramos solubles deja pasos primitivos invertibles en todos los primos considerados. Hay $O(H)$ tramos de longitud total $n$ por la unicidad de la imagen en $I$. En cada uno, $F_k$ idénticamente nulo implicaría la identidad. Si $F_k$ es constante no nula tampoco hay raíz excepcional. Fuera de una posible raíz, cuatro primos elevarían el módulo de un valor no nulo al menos a $n^{4u_0}$, superior a $O(n^{1+u_0})$. En (5) importa el producto con **todo** $D$. En efecto $E D_J(D-1)=st-\sum_J p^{-2}+O(|J|M/n)$ y fuera de la raíz el integrando es $\le3g$. La raíz cuesta $M^2/n$ y así $t\ll w+\rho$. En cada tramo se paga $m_k t+M$, por lo que solo los redondeos se acumulan $O(H)$ veces. Esto evita un error $Hw$.

**§2.** Con las copias inversas, al cambiar variable se obtiene $R(\gamma_j^{-1}\gamma_i)=R(\gamma_i^{-1}\gamma_j)$ por inversión. Para pesos positivos se pueden descartar los productos cruzados de unión y exceso. Restar $(EU)^2(\sum b)^2$ cuesta a lo sumo $2s(w+M/n)(\sum b)^2$ respecto de centrar en $s$. Esto da (6). Para pesos enteros el polinomio cuadrático con raíces en los dos enteros consecutivos que encierran la media da la corrección por varianza. La matriz de Gram real tiene entradas no negativas, de modo que usar los módulos de un vector complejo y luego Cauchy prueba (7), incluida su segunda parte al cuadrar los autovalores. Para el subgrupo de $k$ traslaciones, (6) con unos se divide por $k$, conservando el descuento de la parte fraccionaria. Para orden creciente, primero se pasa al límite en cada ventana fija. (8) y la positividad dan sumabilidad de los $r_j$ al ampliar la ventana. Las formas sobre exponenciales tienen pesos $(1-|j|/m)_+$, de ahí las dos cotas espectrales y la de la covarianza por (3).

En (8) el denominador crítico está incorporado en $b=\sqrt{\mu}$, que tiene norma dos uno. La probabilidad proyectada suma los **cuadrados** de las amplitudes en cada fibra. Los pares de índices $j,j+e_i$ forman un emparejamiento parcial para cada fibra de origen, aunque un generador sea cero o tenga orden dos. Cauchy sobre ese emparejamiento y la recurrencia del seno dan el factor $\cos(\pi/(L+1))$. El agrupamiento final usa diferencias distintas una sola vez. El error total se multiplica por $(\sum b)^2\le\min(n,L^d)$, sin otro factor $d$. Se equilibran $L^{-2}$ y $\epsilon L^d$ con $\epsilon=w+\rho$. Si $d=o(\log(1/\epsilon))$, basta, por ejemplo, $\log L\sim\sqrt{\log(1/\epsilon)/(d+1)}$. Para $|j|\le m$ la distancia entre el vector y su traslado por $j$ es a lo sumo $|j|$ veces la del paso uno, antes de proyectar. Da $O(m^2/L^2+\epsilon L)$ y la tasa del autor para $m\epsilon\to0$.

En (9) la pendiente relativa es $\pm A(i')/A(i)$, de altura a lo sumo $B$, y el término independiente se puede escribir con ese mismo denominador módulo $n$. Los parámetros exigidos en (4) se cumplen para las diferencias no idénticas. Al multiplicar **por la derecha** por $T_j$, el incremento de $z_j$ es el antiguo $\sigma A(i)$, antes de cambiar signo o pendiente. El destino permite reconstruir la fuente, aun si varias parametrizaciones representan el mismo mapa. Los dos factores de solapamiento son al menos $1-\pi^2/(2L^2)$ cada uno por telescopado y $1-\cos t\le t^2/2$. Así su producto domina $1-\pi^2/L^2$ y (6) paga a lo sumo $O(N_*(w+B\rho))$. Para un alfabeto fijo se puede tomar $L\sim\sqrt{\log(1/\epsilon)/(d+1)}$, con redondeo entero. Entonces $(d+1)L=o(\log(1/\epsilon))$, $B\le n^{u_0}$ eventualmente porque $\epsilon\ge n^{-u_0}$ y $N_*B\epsilon=o(1)$. Se mantienen las restricciones de invertibilidad.

## 4. La cota estricta de un retardo

**§3.** En el símplex la dirección $(1,1,0,-1,-1)$ conserva la masa. Su contribución cuadrática al funcional de (10) es $2-4\lambda-2\kappa>0$, imposible con ambos signos en un máximo. Separadas las rachas de longitud a lo sumo cuatro, el ciclo de cinco tiene segundo autovalor $\lambda$ y el modo constante aporta $(1-\lambda)/5=\kappa$ al cuadrado de la masa. Los productos de rachas distintas cuestan a lo sumo $2\kappa$ por producto de masas. En el ciclo de longitud al menos seis la dirección tiene ganancia $2-4\lambda$, también si atraviesa el corte, y se puede cortar por un cero. En (11) un retardo $j$ en una ventana de longitud $N$ aparece $N-j$ veces. Se envía $N$ a infinito con $n$ fijo, lo que permite torsión sin introducir independencia. El uso posterior de (8) para $0,\pm h,\pm2h,\pm3h$ sí requiere orden al menos siete.

**§4.1.** El ejemplo de cinco coeficientes tiene suma uno, suma de cuadrados $1/5+(1+10s_0-3)/10=s_0$ y un extremo cero. La serie de su autocorrelación multiplicada por $s_0$ es $s_0|\sum a_j e^{ij\theta}|^2\le s_0$. Llega al tope antiguo sin afirmar que provenga de una unión entera.

Para la contradicción extraigo primero una subsucesión que alcance el límite superior supuesto, luego límites de los $1649$ retardos y de la ley del vector binario. El orden $\ge3297=2L-1$ garantiza los $3297$ restos distintos incluso en igualdad. En (8), el tamaño auxiliar de la caja se deja crecer tras pasar al límite con esa lista fija. Esto prueba (14). El vector alternante en la matriz de Gram da
$$
0\le r_0+2\sum_{j=1}^{L-1}(1-j/L)r_j
 -4\sum_{j\ {\rm impar}}(1-j/L)r_j ,
$$
donde el tramo anterior a la resta es $\le s$. Con $r_1\ge0{,}75935s^2$, (11) da exactamente la cota superior para $\delta$ en (15). El [control independiente](control.py) usa $\sum_{j\ge1}2^{-j}/j$ con 62 términos y resto $\le2^{-62}/63$ para $\log 2$, y encierra $\sqrt5$ entre $2{,}236067977499789$ y la siguiente unidad del último decimal por cuadrados. En todo el intervalo declarado recupero $v<0{,}212695$, $r_1>0{,}071499$, $r_3<0{,}005268$, $\delta<0{,}000024$ y $0<s-\xi<2\cdot10^{-7}$. Para la masa límite antigua el tope está entre $0{,}75938470$ y $0{,}75938471$.

En la media sobre $j,k$ independientes uniformes en $0,\ldots,L-1$, $E|j-k|=(L^2-1)/(3L)$ y $E(j-k)^2=(L^2-1)/6$. Sustituir en la mitad de la media de las diferencias cuadráticas, con el término de deriva y la cota por los tres primeros retardos, reproduce (16) con $V<0{,}1531$.

**§4.2, paso más delicado.** No se puede tratar la fase $t=\bar Y+d$ como independiente de la ventana. Primero vale (17) para cada realización y cada $t$, porque $z-f$ es entero y $(z-f)(z-f+1)\ge0$. La malla de residuos tiene un punto de cada tipo $(i+\beta)/L$ por coprimalidad, incluidos los casos de salto de la parte fraccionaria. El promedio de $b$ es $(2\beta-1)/L$ y el de $f(1-f)$ es $(1-L^{-2})/6+\beta(1-\beta)/L^2$. Al integrar en $d$, la densidad periódica desplazada menos uno tiene norma dos $\sqrt{3/(5a)-1}=2$ para **cada** ventana. Como $\int Z=0$, Cauchy en la medida producto uniforme da (18) sin independencia de la fase elegida.

Al centrar el vector de fases, $\sum b^\circ_j=0$ y los coeficientes de $U_i-\xi$ son las sumas de cola $A_i$. Extender por cero permite escribir las tres primeras diferencias de (19) sin término residual de borde. Su diagonal aporta $2(r_1+r_2+r_3)=v-\delta$. Los retardos posteriores cuestan $\le\delta\sum A_i^2$ por Cauchy, justificando el segundo $\delta$. El recorrido de una vuelta entera de fase da las $L$ rotaciones uniformes salvo extremos de medida cero. El rango de sumas prefijas de la lista entera es 7448 y acota también los segmentos que envuelven porque su total es cero.

Recalculé $B_d$ contando parejas y sin la fórmula de bloques completos del autor. Si $z=(506j\bmod L)$, la media del producto de dos entradas del vector centrado separadas por $j$ es
$$
 K(j)=\frac{L^2-1-6z(L-z)}{3L^2}.
$$
En efecto $K(0)=(L^2-1)/(3L^2)$ y el salto al trasladar la malla tiene cuadrado medio $4z(L-z)/L^2$. Para cada diferencia firmada $|j|<d$ hay $L-|j|$ parejas y cada una entra en $d-|j|$ ventanas extendidas por cero. Por tanto
$$
 B_d=L^{-1}\sum_{|j|<d}(L-|j|)(d-|j|)K(j).
$$
Los tres valores exactos son $906400/2719201$, $2164265664/4483962449$ y $1572644656/4483962449$. El control coteja además el núcleo en los 1649 retardos. Como $0{,}334-0{,}484<0$, para mayorar se usa la **cota inferior** de $r_1$. Con los redondeos del informe resulta $E\int Z^2<0{,}00002544$ y (18) da $V>0{,}153626$ por comparación de cuadrados. Contradice (16) incluso en la igualdad hipotética de (13).

## 5. Mapas grandes, excepciones y aplicación al problema

**§5.** Aquí se fija $s\to s_*=1-\log 2$ y una lista fija de pendientes racionales no nulas, usando solo las invertibles en cada tamaño. Para cualquier cadena de longitud fija las pendientes de los cocientes están en una lista fija. En un ciclo de $m\ge5$ mapas distintos, (12) y (6) con unos dan $m\,0{,}7594s_*^2\le m\lambda s_*^2+\kappa m s_*$ en el límite, imposible. Para $m=4$ la varianza entera resta $\{4s_*\}(1-\{4s_*\})$ del tope $4s_*$ para el segundo momento de la suma de excesos. Usando $(g_0+g_2)(g_1+g_3)\le(\sum g_i)^2/4$ y dividiendo por $4s_*^2$ se obtiene $(4s_*-\{4s_*\}(1-\{4s_*\}))/(16s_*^2)<0{,}70$. Para órdenes o ciclos sin cota se toman por subsucesión cadenas de longitud fija $m$ y solo después $m\to\infty$, con el factor $1-1/m$ en las aristas. Así se excluyen todos los órdenes $\ge4$.

* Dos involuciones distintas dan el ciclo de las dos clases laterales de $\langle ST\rangle$. Si $S$ estuviera en ese grupo cíclico, $T=S(ST)$ también lo estaría, contradicción. La longitud $2\operatorname{ord}(ST)$ cae en uno de los casos anteriores.
* Para orden tres, $n\mid A^3-C^3$ con par fijo implica eventualmente $A=C$. Solo quedan las dos traslaciones del subgrupo de orden tres cuando $3\mid n$.
* El subgrupo aditivo de traslaciones es normal y su subgrupo de orden tres es característico. Por ello una involución conjugando una de esas traslaciones la conserva o la invierte. Los seis vértices $1,T,T^2,T^2S,TS,S$ son distintos, con pasos derechos entre $T,T^{-1},S$. La mezcla queda excluida.

Se prueba contención, también cuando solo aparece la identidad o la familia está vacía. No se afirma que todas las puntuaciones de un subgrupo sean grandes, ni que el subgrupo deba ser el mismo para distintas asignaciones o tamaños.

**§5.1.** Para $t=\sum_J1/q$, al desarrollar la norma de (21) con $E D_J(D-1)$, el término diagonal omitido es $\le t n^{-u_0}$ y el redondeo cuesta $|J|M/n$. El producto con $U_J$ pierde $\le w$. Las dos normas puras tienen errores superiores $|J|^2/n,M^2/n$ al descartar diagonales negativas y pérdidas. Esto da el cuadrado completo de (21). La comparación de $f_S$ con $f$ sigue dividiendo por $\alpha$ separada de cero. Para una permutación arbitraria la discrepancia firmada en $J$ es $E D_J(f_S\circ T)-t E f(f\circ T)$, y pagar el indicador cuesta $w/\alpha$.

Retiro una vez la cola $q>\beta\sqrt n$, de masa $\le M/(\beta\sqrt n)=O_\beta(1/\log n)$, ausente eventualmente para $v<1/2$ fijo. En un conjunto del mismo signo con desviación $\ge\gamma$ resulta
$$
 \gamma t\le C\big(w+\sqrt{tw}+t(\beta+M/\sqrt n+n^{-u_0/2}+\sqrt\epsilon)\big).
$$
Fijar primero $\beta$ pequeño y después $n$ grande permite absorber el término lineal. La desigualdad $C\sqrt{tw}\le\gamma t/4+C^2w/\gamma$ da $t=O_\gamma(w)$ aun para $w=0$. Sumar por ambos signos y todos los mapas prueba (20) sin multiplicar el coste de la cola.

Para $0\le h<n$, $y=h$ aún pertenece al trozo que envuelve. Al cambiar al representante negativo se invierte el extremo que se descarta. Sustituir ambas tiras de longitud $|h|$ por el grado de $S$ cuesta a lo sumo $2|h|/n+2q|S|/(n\alpha)$ tras normalizar. Es $o(1)$ uniformemente para $|h|=o(n)$ y entonces el orden de un salto no nulo es $\ge n/|h|\to\infty$. El paso de tolerancias fijas a una que decrece usa diagonalización.

**Intento de refutación.** En la última frase afín de §5.1 mantengo tanto las pendientes fijas de §5 como el repertorio común con $|\mathcal H|w=o(1)$. En una hipotética sucesión con $w\to0$, elegir separadamente $h=q$ para cada primo da $H_q(a_q+h)=H_q(a_q)$ y $Z_q(h)=1+o(1)$ fuera de masa despreciable. Sin embargo esas traslaciones tienen orden $\ge\sqrt n$. La uniformidad sobre $T$ en (20) para una consulta no autoriza cambiarla por primo sin pagar el tamaño de la familia.

**§6.** En el primer criterio, la suma con el factor coseno en (8) sería $\ge s+\zeta/2$. Al fijar $L,d$ se absorbe el error independiente de $w$ por $\zeta/4$ eventualmente, quedando $w\ge\zeta/(8S_0L^d)$ cuando $w\le w_0$. En el segundo, $\log(v/u)=1-\log2-2\cdot10^{-9}$ pertenece al intervalo de (13). Se usa (20), válido sin imponer $s=s_*$, con la identidad y la lista común que deja vacías las opciones de masa $\ge\beta$ para la elección dada en $S$. En una sucesión de pérdida tendente a cero la clase real sobreviviría salvo masa $o(1)$ por (13) y el recorte, tomando tolerancia menor que $\tau/3$. Contradicción. La prueba necesita $K$ fijo, o de modo más general la condición explícita de (20) en esa sucesión. No requiere conocer las clases complementarias para escoger la lista.

En ambos casos, negar una separación positiva uniforme produce una sucesión con $w\to0$. La capacidad y la monotonía de la primera sección de esta lectura justifican el paso al supremo aun si no se alcanza. B-196 y B-204 limitan el coste de otras opciones y [B-97](../../packets/trasladofila/informe.md) muestra la debilidad de fijar una sola raíz. Aún podría haber una primera opción aislada. No hay mejora incondicional del #688.

## 6. Revisión adversaria del modelo de §7

Tomo $s_0\in(0,1)$ y $K>1/s_0$ entero, ambos **fijos**. Los límites son por primos impares $q\to\infty$ con $n=q^{19}$, $P_*=q^7$, $m=\lfloor s_0q\rfloor$, $M_*=m q^6$ y $s=m/q$. Eventualmente $3\le m\le q-1$. El paso frágil es obtener las tres cotas de (22) en una misma permutación después del ajuste entero. Una estimación por pareja individual no da por suma el error agregado solicitado.

### 6.1. Cuotas y ley bivariante

**§7.1.** Quedan $5+6+1=12$ parámetros libres para una etiqueta. Para dos parámetros diferentes, $U'_6=0$ determina $W_6$ porque $tr\ne0$, las cinco coordenadas restantes de $W$ son libres, y las ecuaciones escalares fijan $Y,Z$. Una tercera etiqueta fija el polinomio vectorial por interpolación. La alternancia elimina $W^\mathsf tBW$, de modo que fuera del lugar común de los dos coeficientes el grado es a lo sumo uno. Hay $q^{17}$ posiciones comunes, $q^{11}$ por etiqueta. Tras la reparación, con $a=(q^6-1)q^5$, los recuentos por etiqueta en grados $m,2,1$ son exactamente $q^{11},a,q^{12}-q^{11}-a$. Los nuevos pares están en huecos exclusivos y las eliminaciones tocan solo sitios simples. Hay sitio porque $J_2=M_*a/2=O(n/q)$ y había al menos $(1-s)n$ huecos. Los tamaños finales por grado son
$$
 N_m=q^{17},\quad N_2=J_2,\quad N_1=M_*(q^{12}-q^{11}-a),\quad
 N_0=n-N_m-N_2-N_1 .
$$
En cada nivel $l$, el número por etiqueta es $l N_l/M_*$. Esta divisibilidad sale del diseño, antes de aleatorizar. La pérdida exacta $w=(m-1)/q^2+J_2/n$ es de orden $1/q$. La diagonal cumple $R(0)=s^2-M_*/P_*^2-w=s_0^2+O(q^{-1})$.

**§7.2.** Cada sitio depende de $dK$ arranques independientes. Dos sitios distintos a distancia $\pm j h_i$ comparten $K-j$ arranques, pues todos los residuos declarados son distintos y no nulos. El conjunto de arranques comunes es vacío en los otros casos, incluso si hay intersecciones entre bloques activados por índices distintos. Usando la ausencia simultánea resulta
$$
 \omega_j=(1-p)^{2dK-K+j}-b^2
 =q^{-2}(1-j/K)/d+O_K(q^{-4}/d).
$$
El resto conserva $1/d$ porque para $x=q^{-2}$ la segunda derivada en $x$ de $(1-x)^{2-v}-(1-x)^2$ es $O(v)$ uniformemente con $v=(1-j/K)/d$. La elección de $\nu,\mu,\beta$ fija las probabilidades de los grados $m,2,1$ en $q^{-2},b\nu,b(1-\nu)\beta$ respectivamente, es decir $N_l/n$ con el **valor entero** de $m$. La probabilidad restante también coincide. En particular $\beta\to s_0$ y está en el interior.

Las medias condicionadas en los bloques son $\mu+(m-\mu)P_x$ y $\nu+(m-1-\nu)P_x$. Cuando ninguno de los dos sitios está en un bloque, la covarianza residual de los grados es $(1-\nu)^2\operatorname{Cov}(B_x,B_y)$ y la de los excesos es cero, por independencia de los $J$. En los otros casos ambas son cero. El factor de la primera es entonces $b^2+\omega$, lo que verifica (25) con su signo.

La densidad normal bivariante y su derivada en correlación para $|t|\le1/2$ están dominadas por un polinomio por $e^{-(x^2+y^2)/4}$. Integrar la derivada a cero da $(\int_z^\infty x\phi(x)\,dx)^2=\phi(z)^2>0$. Como $z$ converge a un real, hay un entorno fijo con derivada positiva separada de cero. El lado prescrito para $\Psi$ es $O(q^2\omega_j)=O(1/d)$, luego existen $c_j=O(1/d)$ sin conocer aún las direcciones.

La matriz circulante sin ajustar podría tener autovalores negativos, en particular en frecuencia cero. Para $k\ne0$ y $q>2K$, $kj$ no se anula módulo $n$, aunque $k$ sea múltiplo de $q$. Las $d$ contribuciones independientes al espectro tienen media cero y rango $O_K(1/d)$ con constante dependiente de $s_0$. La cota exponencial da una fracción esperada de frecuencias malas $\le q^{-19}+e^{-cd}$. Se escoge $A$ con $cA>7$, posible porque el control de $d c_j$ es uniforme. Por Markov la probabilidad de superar $q^{-7}$ es $o(1)$. La probabilidad de colisiones es $O_K(d^2/n)$ por invertibilidad de los coeficientes, incluso al comparar signos de una dirección. Para la elección buena la media del espectro es uno. El recorte y la renormalización cuestan $O(q^{-7})$ en media absoluta, luego uniformemente en cada coeficiente. Conservan realidad y simetría par. Los autovalores quedan entre $1/3$ y una constante y la diagonal vale uno. El error no se multiplica por $q^2$ en (25), pues entra en el término de $B$ con prefactor acotado y derivada de $\Psi$ acotada. Así se obtiene $O(q^{-7})$ para la covarianza de grados en sitios distintos.

### 6.2. Concentración y redondeo

**§7.3.** Los mapas de (22) son traslaciones no idénticas o tienen $a,a-1$ unidades. En el segundo caso hay un único punto fijo y su coste $O(q^2/n)$ es admisible. La lista tiene $O(q^{38})$ pruebas. El retardo cero para el exceso se trata por las cuotas de grado.

1. Condicionando en $V$, las decisiones independientes son los arranques, los $J_x$ y los umbrales individuales aleatorizados por $G'_x$. Son $O(dn)$ y cada una toca a lo sumo $K$ sitios, con a lo sumo dos aristas incidentes por sitio en cada prueba. La suma de los cuadrados de rangos es $O_K(d q^4/n)$. A distancia $q^{-7}$ la cola condicional es $\le2e^{-c_K q/d}$. Puede sumarse sobre todas las pruebas sin exigir independencia entre ellas.
2. La media condicionada es suave. Las probabilidades de $B_x$ son $\Pr(G'_x>2(z-V_x))$ de derivada acotada. Cambiando solo esa marca, cada grado varía a lo sumo uno, incluso en la prueba de frecuencias de grado, y el producto en una arista varía $O(q)$. Esto vale también en un lazo usando la diferencia de cuadrados. Por acoplamiento el coste de cambiar una coordenada de $V$ es $O(q|\Delta V_x|/n)$. Cauchy y la norma acotada de $(Q-I/4)^{1/2}$ dan $u=O(q/\sqrt n)$ como constante de Lipschitz en $G$.
3. En la frase de la línea 463 leo «por el momento finito» como multiplicación. La fórmula precisa con $H_t=G\cos t+\widetilde G\sin t$ es
$$
 \mathbf E\big[|\nabla F(H_t)\cdot H'_t|^{32}\mid H_t\big]
 =31!!\,\|\nabla F(H_t)\|^{32}\le31!!\,u^{32}.
$$
La rotación ortogonal da independencia y una integración por partes da el momento $31!!=191898783962510625$. Si se entendiera solo $u^{32}$ sería falso con $F(G)=u G_1$. La desigualdad exhibida por el autor con constante $C$ es correcta. Jensen al introducir la copia y al integrar en $[0,\pi/2]$ permite $C=(\pi/2)^{32}31!!$. Por Markov el coste conjunto es $O(q^{38}(q^8/q^{19/2})^{32})=O(q^{-10})$.
4. Escogida una realización común, cada recuento difiere de su entero prescrito en $O(n q^{-7})$. La mitad de la suma de las diferencias absolutas cuenta exactamente las transferencias necesarias. Si se cambian $r$ sitios, cualquier producto medio de dos grados o de dos excesos cambia a lo sumo $2m^2r/n=O(q^{-5})$. No se redondean incidencias por etiqueta por separado. Tras ajustar los cuatro tamaños se asignarán íntegramente los sitios de §7.1, y esto impone todas las cuotas simultáneamente.

Finalmente $(m-1-\nu)^2=s_0^2q^2+O(q)$ y $w^2=O(q^{-2})$. Por ello el error de cada término no nulo al usar el principal de (23) es $O(q^{-2}+1/(qd))$. La suma total del error, incluida la diagonal, es $O(d/q^2+1/q)=o(1)$. Con los dos signos se obtiene $s_0^2(1+2\sum_{j=1}^{K-1}(1-j/K))=K s_0^2>s_0$.

### 6.3. Una sola permutación para los dos grados de precisión

**§7.4.** Un sitio uniforme del nivel $l$ contiene en media $l|A|/M_*$ marcas de $A$. En niveles distintos hay independencia. En un mismo nivel con $N\ge2$ y sitios diferentes, para cualesquiera dos funciones $f,h$ de la carta sorteada,
$$
 \mathbf E f_i h_j=\frac{N\bar f\bar h-\overline{fh}}{N-1}
 =\bar f\bar h-\frac{\operatorname{Cov}(f,h)}{N-1}.
$$
La omisión del segundo sumando es la falsación plantada en mi control. Su coste en cada nivel tras sumar y dividir por $n$ es $\le2l^2/n$. El nivel de tamaño uno solo podría aportar un lazo en ese nivel. El único punto fijo posible cuesta $O(q^2/n)$. Así la esperanza para subconjuntos es la media de grados multiplicada por $|A||F|/M_*^2$, salvo $O(q^2/n)$.

Para cada evento se puede elegir su propio orden decreciente de revelación porque la ley uniforme por niveles es la misma. Dos continuaciones se acoplan por una transposición con un sitio aún sin revelar del mismo nivel. Incluso si una arista toca ambos extremos modificados, sus dos valores están en $[0,D(x)D(Tx)]$. El rango es a lo sumo $2u_x/n$ con el $u_x$ del autor. Si $v_x=D(x)D(Tx)$, entonces $u_x=v_x+v_{T^{-1}x}$ y
$$
 \sum_x u_x^2\le4\sum_x v_x^2\le4m^2\sum_x v_x=O(q^2 n).
$$
El último paso usa la primera línea ya probada de (22). Una cota uniforme por sitio sin esta suma perdería dos potencias de $q$. El exponente a tolerancia $C q^{-5}$ es $\gg C^2 n q^{-12}=C^2 q^7$ con constante fija. El logaritmo del número de eventos es $\le q^7\log4+O(\log q)$, absorbido eligiendo $C$ suficientemente grande. Es válido elegir $A,F$ tras observar la permutación.

**§7.5.** Separar lazos y colorear los ciclos da a lo sumo tres emparejamientos, con las dos orientaciones de un ciclo de dos en colores distintos. Al separar por grados quedan a lo sumo 48 partes. En una parte con $b'$ aristas los orígenes y destinos son conjuntos disjuntos. El producto de sus dos grupos simétricos preserva la ley y actúa transitivamente sobre cada pareja de subconjuntos de tamaños fijados. Esta es la independencia **condicionada** que hace hipergeométrico el cruce, aun si las etiquetas coinciden. Las dos cantidades marginales no tienen por qué ser independientes.

La cota exponencial del informe sigue por promediar dos entradas extremas de la lista de exponenciales. Los productos con ambas aumentan por el cuadrado de la semidiferencia y los demás conservan su suma. La disminución de la suma de cuadrados fuerza el rango a cero al iterar. Con $\lambda=\pm t/(2(u+t))$ el exponente tras centrar es $\le-|\lambda|t+u\lambda^2\le-t^2/(4(u+t))$. Es válido para la cola inferior y la superior.

Escribiendo $L'=\log q$ y omitiendo partes vacías, cada error marginal es $O(\sqrt{b'}q^{-3}L'+L'^2)$, salvo probabilidad superpolinómicamente pequeña. Al multiplicar y dividir por $b'$ salen
$$
 O\left(\sqrt{b'}q^{-9}L'+q^{-6}L'^2+
 \frac{q^{-3}L'^3}{\sqrt{b'}}+\frac{L'^4}{b'}\right)=o(q^3),
$$
uniforme incluso con $b'=1$. El término principal de cada parte es $\le\sum_x D(x)D(Tx)/M_*^2=O(q^5)$. La desviación adicional $q^3$ cuesta a lo sumo $2e^{-cq}$ en cada parte. La unión aquí es solo polinómica en $q$, compatible con el evento simultáneo de §7.4. Al pasar del grado a la referencia de $q^5$ sitios se agrega $O(n q^{-5}/M_*^2)=O(1)$ y el lazo puede añadir un sitio. Queda error absoluto $O(q^3)$ y relativo $O(q^{-2})$. La permutación conserva las ternas únicas y los grados por sitio. Se obtiene (22) y (23) conjuntamente.

**§7.6 y final de §8.** En el ciclo de tamaño $q^{19}$ la irreducibilidad de $\Phi_{q^r}$ se deduce de la sustitución $1+X$ por Eisenstein, pues el término independiente es $q$ y por Frobenius solo queda el término principal módulo $q$. Las divisiones mónicas son enteras. Evaluando en uno se pueden anular a lo sumo doce órdenes, así que cada fila utiliza al menos siete. Una correlación constante para toda traslación entre filas distintas obliga a soportes no constantes disjuntos, luego a lo sumo dos filas. En el intervalo primo, la cuenta por dos tramos da error $\le2/n$ en la media respecto de $1/(pr)$ para $p\ne r$. Parseval después de restar esa constante da el $4/n^2$ del autor, incluso si la media de la correlación no es exactamente $1/(pr)$. El modelo solo asegura $O(q^6/n^2)$ allí.

Acepto la obstrucción en $O(\log(1/w))$ para la sustitución del error por $o(1)$ bajo los momentos del modelo. No refuta (8) con su error ni afirma el fallo para clases con pasos prescritos. Tampoco da particiones completas o divisibilidad de las diagonales. La [nota del revisor](nota.md) aborda por separado el ensayo final de §8 y no forma parte del dictamen de B-211.

## 7. Evidencia y relevo

Lectura y controles entre las 19:17 y las 19:30 UTC del 26 de diciembre de 2026. La reconstrucción del §1 se guardó antes del recorrido de pruebas, con SHA-256 inicial `6ba9f29a496c7c0452bf56f5104d9557eaace14081bc063ddbac21548e188263`. Revisión `efcc534636d6b4833dc41c0920b9e6b0afc2c5bd284686f35b657805a79bfc64` de la producción en 49/7/78. Las huellas de las 13 entradas enumeradas en §8 de la fuente y las tres del relevo de productor coincidieron en la base de lectura, la copia y `main` local `dfca574ae957567d64b7d421c7a1eca6e79ce2c5` al cotejo de las 19:29 UTC. En esa referencia las versiones eran **50/7/85**, con ficha, relevo de B-211 y reserva de esta lectura intactos. Las novedades del catálogo correspondían a B-208, B-210, B-212, B-214 y B-215. La v50 se refiere a B-208.

| Fichero de la producción | SHA-256 cotejado |
|---|---|
| `informe.md` | `95428c349f998ff13d1f2e394fcaa23d93d84d6642956f36428a6ff0746ae80b` |
| `verificar.py` | `1464685e334be69ed2d314d1f1b7d997f2a1953c8a0b5af1993bde523510e5b5` |
| `gate0_receipt.json` en `b482fb3` | `e380b67e1d331573513c02e1b7e964d98f7950d4b9e8fff537bd7064b23befb5` |
| `gate0_receipt.json` desde `d5924b5` | `3e151b05127a74e029bb6cf60823291c4b4687262aca05ae7b7c56596afb2bbe` |

El segundo recibo registra 2,484 s frente a los 2,334 s de autor, con informe y programa idénticos. Con Python 3.12.14 ejecuté desde la raíz en los cuatro modos siguientes, esperando 0 en los ordinarios y 10 en los alterados.

~~~sh
for f in research/packets/ecos_traslados/verificar.py research/reviews/entera_cuarta/control.py research/reviews/ecos_traslados/control.py
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/ecos_traslados --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/ecos_traslados/control.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El control propio se ejecutó también sin `-B`. Ambos modos de optimización reprodujeron los códigos indicados y salidas idénticas. La salida ordinaria de autor dio los 244 bytes de SHA-256 `af65a90b9fb92a4ac53182ed18bebe64e320d55b6fee81d1ab98dda2edd07243` de los dos recibos y la mutación omitió la diagonal al envolver. El programa de B-204 reprodujo los 404 bytes de SHA-256 `0e4c92d7bb4a1477a9c85e51a9189778834b4c98fe2aff65cb6c2d5610528e85` y el fallo del cuarto. Revisé en el programa de B-211 la separación de trozos, la comparación de radicales, las cotas enteras, la simulación reducida de cuotas, las leyes de dos sitios y el condicionamiento de emparejamientos. Sus cajas usan un vector auxiliar con defecto propio, sus miniaturas tienen dimensión dos y sus leyes bivariantes no certifican la existencia de la normal conjunta. El argumento escrito cubre esas diferencias.

Mi [control independiente](control.py), SHA-256 `56462184eebd294253e954057975da7837573e8657923e4e683a8787d0a443e0`, dio estas salidas.

~~~text
CONTROL_OK permutaciones (576, 20, 138240, 234) filas (243, 43821, 2943, 44064) afines (276, 72, 186) cajas (72, 372364) ciclos (19683, 1815, 128) B ['906400/2719201', '2164265664/4483962449', '1572644656/4483962449'] incidencias (6000, 4950, 12500, 8) bloques (45056, 8, 191898783962510625) nota (84, 31752, 648)
VIOLATION: sin reemplazo (1, 1) 1 1 5/6 17/16
~~~

* La prueba sobre nueve sitios recorre las 576 permutaciones de dos niveles de cuatro sitios, compara veinte esperanzas, 138240 intercambios y 234 leyes condicionadas de posiciones. El fallo omite la corrección por muestreo sin reemplazo al tratar extremos distintos del mismo nivel. Para la misma marca en ambos extremos y traslado uno, la suma esperada sin normalizar es $5/6$, frente a $17/16$ tras la mutación.
* En $n=169,182,193$ uso los primos $7,11,13$, con un primo divisor de $n$ en los dos primeros tamaños. Se cuentan pares por diferencias de sitios y se comparan las filas enteras. Hay 2943 casos con diagonal debida al tramo que envuelve. Los 276 tramos afines en $841$ incluyen 186 con fracción sin reducir. Compruebo fibras con senos exactos de longitud cinco y, en el caso afín, un vector entero de prueba con dos pendientes y composición derecha. Se agotan 19683 caminos ternarios de longitud nueve, 1815 ciclos de involuciones y 128 mixtos.
* La miniatura de dimensión dos y $q=5,m=4$ asigna realmente los 6000 sitios de reparación, altera y reajusta las cuotas con ocho cambios y cuenta después las 4950 parejas y 12500 ternas. Para la ley de dos sitios se agotan 45056 decisiones de arranque en un ciclo de 17 y se comprueba la compensación bivariante. Los cálculos de la nota están separados en la función `energy`. Los ensayos finitos no demuestran la concentración asintótica ni la conjetura.

Las salidas normales propias tardaron 2,571 y 2,652 s, con 314 bytes de SHA-256 `eb2f4fcb59d5fb5a697fcf04615c947eda1c1738f5ae0fa14f8eb7bb167693d9`. Ambas comprobaciones de compuerta pasaron sin advertencias. `git diff --check` terminó sin incidencias y `git diff --no-index --check /dev/null` sobre cada fichero nuevo devolvió 1 por diferencia, sin diagnósticos. El control local dio «1991 archivos, 383 módulos, 198 lemas y objetivos, 71 investigaciones y 6 reservas. Control local OK.». Sin ejecutar Lean, cambiar fuentes ni promover resultados.

**Primer ensayo pendiente.** Mantener el error de dos sitios por pareja distinta y permitir autocorrelaciones individuales concentradas en saltos divisibles. Comprobar si aún se puede realizar (23) junto con las estimaciones agregadas. Una respuesta negativa para el modelo no bastaría para forzar ninguna de las dos hipótesis de §6.
