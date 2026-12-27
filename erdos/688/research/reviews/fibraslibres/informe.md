# B-146 · Revisión independiente de la uniformidad por filas

**Dictamen del 26 de diciembre de 2026.** Sin objeción a (2), (3), (9)–(14) en sus rangos cuantitativos, bajo las entradas de Teräväinen que detallo abajo. Al citar §5 conviene conservar la cota de complejidad de la prueba, y al citar el último corolario de §6, la hipótesis de franjas completas de anchura fija. Doy contraejemplos a las lecturas sin esas condiciones. La desigualdad (14) deja pendiente controlar la masa de incidencias que no captan las pruebas.

Revisor independiente de Codex, `auditor_filas`, sin participación en la producción de [B-146](../../packets/medidafilas/informe.md). Autoría del argumento revisado según la fuente del catálogo, Codex-Orca, `medidafilas`. Revisión matemática escrita y controles de aritmética exacta. Sin ejecución de Lean ni cambio del estado del problema.

## 1. Fuentes, pregunta y criterio

* Rama `r18/auditor_filas`. Base científica `402c26240f00741cc062f1c740d52a3a3eea802c`. Al comenzar, `HEAD` y `main` en `d18268012ea406f0693b09b7c18c872ef4250a16`, sin cambios locales ni remotos configurados. La diferencia desde la base afecta solo al catálogo. Versiones de estado, prioridad y catálogo `1/1/1`. Reserva `B-146:reviewer`, clave `36b3f26dd0087173c1242f052cb97178b08e72942d97c632f599c1fcd95ef387`.
* Paquete congelado `/workspace/Erdos688/.jobs/revision_fibraslibres`. SHA-256 de `SHA256SUMS`, `df5a9b2f8008489d1026d8ed782a3a97ab2c95c9d4c6374c360601372413b69e`. Leí el informe, el control, el recibo, el enunciado y los documentos del manifiesto. El mapa, las búsquedas históricas y el registro de Lean solo aportan contexto.
* El informe congelado tiene huella `954a5f030cc1ddadc65b22fe372de22c84e8236b9009f501cea123c8abfdcce9`. Cotejé con `diff -u` la [fuente del catálogo](../../packets/medidafilas/informe.md), huella `fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d`. Solo se suprimió la línea de autoría y situación de la prueba. Las líneas que cito para B-146 corresponden al congelado.
* Revisé la [prueba de B-140](../../packets/franjadiv/informe.md), su [alcance](../../packets/franjadiv/alcance.md) y el [dictamen anterior](../tipouno/informe.md). Las dos primeras huellas, `e266b950d97f4e908cd6dffb27d81531b8115b9c032b5d1b6a14e6536a8e7a4a` y `b850b273c4ef4a5660e9fb3ec1c3a84aaa5e41f9ea84c30dd060e357681665a4`, coinciden con las copias congeladas. B-140 trata las clases cero y supone acotada la suma de divisores. Aquí cambian los orígenes, la norma del peso y la escala de pérdidas.
* T designa a J. Teräväinen, *Quantitative Gowers uniformity of the primes in intervals of length* $X^{5/8+\varepsilon}$, arXiv:2610.03707v2 del 22 de octubre de 2026. En `/workspace/scratch/round3/global`, `uniform.txt` tiene huella `8b771a714e4273c1de08f1092af80eaca4f04bf2a93ff94134f8b481cf0428f7` y `uniform.pdf`, `1c5dfa2ddaf2ac8713a5a5c8519b1b495268d46990fb10cb0ecdb126f61cf63d`. Lectura parcial de T, con lectura completa de las entradas empleadas en las líneas 50–65, 264–730 y 2799–2910. También contrasté 732–917, 2732–2746 y la bibliografía. En las imágenes de las páginas 9–13 y 48–49 comprobé en particular los valores absolutos, exponentes y la red conjugada.

