# Revisión independiente B-197 · Recuperación con factor 39/25

Revisor B-197, 26 de diciembre de 2026. Copia `c75bd2cadaf44fb1982579b58c18d40711f14281` sobre base `0c54e6072e1c038ea146a344a63eef18461a9dd3`, versiones 37/6/64. Objeto de examen: `research/packets/penalizacion/informe.md` con la huella declarada en el encargo. No ejecuté ningún programa ni comprobé huellas: esa parte corresponde al orquestador. Todo lo que sigue es reconstrucción a mano sobre el texto.

## Dictamen

Acepto como prueba escrita la cadena §§2–5 y la consecuencia condicional del §6. Reconstruí íntegramente (2), (3), (4), las monotonías de $k_d$ y $h_j$, las dos condiciones de muestreo, la concentración, la cota de Lipschitz de la derivada direccional, la identidad de la derivada de la penalización bajo ley producto, el recuento de parejas y el redondeo determinista. **No encontré ningún error matemático ni numérico.** Las cifras del §6 son correctas hasta el último dígito que publica el autor. Las limitaciones que señalo son de alcance, no de validez, salvo dos puntos de redacción menores (§9).

Advertencia principal sobre la lectura del resultado: (1) es una **cota superior** sobre la salida; el criterio del §6 **implica** el objetivo $w_*\ge0{,}0216513$ y por tanto no es más fácil que él, sino estrictamente más fuerte. Su valor es que reduce un cuantificador universal sobre $\prod_p p$ perfiles a uno sobre una familia de palabras con logaritmo $O(n^{0,22}\log^{10}n)$.

## 1. Alcance de la lectura

Leí completos el informe B-197, B-190 (informe y alcance), la revisión de B-190, B-194 y el obstáculo. No leí B-52, B-102, B-166 ni los módulos Lean citados; por eso no valido las atribuciones de procedencia del §8 ni afirmo nada sobre B-194 más allá de su informe. Esto no afecta al dictamen: el §3 de B-197 rehace la concentración de forma autocontenida y la verifiqué desde cero, sin apoyarme en B-190 §3.

## 2. Constantes y el lema (2)

Comprobé las propiedades declaradas de las constantes. $k_2=1/4$, $k_3=1/6$, $k_4=7/54$, $k_5=7/64$; para $j=d-1\ge3$ la derivada de $1/(2j)-1/j^3$ es negativa si $j^2>6$, cierto, y la positividad pide $j^2>2$. La cota $1/2\le dk_d\le1$ equivale a $j^2-2j-2\ge0$ por abajo (valor 1 en $j=3$) y es holgada por arriba. $h$ es no decreciente: $0,0,1/2,0{,}67,3/4,\ldots$; esto es lo que hace no negativo el coeficiente de $c$ en (2), que vale $2(d-1)k_d-1/2+h_{b+1}-h_b$ con $2(d-1)k_d\ge1/2$ (igualdad en $d=2$) y $h_{b+1}\ge h_b$. Por linealidad en $c$ basta $c=0$, como dice el autor.

Reconstruí (3) con independencia. Usando $bh_b-g(b)=u_b=\tfrac1{100}1_{b=3}$ y $h_{b+1}=1-\tfrac1{b+1}+\tfrac1{300}1_{b=2}$, la agrupación de los términos lineales en $b$ da $a_db$ y la constante $-a_d(d-2)-d/2+\tfrac{39}{25}(d-1)-d$, de donde $-d/2-d+\tfrac{39d}{25}=\tfrac{3d}{50}$. Coincide literalmente con (3).

Para $d\ge4$, $a_d=d/j^2$ y $a_d(z-j)+d/z=\tfrac{d(z-j)^2}{j^2z}+\tfrac dj$; sumando $\tfrac dj+\tfrac{3d}{50}-\tfrac{39}{25}$ con $d=j+1$ resulta exactamente $\tfrac1j+\tfrac{3j}{50}-\tfrac12$. (4) es correcta. El paréntesis vale $1/75$, $-1/100$, $0$ en $j=3,4,5$ y crece desde $j=5$ (su derivada cambia de signo en $j^2=50/3$). Las tres compensaciones funcionan: $b=2,j=3$ da suma nula; $b=2,j\ge4$ usa $(j-3)^2/(3j^2)\ge1/48$; $j=4,b=3$ se cancela con $u_3$; $j=4,z\ne4$ usa $(z-4)^2/z\ge1/5$ en enteros, luego $d/80=1/16>1/100$. Los casos $d\le1$ y $d=2,3$ los rehice con los mismos márgenes: $0{,}0533$ en $d=2$ y $0{,}01$ en $d=3$ (con $\sqrt6>12/5$, que es la relajación real que salva el caso).

Hecho relevante que no aparece explícito en el informe y que respalda la optimalidad: **las siete filas de la tabla del §7 son exactamente casos de igualdad de (2)**. Lo verifiqué una por una: $(0,5,0)$, $(1,1,0)$, $(1,0,0)$ dan $S=0$; $(4,2,0)$, $(5,3,0)$, $(6,4,0)$ anulan el primer término y las correcciones se cancelan. Solo $(1,2,1)$ tiene holgura $0{,}17$.

## 3. Muestreo (5)–(6) y concentración

La media por palabra es la correcta: $E_{\rm listas}\sum_\iota F_\iota=D(D-1)$ y, prohibiendo $q$ en ambas anclas, $(D-X_q)^2-(D-X_q)=(D-X_q)(D-X_q-1)$, descontando la diagonal $p=r$ con el peso $1/(sp)^2\cdot s^2p^2$. Las dos exclusiones del lado derecho de (6) son indispensables y son el origen del $2c/d$ de (2); el informe lo subraya con razón.

Para (5): cada uno de los $m^2$ sumandos está en $[0,2]$ porque $s^2pr\,E(X_pX_r)\le s^2(1+Q^2/n)\le2$ y $0\le(d-2)k_d\le dk_d\le1$ en el soporte, donde $D\ge2$ por acertar ambas anclas. Covarianza no nula solo entre celdas que comparten índice ($\le2m^3$ pares ordenados), varianza $\le8/m$, fallo $\le8/(m\delta^2)$. Correcto.

Para (6) rehice los tres pasos. La matriz está en $[0,R_0]$ porque $pqr>n$ hace única la solución del sistema chino, y $s^2prq/n\le Q^3/n$. Las medias por fila usan $\sum_{r\ne p,q}X_r\le D$ y $Dk_D\le1$, quedando $spq\,E(X_pX_{q,z})\le s(1+pq/n)\le2$ con $pq\le Q^2\le n$. En el primer paso las variables promediadas son medias de fila, acotadas por 2 y no por $R_0$: el exponente es $\ge m\delta^2/24$ y basta $m\delta^2\ge24L$, cómodo. El segundo paso toma $y=2+8R_0L/m\ge a$ y da exponente $\ge my/(8R_0)\ge L$. El tercero pide $m\delta^2\ge16LM'=64L+128R_0L^2/m$, y con $m\delta^2\ge256\sqrt{R_0}L$ se cumple porque $255{,}5\sqrt{R_0}\ge64$. Verifiqué además el recuento de eventos: las consultas son $\sum_{q\in P}q\le|P|Q\le n$ y las columnas están indexadas por **primos**, no por posiciones, luego son $\le|P|$ por consulta. El tope $n^2(n+2)$ es generoso y la suma de fallos queda muy por debajo de uno. Si las columnas hubieran sido posiciones, el recuento habría sido $\sim m$ y la unión fallaría para $\delta$ muy pequeño; conviene decirlo en el texto.

## 4. Potencial, parada y coste

$\phi'$ es positiva, decreciente y de Lipschitz $1/12\le1$; $0\le\phi(t)\le t$ y $0\le H(b)\le b$. La constante $3|P|^2$ sale de $2|P|^2$ para la primera parte (masa $\le2$, pendiente $\le|P|$, $|\phi''|\le1$) y de $|P|^2$ para la parte producto: las derivadas puras se anulan por multiafinidad y las mixtas valen $E[h_{j+2}-h_{j+1}]\in[0,1]$, lo que rehíce desarrollando $B=B_{-pq}+\mathrm{Bern}(f_p)+\mathrm{Bern}(f_q)$. Con $\lambda=\delta/(3|P|^2)$ la mejora por paso es $\lambda\delta-3|P|^2\lambda^2/2=\lambda\delta/2$, el recorrido es $\le3|P|$ y salen $\le18|P|^3/\delta^2$ actualizaciones.

La observación sobre la versión acelerada es correcta y necesaria: sin concavidad el signo de la derivada en el extremo no controla el segmento, por lo que hay que medir el incremento **del potencial**; como el paso fijo satisface siempre el criterio, la duración se conserva. El análisis de bits reproduce el de B-190 ya revisado: denominadores de las coordenadas divisores de $(\mathrm{den}(\lambda)2^{j_0})^j$ con $j$ polinómico, y denominadores de evaluación no arrastrados.

## 5. Comparador, producto y redondeo

$(d-2-y)\phi'(y)\ge(d-2-y)k_d$ es correcta en ambos signos por monotonía de $\phi'$. Sumando (6) con pesos $z_{q,a}/q$ aparece $2\delta s$, y con $(d-X_q)(d-X_q-1)=d(d-1)-2(d-1)X_q$, $\mathbb E_zb=\sum_qf_q$, $\mathbb E_zc=\sum_qX_qf_q$, el corchete es exactamente $\mathbb E_z[d(d-1)k_d(d-2-b+2c/d)]$.