**Pregunta sometida a prueba.** Para $I=[1,N]\cap\mathbb Z$, $0<\delta<1/2$ fija, módulos distintos $2\le d\le N^{1-\delta}$ con cada divisor primo $>N^\delta$, clases arbitrarias $r_d$ y coeficientes complejos $|c_d|\le1$, se considera
$$
w(x)=\sum_d c_d(1_{x\equiv r_d\bmod d}-1/d).
$$
Dados los enteros $r\ge1$, $D\ge2$, y los reales $M\ge2$, $0<\lambda\le1/2$, el ensayo es excluir $|\mathbb E_I w\Psi|\ge\lambda$ para toda nilsecuencia polinómica de grado y paso $\le r$, dimensión $\le D$, complejidad y norma Lipschitz $\le M$, $|F|\le1$, $\Psi(x)=F(g(x)\Gamma)$. Solo $r,\delta$ han de permanecer fijos. Para alguna constante $C_r$ y $N$ suficientemente grande en función de $r,\delta$, la condición que debe bastar es
$$
(M\lambda^{-1}\log(2N))^{(D+2)^{C_r}}\le N^{\delta/100}.\tag{1}
$$
Para intentar refutarlo busqué pérdidas al depender los orígenes de $d$, una posible necesidad de cota puntual del peso y una multiplicación indebida del error por el número de filas. El criterio de cierre es determinar qué implican (2), (3) y (12)–(14) sobre las asignaciones de una clase por primo.

## 2. Entradas externas y escala de pérdidas

La prueba descansa en las convenciones de T 274–318, 354–428 y 583–587. En particular la métrica de grupo es invariante a derecha. Los caracteres son homomorfismos reales enteros en la red respectiva. El paso $\ell$ procede de la serie central inferior, y el grado viene de la filtración. En $C^\infty(J)$ se miden las diferencias en todos los puntos de $J$, con distancia a enteros y factor $|J|^j$ en orden $j$.