Verifiqué por separado la identidad de la penalización, que es el punto más delicado del informe. Derivando $-E\mathbb E_zH(B)$ hacia el vértice de $D$ se obtiene $E\sum_q E[h_{1+B_{-q}}] (f_q-X^D_q)$; por otro lado, condicionando en $X^B_q$ se tiene $\mathbb E_z[(b-c)h_b]=\sum_q(1-X^D_q)f_qE[h_{1+B_{-q}}]$ y $\mathbb E_z[(d-c)h_{b+1}]=\sum_qX^D_q(1-f_q)E[h_{1+B_{-q}}]$. La diferencia coincide término a término. La igualdad **exige** la ley producto y la multiafinidad; con la mezcla de vértices de B-190 no vale. El informe lo dice y es la razón estructural del cambio de estado.

El recuento de parejas es correcto y, además, mejor que en B-190: como $db-c=\sum_{q\ne q'}X^D_qX^B_{q'}$ y $d(d-1)=\sum_{q\ne q'}X^D_qX^D_{q'}$ excluyen ambos la diagonal, el término $\sum_p1/p^2$ de $R$ se cancela y solo queda el redondeo $1/n$ por pareja ordenada, es decir $2|P|(|P|-1)/n$, y la mitad tras dividir por dos. El balance final $(2+2s)\delta+|P|(|P|-1)/n\le4\delta+|P|(|P|-1)/n$ usa $s\le1$, que es hipótesis.

El redondeo secuencial es correcto: $g(j+1)-g(j)=1_{j\ge1}$ hace que el suplemento sea exactamente $P(B_{-p}\ge1)$ en la clase elegida, y el mínimo sobre clases de peso positivo no supera la media ponderada. La salida no consulta $D$.

## 6. La tabla limitante

Comprobé las siete sumas: primeros momentos 158 y 158; $d(d-1)$, $b(b-1)$ y $db-c$ todos 266; excesos 50 y 78, con $78/50=39/25$. Los coeficientes de cada $h_j$ ($j=1,\ldots,6$) se anulan y el primer término de (2) se anula fila a fila para **cualquier** $k_d$. La barrera es por tanto genuina para el esquema puntual con esos ingredientes, y (2) la alcanza: 39/25 es el óptimo exacto de esa plantilla, no una elección cómoda.

El autor señala una restricción violada, $\sum m\,c(b-d)=28$. Añado otra en §10.

## 7. Aplicación a 0,36 y cuantificadores

Rehíce la aritmética. $\log(25/9)=1{,}021651247531981$, luego $(39/25)(\log(25/9)-1)=0{,}033775946149890$: coincide con el informe en todos los dígitos publicados. La cota trivial $\log^2(4/3)/2=0{,}041380485$ y la media con clases uniformes independientes $\log(4/3)-1+3/4=0{,}037682072$ (con $\prod_{n^u<p\le n^v}(1-1/p)\to u/v=3/4$) también son correctas, y ambas superan el umbral. El exponente $(3v-1)/2=0{,}22$ en $v=0{,}48$ es correcto.

La cadena de cuantificadores es la adecuada y conviene fijarla: (1) es "para todo $D$ **existe** palabra extraída de $D$"; no es una garantía uniforme sobre palabras arbitrarias. De ahí $R_n\le\tfrac{39}{25}w_*+o(1)$ evaluando en un minimizante, y $w_*\le R_n$ por ser salidas perfiles legítimos. La exclusión de cortes usa $c<u$ y la clausura hacia abajo de los cortes cubribles, lo que permite concluir $\limsup\varepsilon_n\le e^{-1-25\rho/39}$ aunque el supremo no se alcance. Con $u=0{,}36$ la hipótesis $\min P>n^{1/3}$ se cumple; nótese que B-190 pedía $u>1/e$ solo por su aplicación, mientras que aquí la banda admisible baja hasta $1/3$ y eso es lo que habilita el corte 0,36.

## 8. Qué es nuevo y qué no se deduce

Nuevo: el lema (2) con su barrera óptima; el potencial con penalización $H$ y estado de ley producto, sin concavidad; la adaptación del muestreo a pesos $k_D$ con doble exclusión en (6); el redondeo determinista con el suplemento explícito; la observación de que (8) de B-190 ya da factor 3 mediante $(g_B-g_D)^2\ge g_B-g_D$ (lo verifiqué: $2E_Bw_B\le6w_D+2R+12\delta$); y la eliminación del término $\sum_p p^{-2}$ del error.

No se deduce: ninguna cota inferior sobre $R_n$ ni sobre $w_*$; ninguna mejora incondicional del exponente del 688; nada sobre tiempo polinómico conjunto. El esquema de prefijo, menús y puntuación de B-190 §§5–6 **no** se traslada: aquí $A=P$ obligatoriamente, porque el muestreo, $f^\iota$ y la penalización viven todos sobre $P$. Eso fija el exponente en $(3v-1)/2=0{,}22$ y renuncia al $(3u-1)/2=0{,}04$ de B-190. El factor nuevo tampoco se deriva de B-194, cuyo núcleo formaliza otro potencial.

Punto que debe quedar registrado en el estado: el criterio del §6 es **suficiente y estrictamente más fuerte** que el objetivo. De $R_n\ge\rho$ sale $w_*\ge25\rho/39$, que por sí solo ya da 0,36; el recíproco falla, porque (1) permite $R_n$ tan grande como $1{,}56w_*$ pero no lo obliga. Además, si $w_*$ fuese exactamente $0{,}0216512$, (1) forzaría $R_n\le0{,}0337760$ y el criterio sería falso: vive justo en la frontera. Su ventaja es exclusivamente de tamaño de familia ($\log$ del número de palabras $O(n^{0,22}\log^{10}n)$ frente a $\Theta(n^{0,48}/\log n)$ para los perfiles).

## 9. Correcciones antes de integrar

Ninguna corrección matemática. Dos precisiones de redacción: (a) en §3 conviene justificar el recuento de eventos indicando que las columnas se indexan por primos ($\le|P|$) y las consultas por pares $(q,z)$ ($\le n$), pues si se leyeran como posiciones la unión fallaría para $\delta$ muy pequeño; (b) en §6 conviene enunciar explícitamente que el criterio implica el objetivo y que (1) impide que se cumpla en el valor crítico exacto, para que no se lea como una reducción a un problema más débil. Recomiendo integrar con alcance "cota superior condicional, $A=P$, criterio abierto".

## 10. Aportación propia del revisor (separada del dictamen)

**(A) Ventana de constantes admisibles.** Para una banda $(u,v]$ con $u=0{,}36$, un factor $K$ es compatible con la cota trivial si $K<\dfrac{\log^2(v/u)/2}{\log(1/u)-1}$. En $(0{,}36;0{,}48]$ eso da $K<1{,}91123$; en $(0{,}36;1/2]$, $K<2{,}49215$. Luego $39/25$ pasa en ambas y el factor 3 del "primer ensayo" falla en ambas, incluso en la banda completa. Frente a la media con clases uniformes, el criterio exige $\rho$ igual al $89{,}6\,\%$ de esa media en $(0{,}36;0{,}48]$ y solo al $69{,}6\,\%$ en $(0{,}36;1/2]$ (media $0{,}048504$). Sugerencia concreta: ensayar el criterio en $v=1/2$, pagando exponente $0{,}25$ en lugar de $0{,}22$ a cambio de un margen bastante mayor.

**(B) La barrera del §7 es más débil de lo que parece.** Además del defecto $\sum m\,c(b-d)=28$ que señala el autor, la tabla viola las identidades **absolutas** de segundo momento. Normalizando por el peso total 114: $Ed=Eb=158/114=1{,}3860$ pero $E[d(d-1)]=E[b(b-1)]=266/114=2{,}3333$, es decir $E[d(d-1)]=1{,}2147\,(Ed)^2$, cuando en perfiles verdaderos el resto chino da $E[d(d-1)]\le(Ed)^2$ salvo $O(|P|^2/n)$. Añadir filas nulas no lo arregla: ese cociente crece con el peso nulo añadido y haría falta reducir la masa total de 114 a 93,85. En consecuencia, una desigualdad que además incorpore $C(D)\le s^2$ y $C(B)\le s^2$ como funcionales lineales con constante no está bloqueada por esta tabla, y la constante 39/25 podría no ser el límite real del método. Primer ensayo propuesto: repetir el programa lineal auxiliar del autor imponiendo $C(d)\le s^2$, $C(b)\le s^2$, $E[c(b-d)]=0$ y $Ed=Eb=s$ con $s=\log(4/3)$, y comprobar si el óptimo baja de 1,56.

## 11. Límites de esta revisión y siguiente paso

Revisión únicamente matemática y escrita; no ejecuté `verificar.py` ni ninguna otra cosa, no comprobé huellas ni el estado del repositorio, y mi lectura de las fuentes indirectas (B-52, B-102, B-166, módulos Lean) fue nula. El contraste entre el texto y el programa lo hice solo por lectura: `slope(d-2)` corresponde a $k_d$, `h` a $h_j$ y la cota final del ejemplo usa $3\delta+$brecha, compatible con $(2+2s)\delta$ para $s\approx0{,}279$. Siguiente paso recomendado para el estado: registrar (1) como cota superior condicional con $A=P$, y abrir ficha nueva para el programa lineal reforzado del punto (B) y para la extensión con prefijo $A\subsetneq P$, hoy ausente en este esquema.