1. **Reducción vertical, T 3.10, líneas 494–577.** El enunciado exige $|f|\le1$. Para la extensión a $\mathbb E_I|f|\le1$ rehice la prueba con $k=r+1$. Si la media vertical del test conserva correlación $\ge\rho/2$, el cociente reduce el paso y sus cotas geométricas no dependen de $f$. En otro caso la mitad de la diferencia conserva $\ge\rho/4$. La expansión vertical en T 536–548 tiene error en supremo $\le\rho/100$. Su contribución al promedio es $\le(\rho/100)\mathbb E_I|f|$. Queda una suma de módulos de correlaciones $\ge\rho/5$. Al dividir cada componente $F_\xi$ por $b_\xi=\max(1,\|F_\xi\|_\infty)$, alguna conserva $\ge\rho/(5\sum b_\xi)$. Tanto el número de componentes como la suma de sus supremos están controlados. El cociente por $\ker\xi$ de T 563–577 depende de la frecuencia, la geometría y la función elegida. Deja una última capa central de dimensión uno y frecuencia no nula. Las pérdidas son $\le(M'/\rho)^{(D+2)^{O_r(1)}}$ con $M'$ una cota común de entrada.
2. **Lista horizontal, T 3.13, líneas 671–730.** Se usa específicamente la conclusión de 700–719 anterior a la factorización, que T atribuye al teorema 4 de Leng [7]. Para $t=1$, $d=r$, $0<\tau<1/10$, frecuencia $\le M'/\tau$ y media de módulo $\ge\tau$, cuando $L>(M'/\tau)^{D^{O_r(1)}}$ hay una lista independiente de 1 a $D$ caracteres de altura y norma de composición acotadas por la misma expresión. La frecuencia se anula en los conmutadores de longitud $\ell$ del núcleo común. Su inyectividad real sobre la última capa unidimensional reduce el paso del núcleo.
3. **Factorización, T 3.12, líneas 588–666.** Para la lista global con cotas $Q\ge2$ sobre $I$ se obtiene $g=\epsilon h\gamma$ con $h$ polinómico en el núcleo conexo racional $L_0$, filtración inducida, $\epsilon$ suave y $\gamma$ racional y periódica módulo $\Gamma$. Complejidad, racionalidad, parámetros de suavidad y período se acotan por $R=(M'Q)^{D^{O_r(1)}}$. T 3.8 cubre el período unidimensional.
4. **Restricción, T 2843–2902.** Con $u=\epsilon(x_0)$ y $v=\gamma(x_0)$, el test $F(uhv\Gamma)$ está bien definido para la red $L_0\cap v\Gamma v^{-1}$. Reemplazar $v$ por $v\gamma_0$, $\gamma_0\in\Gamma$, conserva esa red y la función. T reduce así las coordenadas del representante, transporta la base adaptada de (7.13), y usa la traslación izquierda por $uv$ y la comparación de métricas para la cota Lipschitz. Aquí $v^{-1}L_0v=L_0$ por ser núcleo de homomorfismos y cada $G_i$ es normal. El grado y la dimensión no aumentan. La potencia de pérdida es $(D+2)^{O_r(1)}$.
5. **Inversión, T 3.9, líneas 465–488.** Solo interviene después de pasar al indicador centrado acotado. No se aplica a $w$.

Tomo estas entradas tal como T las justifica, incluidos los resultados citados allí de Leng [7] y Leng–Sah–Sawhney [8]. No cotejé los originales [7], [8] ni sus demostraciones. No se usa la proposición aritmética 4.3 de T, que presupone una convolución y un intervalo corto con $H\le X$.

**Contabilidad uniforme.** Escribo $H=M\lambda^{-1}\log(2N)$, $Z_a=H^{(D+2)^a}$. Un producto de hasta $(D+2)^b$ cantidades $\le Z_a$ elevado a $(D+2)^b$ cuesta a lo sumo $Z_{a+2b}$. Factores constantes según $r$ se absorben aumentando el índice. Las estimaciones simultáneas para la lista de caracteres usan el máximo, sin recorrer $D$ veces una transformación del exponente. Hay un número de etapas acotado en función de $r$. Eligiendo $C_r$ por encima de todos los índices finales, cada nueva cota $Z$ y cada producto que haya que comparar con una potencia de $N$ quedan $\le N^{\delta/100}$. Este razonamiento da existencia de $C_r$, sin valor numérico extraído de T.

## 3. Descenso y reconstrucción del paso con orígenes libres

**Conservación del paso de la progresión.** Para toda progresión $P\subset I$ de paso $q\le N^\delta$, la coprimalidad da un error de recuento menor que uno por módulo. Por tanto
$$
\left|\sum_P w\right|\le N^{1-\delta},\qquad
\sum_I |w|\le 2N\sum_d 1/d+\#\mathcal D\le 4N\log(2N).
$$
Un fallo de (2) da (5), con $P=I$ y paso $q=1$. Se preservan $q\le Z$, correlación en suma $\ge N/Z$ y cotas de los datos $\le Z$. La reducción vertical usa $f=w1_P/(4\log(2N))$ sobre **todo** $I$, con $\rho^{-1}\le Z$ ampliado. Al desnormalizar se recupera (5) en la misma $P$. La longitud de $P$ no se deduce de una cota puntual de $w$. Al llegar al grupo trivial, (5) contradice el recuento anterior.

**Filas extraídas.** La parte constante de $w$ se trata como índice 1, con coeficiente $\le 2\log(2N)$ en módulo. Tras la desigualdad triangular y $O(\log N)$ bloques, en algún $(U,2U]$ la suma de módulos de sumas sin peso es $\ge N/Z$. Con $Y=N/U$, hay $\le2U$ sumas de a lo sumo $Y+1$ términos. Quitar las de módulo $<Y/(4Z)$ pierde como máximo la mitad. Quedan $\ge U/(4Z)$ índices con $L_d\ge Y/(4Z)$ puntos y media de módulo $\ge1/(8Z)$. Por coprimalidad sus puntos tienen forma $A_d+dqm$ con $m\in[L_d]$, $A_d\in\mathbb Z$ y $q$ común. Se cumple $Y\ge N^\delta$. O bien $2U>N^\delta$ o bien el único índice es $1$ y $Y=2N$.

**Lema escalar, líneas 66–73.** Para longitud de referencia $L\ge N^\delta/Z$ y densidad $1/K$, $K\le Z$, hay finalmente $L/K\gg1$ y $L/K^2\to\infty$. Si $\|h\alpha\|\le E$ para $\ge L/K$ enteros $h\in[1,L]$, $E\le ZN^{-\delta/2}$, dos consecutivos dan $b\le2K$ y $\beta=\|b\alpha\|\le2E$. Si $\beta>0$, al levantar en cada clase módulo $b$ el número de visitas está acotado en total por
$$
(2b+L\beta)(1+2E/\beta).
$$
Los términos $2b+L\beta+2LE$ son $o(L/K)$. Así $\beta\ll K^2 E/L$. Si $\beta=0$ ya sirve. Para polinomios lineales basta restar la primera solución a las demás, o aplicar la suma geométrica en el caso exponencial.

En grado $j>1$, los pares con diferencia positiva aportan $\ge L^2/(4K^2)$ para $N$ grande. En el caso exponencial se obtiene la misma cota para la suma de módulos de las correlaciones de diferencias, pues la diagonal al cuadrar es $\le L$. Al menos $L/(8K^2)$ diferencias aportan $\ge L/(8K^2)$ cada una. Se conserva $L$ como referencia en la inducción sobre las intersecciones de intervalos. Los errores $2^r E$ siguen admitidos por el cálculo lineal. Fijado el multiplicador $b_0$ por palomar, para $\ge L/Z$ valores de $h$ queda
$$
\|h b_0 j\theta\|\le Z E_*/L^{j-1},
\qquad E_*=E\ \text{o}\ 1.
$$
Incluso para $E_*=1$ el nuevo error es $\le ZN^{-\delta}$ ampliando $Z$. El caso lineal añade el factor $1/L$ que faltaba. Las pérdidas por grado son polinómicas en las cotas previas. Esto justifica ambas reglas, incluida la pequeña ampliación de la tolerancia al tomar diferencias.

**Del control local al global, líneas 77–93.** Para $\ell\ge2$ y frecuencia no nula, las composiciones afines de $g$ son polinómicas y $L_d\ge N^\delta/Z$ supera la excepción corta de T 3.13. Se amplía $M'$ para cubrir la frecuencia y se toma $\tau\le1/20$ menor que la cota común de las medias. Cada coordenada dual horizontal es entera porque $\exp(X_i)\in\Gamma$. En una misma base hay a lo sumo $(2\lfloor Q\rfloor+2)^{D^2+D}\le Z$ listas ordenadas de altura $\le Q$. La elegida por palomar conserva $\ge U/Z$ índices. Para cada carácter $\eta$ de esa lista, $p=\eta\circ g$ es un polinomio real $\sum_{i=0}^r\theta_i x^i$ por anulación de las diferencias de orden $r+1$.

Reconstruí la eliminación sin expandir en el origen. Pongo $h=dq$, $x=A_d+h$ y $\Delta_h p(x)=p(x+h)-p(x)$. Para $1\le j\le r$ se tiene $[x,x+jh]\subset[1,N]$ porque $L_d>r$. Integrando $j$ veces la derivada,
$$
\Delta_h^j x^i=
\int_{[0,h]^j}\frac{i!}{(i-j)!}(x+t_1+\cdots+t_j)^{i-j}\,d\mathbf t
\quad(i\ge j).
$$
Los grados inferiores a $j$ desaparecen y en grado $j$ resulta $j!h^j$. Para un multiplicador entero positivo $B$ común a los módulos $d$ retenidos, las diferencias de monomios con coeficientes enteros son enteras. Restando los enteros más cercanos a $B\theta_i$ solo para $i>j$, obtengo la cota explícita
$$
\|B j!h^j\theta_j\|
\le B Q/L_d^j+
h^j\sum_{i>j}\frac{i!}{(i-j)!}N^{i-j}\|B\theta_i\|.
$$
El primer término usa la diferencia en $m=1$ del control local. Si $B\le Z$ y $N^i\|B\theta_i\|\le Z$ para $i>j$, el lado derecho es $\le Z'/Y^j$ por $h\le2Uq$. Este argumento incluye orígenes negativos y no divide $A_d$ por $d$.

Se empieza con $j=r$, $B=1$. En cada etapa la primera regla escalar se aplica en $d$ con referencia $2U$ y tolerancia $Z'/Y^j\le N^{-\delta/2}$. Deja
$$
\|b B j! q^j\theta_j\|\le Z''/(UY)^j= Z''/N^j
$$
con $1\le b\le Z''$. Para el índice único $d=1$ basta la cota anterior con $Y=2N$ y $b=1$. Reemplazar $B$ por $b B j! q^j$ multiplica los errores ya obtenidos por a lo sumo $b j! q^j$. Al bajar hasta $j=1$ queda un $B_\eta$ por carácter. Las diferencias de orden $i$ de $x^j$ en $I$ cuestan $O_r(N^{j-i})$ si $j\ge i$, incluso al extremo derecho. Así $\|B_\eta\eta\circ g\|_{C^\infty(I)}\le Z$, con orden cero trivial. Los núcleos **reales**, la independencia y la caída de paso se conservan.

**Retorno al peso completo, líneas 97–99.** Tras T 3.12 sobre $I$ se corta $P$ por intervalos de longitud $\lfloor N/(100B_0^5)\rfloor$ salvo el último y por clases del período $t\le R$ de $\gamma\Gamma$, con $B_0$ como en el informe. Hay $O(B_0^6)$ piezas de paso $\operatorname{mcm}(q,t)\le qR$, también admisible para un punto aislado. Por invariancia a derecha y suavidad, el error puntual al fijar $\epsilon(x_0),\gamma(x_0)$ es $\le M'R/(100B_0^5)\le1/(100B_0^3)$. Como $4\log(2N)\le B_0$, **la suma de errores sobre todas las piezas** es $\le N/(100B_0^2)$, frente a una correlación $\ge N/B_0$. Una pieza retiene $\gg N/B_0^7$. La restricción geométrica de §2 restablece (5) con paso de grupo menor.

En el círculo la relación vertical da $F(\Gamma)e(p(x))$, $0<|F(\Gamma)|\le1$. Con grado $j>0$, el coeficiente local superior es $\theta_j(dq)^j$. La segunda regla escalar da un multiplicador $b_d\le Z$ y error $Z/L_d^j\le Z'/Y^j$. Fijando $b_d$ por palomar y usando la primera regla en $d$, o directamente para $d=1$, se obtiene $\theta_j=a/b+\sigma$, $b\le Z$, $|\sigma|\le Z/N^j$. La parte racional es constante en cada clase módulo $b$ y la variación de $e(\sigma x^j)$ en $I$ es $\le2\pi|\sigma|N^j$. La sumación por partes deja un prefijo en una clase con correlación $\ge N/Z$ ampliado, paso $\le qb$ y grado menor. A lo sumo $r$ descensos del grupo y $r$ del grado conducen a (4). Esto cierra (2).

**Dualidad.** Para cada $d$ se elige una clase que maximiza el módulo del error $z_d$ de (3) y $c_d=\overline{z_d}/|z_d|$ si $z_d\ne0$, cero en otro caso. La correlación vale la suma de máximos. La implicación inversa es triangular. Si se quiere desigualdad estricta incluso para el supremo en la prueba, basta aumentar $C_r$ una unidad y usar $\lambda/2$. La prueba es común a los módulos. Permitir $e(x/p)$ por separado para cada primo da una suma de discrepancias $\ge\sum 1/p-O(\#\mathcal A/N)$ sobre una franja completa, con límite positivo.

## 4. Indicadores, intersecciones y alcance de la uniformidad

Para una subfamilia de los primos $N^u<p\le N^v$, $0<u<v<1$ fijos, uso $D_A$ para el número de aciertos, $U_A=1_{D_A>0}$, $s_A=\sum_{p\in\mathcal A}1/p$ y $\omega_A=\mathbb E_I(D_A-U_A)$. Tomando $\delta<\min(u,1-v)$, (2) controla $D_A-s_A$. El recuento en $I$ da $|\mathbb E_I D_A-s_A|\le\#\mathcal A/N$. Sustraer $D_A-U_A$ y centrar cuesta $\le2\omega_A+\#\mathcal A/N$, como en (9).

Para (10) y (11) se usa T 3.9 sobre $U_A-\mathbb E_I U_A$, de módulo $\le1$, con la norma por extensión nula de T 50–65. Si $\omega_A=o(1)$, sea $S=\log(1/(\omega_A+N^{-1}))\to\infty$, $S\le\log N$, y $t=\exp(-S^\beta)$. Una norma $U^k\ge t$, $k\ge2$ fijo, da correlación $\ge\rho$, con $D,\log M,\log\rho^{-1}\le(\log(2/t))^{A_k}$. Para $\lambda=\rho/4$, el logaritmo del lado izquierdo de (1) es
$$
\ll_k(1+S^\beta)^{A_k(C_{k-1}+1)}(1+\log\log(2N)).
$$
Eligiendo $\beta A_k(C_{k-1}+1)<1/2$ resulta $o(\log N)$ y $\rho^{-1}=\exp(o(S))$. También $2\omega_A+\#\mathcal A/N\ll e^{-S}+N^{v-1}=o(\rho)$. Esto contradice (9). Para el peso sin acotar, con $c_p=1$ y todas las clases por 1, los primeros $k-1$ incrementos nulos en la expresión por cuadrados aportan al menos $|w(1)|^{2^k}$. Para una franja completa $|w(1)|\gg N^v/\log N$. Al dividir por a lo sumo $N(2N)^k$ cubos se comprueba la divergencia indicada cuando $v>(k+1)/2^k$.

**Intersecciones.** Para dos franjas disjuntas con $v_A+v_B<1$ y extremos inferiores positivos, los $pq$ son distintos. Se toma $\delta<\min(u_A,u_B,1-v_A-v_B,1/2)$ y (3) da (12), con clases incluso independientes por par. Identificar la suma de indicadores con $D_AD_B$ requiere volver a las mismas clases de cada primo en todos sus pares. Si se solapan las listas de primos, las dos orientaciones fuera de la diagonal se controlan por separado y la diagonal corresponde a aciertos simples. El error de contar $|X_{pq}|$ frente a $N/(pq)$ es menor que uno. Las identidades conservan las sumas exactas $s_A,s_B$. Mertens para primos solo suministra límites o cotas uniformes y el teorema de los primos, los tamaños de las franjas.

La medida de ternas tiene masa normalizada $s_As_B+O(N^{v_A+v_B-1})$. Elegir el par uniformemente y después el punto cuesta un factor $\le N^{v_A+v_B}/(\#\mathcal A\#\mathcal B)=O((\log N)^2)$ sobre el error ponderado por $1/(pq)$ en franjas completas. El argumento se conserva para celdas diádicas completas dentro de los márgenes fijados usando sus máximos propios. Para el soporte $S_{AB}$ de puntos distintos siempre se tiene $|S_{AB}|\le W$, donde $W=\sum_I(D_A+D_B-1)_+$. Si $W=o(N)$ y las franjas son completas, las incidencias de pares sumarían orden $N$ en ese soporte de tamaño $o(N)$. El paso a la probabilidad uniforme en ese soporte no se deduce. El recuento de cubos con el vértice inicial en el soporte da $O_k(|S_{AB}|/N)$ para la potencia $2^k$ de la norma de su indicador, antes de normalizarlo como probabilidad.

**Precisión para §5, línea 134.** Para el ahorro de potencia escribiría «para grado y dimensión fijos, complejidad y norma Lipschitz $\le N^\eta$ con $\eta>0$ suficientemente pequeño según los márgenes y (1)». Incluye toda prueba de complejidad fija. Si solo se fijaran grado y dimensión y se dejara crecer la norma Lipschitz libremente, la lectura sería falsa. Tómense franjas completas de exponentes $(1/5,1/4]$ y $(1/3,2/5]$, con $s_As_B\to m=\log(5/4)\log(6/5)\in(0,1)$. Sobre el círculo, $g(x)=x/(N+1)$ y una interpolación lineal periódica de los valores $1_{S_{AB}}(x)$ en esa malla, con valor cero en 0, realizan $\Psi_N=1_{S_{AB}}$ en $I$ con grado y dimensión uno. La norma Lipschitz crece como $N$. Para cualquier asignación,
$$
\mathbb E_I D_AD_B\Psi_N-s_As_B\mathbb E_I\Psi_N
\ge (1-s_As_B)\mathbb E_I D_AD_B
=m(1-m)+o(1).
$$
Esta prueba queda fuera del rango de (1) y no afecta a (12) ni a (13).

## 5. Error agregado y exceso de incidencias

**Exponente por fila.** Para $p\in\mathcal A$, con el representante $1\le a_p\le p$ incluso en la clase cero,
$$
x_p(t)=a_p+p(t-1),\qquad N_p=1+\lfloor(N-a_p)/p\rfloor.
$$
Para $q\in\mathcal B$ la única clase en $t$ es $1+(r_q-a_p)p^{-1}\pmod q$. Se cumple $N^{1-v_A}/2\le N_p\le N$ eventualmente. Tomo
$$
0<\delta'<\min\left(\tfrac12,u_B,1-\frac{v_B}{1-v_A}\right).
$$
Así $N_p^{\delta'}<q\le N_p^{1-\delta'}$ uniformemente, con holgura para el redondeo. Si $D_0\ge2$ es la cota fija de dimensión de las pruebas por fila, una elección suficiente es
$$
K=(D_0+2)^{C_r},\qquad
\xi=\frac{\delta'}{400K},\qquad
\eta=\frac12\min\{\xi(1-v_A),\,1-v_A-v_B\}.
$$
En (1) para la longitud $N_p$, $M_p=N_p^\xi$, $\lambda_p=N_p^{-\xi}$, se tiene $K(2\xi\log N_p+\log\log(2N_p))\le(\delta'/100)\log N_p$ eventualmente. Además $N^\eta\le M_p$. Tras quitar la normalización, (3) ya controla la **suma en $q$** de módulos de discrepancias. Su agregación en $p$ cuesta
$$
\sum_p N_p^{1-\xi}
\le (N^{1-v_A}/2)^{-\xi}\sum_p N_p
\ll N^{1-\xi(1-v_A)},
\qquad
\sum_p N_p=Ns_A+O(\#\mathcal A)=O(N).
$$
Si la familia es vacía la suma es cero. Así se obtiene (13) sin exigir independencia de las pruebas $\Psi_p$ respecto de los residuos ni entre filas. Cada prueba sigue siendo común a todos los $q$ de su fila. Al invertir las franjas se intercambian los márgenes.

**Contabilidad exacta.** Desde aquí $D=D_A+D_B$, $W=\sum_I(D-1)_+$, $T\ge2$ y $0\le\Psi_p\le1$. Sea $C=\sum_{p,t}\Psi_p(t)$. Con las clases originales, defino
$$
\begin{aligned}
J&=\sum_I D_AD_B=Ns_As_B+\Delta_0,\qquad |\Delta_0|\le\#\mathcal A\#\mathcal B,\\
\Delta&=\sum_{p,t}D_B(x_p(t))\Psi_p(t)-s_B C,\qquad |\Delta|\ll N^{1-\eta},\\
R&=\sum_{p,t:\,D(x_p(t))>T}D_B(x_p(t))(1-\Psi_p(t)),\\
L&=\sum_{p,t:\,D(x_p(t))\le T}D_B(x_p(t))(1-\Psi_p(t)).
\end{aligned}
$$
La segunda cota es (13). La igualdad $J=s_B C+\Delta+R+L$ cuenta cada incidencia una vez. Para $2\le D\le T$, $D_AD_B\le D^2/4\le T(D-1)/2$, luego $0\le L\le TW/2$. En consecuencia
$$
TW/2+s_B C+R=Ns_As_B+\Delta_0-\Delta+(TW/2-L).
$$
La elección de $\eta$ absorbe $\#\mathcal A\#\mathcal B\le N^{v_A+v_B}$. Se obtiene uniformemente en $T$, sin multiplicar el error de (13) por $T$,
$$
\frac{TW}{2}+s_B C+R\ge Ns_As_B-O(N^{1-\eta}).\tag{14}
$$
Un exceso global que incluya otras franjas domina a este $W$.

**Lo que se puede concluir.** Con franjas completas de anchura fija, $\epsilon>0$ fija y $C\le(1-\epsilon)\sum_p N_p$, $R=o(N)$ implica $W/N\ge(2\epsilon s_As_B-o(1))/T$. Si $TW=o(N)$, la identidad anterior da
$$
R=s_B\left(\sum_p N_p-C\right)+o(N).
$$
Por tanto $R=o(N)$ equivale en ese régimen a $C=(1-o(1))\sum_p N_p$ cuando $s_A,s_B$ están acotadas inferiormente por constantes positivas. Conservaría expresamente esta condición al aislar el corolario de la línea 171. En dos subfamilias de un solo primo cada una, $T=2$ y $\Psi_p=0$ dan $TW=o(N)$ y $R=0$, con $C=0$ y $N_p\to\infty$.

El indicador exacto $1_{D_B(x_p(t))>0}$ tiene coste $\sum_x D_A(x)1_{D_B(x)>0}\le W$ y $R=0$. Falta probar que alguna aproximación con las cotas de (13) capture suficientes **incidencias**. Si $W=o(N)$, la prueba cero tiene error ordinario agregado $\le W$ frente a esos indicadores pero, para $T$ fijo y franjas completas, deja $R=Ns_As_B+o(N)$. El siguiente ensayo útil es acotar el error ponderado por $D_B$ en grado $>T$ con $T$ fijo, exigiendo a la vez un ahorro fijo en $C/\sum_pN_p$. Esta revisión no excluye $W=o(N)$, no mejora por sí sola el corte $1/e$ y deja abiertas ambas preguntas de Erdős.

## 6. Reproducción y veredictos separados

Entorno local con Python 3.12.14 y Poppler 25.03.0. En la copia congelada, `sha256sum SHA256SUMS`, `sha256sum --check SHA256SUMS` y `sha256sum --check originales.txt` verificaron las 13 entradas y los dos originales. En el directorio de T, `pdftotext -layout uniform.pdf - | sha256sum` reprodujo exactamente la huella de `uniform.txt` pese a una advertencia de tipo de fuente. Cotejé los pasajes indicados con `pdftoppm`.

* **Control de autor.** En `paquete` ejecuté `python3 -I -B verificar.py` y `python3 -I -B verificar.py --self-test`, también con `-O`. Script `4a34f11bd3587a6c5152bd22cd2482ebb4be9da746ea1d89cdb4d548a517c140`. La salida normal de 94 bytes, código 0, tiene SHA-256 `7f9970668a5ebc8fdc965989a8399116473cd3ba831aa089e77a34f870d4e7ab`, idéntico al de `gate0_receipt.json`. La mutación da código 10 y 90 bytes, huella `77f11e026c4f82f0330027178823a8fb80218ea5777eed7f092ab10f170d0ed7`. Ambas modalidades dieron la misma salida con y sin optimización.

```text
CONTROL_OK traslaciones=621 margen_min=0 margen_max=0.60191543 perfiles=1155 max_diferencia=3
VIOLATION: traslacion d=5 q=1 a=1 L=100 j=2 B=1 lhs=25350851/126755505 rhs=1050/470403763
```

* **Control independiente.** Desde la raíz, `python3 -I -B research/reviews/fibraslibres/control.py`, con el [script propio](control.py) de huella `932c01a06c593a4ef49b5ea8956e9fbd691eafddad88facea089934a18c775dd`. Comprueba la cota de diferencias por derivadas para grados 1–6, incluidos orígenes negativos, extremo derecho, $d=1$, potencias y compuestos. En $P(x)=(x-1)^2/25$ la diferencia en $6,11$ es entera mientras el término lineal sin limpiar el cuadrático queda a distancia $2/5$. Para $N=109,110,111,1155,1156$ agota los residuos de $\{3,5\}$ frente a $\{7,11\}$ con pruebas racionales distintas por fila, umbrales 2, 3 y 4 y errores finitos explícitos. Detecta el cambio de índice por uno, la confusión de soporte con masa y casos en que omitir $R$ alteraría la identidad. Resultado con código 0.

```text
CONTROL_OK diferencias=4725 perfiles=5775 cambios=23100 presupuestos=17325
```

* **Prueba matemática.** Favorable para el descenso de (2), la dualidad de (3), la transferencia acotada de (9)–(11) y la aplicación a (12)–(14), con las precisiones anteriores. Los controles finitos comprueban identidades y casos de frontera. La justificación asintótica es la reconstrucción escrita bajo T.
* **Formalización y estado.** Sin verificación Lean de B-146. La decisión de promoción corresponde al orquestador.
* **Integridad de la entrega.** `git diff --check` terminó sin incidencias. `python3 -B tools/check_public.py` dio «1496 archivos, 305 módulos, 140 lemas y objetivos, 11 investigaciones y 5 reservas. Control local OK.» en la rama asignada. En el cotejo final `HEAD` seguía en `d18268012ea406f0693b09b7c18c872ef4250a16` y `main` había avanzado a `fb8780a5c5f5a4a4ed2c73f6a8295970e06c6202`. Revisé `git diff --stat HEAD main` y los nuevos registros de la ronda 18. No cambiaron las fuentes auditadas, el control público ni las tres versiones `1/1/1`. En esta copia solo quedan añadidos el informe y su control.
