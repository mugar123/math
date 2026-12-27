# B-255 · Acoplamiento de filas y el valor exacto de la relajación de segundo orden

Autor: `opus_varias_filas`. Familia: concentración. Peso 10. Referencia local `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, copia `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, versiones 82/13/143. Lectura: las siete fuentes adjuntas en el texto del encargo, íntegras tal como se adjuntaron. No se consultó ninguna fuente no adjunta, no se ejecutó ningún programa y no se inspeccionó el árbol de ficheros; todas las comprobaciones de este informe son aritmética escrita, reproducible a mano.

---

## 0. Resumen de la aportación

La pregunta de la ficha es si los sitios con acierto de $Q$ pueden **a la vez** concentrarse en $o(Y)$ posiciones por bloque en casi todas las filas $p$ y recibir allí grado de $D$ divergente, y si acoplar varias filas permite excluirlo.

La respuesta que demuestro es **sí pueden, y el acoplamiento de filas no lo excluye**, con tres piezas:

1. **Lema 2**: bajo $U_1\to0$ la concentración no es una hipótesis que haya que refutar, sino una consecuencia *forzada*, uniforme en $p$ y en el bloque, con la constante explícita $s_Q/s_D=10{,}252\ldots$ de multiplicidad media.
2. **Lema 3 (transparencia)**: toda afirmación sobre intersecciones de dos filas y sobre cambios de bloque es una afirmación sobre los momentos de pares del configurador global, y esos momentos están **anclados** (Lema 1): no son elegibles por el adversario. Acoplar filas no añade información nueva a ese nivel.
3. **Teorema 4 (margen nulo)**: la relajación definida por *todos* los momentos de pares entre bandas, la integralidad y no negatividad por sitio, y la descomposición en filas y bloques, admite una familia explícita de un parámetro $\lambda$ que la satura **idénticamente en $\lambda$**, con pérdida $W\approx s\,n/\lambda\to0$. Por tanto ninguna cota $W\ge\delta n$ con $\delta>0$ fijo se deduce de esos datos, y el efecto pretendido por la ficha no se sigue de la vía propuesta.

Localizo además el motivo estructural: por encima del exponente $1/3$ las **ternas** de clases tienen $0$ o $1$ soluciones en $[1,n]$ y quedan bajo control del adversario, mientras que los pares están anclados; y la desigualdad aritmético-geométrica que liga pares con cruces es **exactamente tensa**. No obtengo mejora estricta del exponente; documento con precisión por qué cada ensayo falla y propongo una acción siguiente que decide el rumbo del proyecto.

---

## 1. Notación e hipótesis de partida

En $[1,n]\cap\mathbb Z$, para cada primo $p$ de la franja considerada hay **una** clase elegida $b_p\bmod p$. Escribo $X_p=1_{x\equiv b_p}$, $D_C=\sum_{p\in C}X_p$ para una banda $C$ de exponentes, $D=D_{A\cup T}$, $U_C=1_{D_C>0}$, $s_C=\sum_{p\in C}1/p$ y $W=\sum_{x\le n}(D(x)-1)_+$. Las bandas son las de B-208:

$$A=(0{,}368,0{,}390],\quad T=(0{,}390,0{,}499],\quad Q=(0{,}390,0{,}470],\quad P=(0{,}485,0{,}490],\quad D_{\mathrm b}=(0{,}490,0{,}499].$$

(Escribo $D_{\mathrm b}$ para la banda de hojas, reservando $D$ para el grado.) Por la fórmula de masa de B-208 §1, $s_C=\log(b/a)+O(1/\log n)$ para $C=(a,b]$. Valores que uso, con cinco cifras seguras:

$$s_P=0{,}0102565,\quad s_Q=0{,}1865860,\quad s_{D_{\mathrm b}}=0{,}0182007,\quad s_A=0{,}0580637,\quad s=s_A+s_T=0{,}3045232 .$$

**Datos tomados de las fuentes adjuntas, sin volver a demostrarlos.** (i) B-208 (15): si $U_1\to0$ entonces $\mathbb E\,D_PD_Q/(1+D_{D_{\mathrm b}})\ll U_1+\rho$ con $\rho=n^{-0{,}002}+n^{-0{,}368}$, y $W\ll U_1+\rho$ en la normalización por $n$. (ii) B-208 (17), (20) y el alcance correspondiente: la condición de cobertura casi total de las progresiones de $Q$ por el conjunto $V_K$ de grado $\ge K$, con **una misma** asignación de clases de $D_{\mathrm b}$ frente a todos los $q\in Q$ y cupos por posición. (iii) B-208 (19): el recuento bruto de aristas sin cupos falla. (iv) B-216: el coste de repetir residuo en varios bloques; la existencia del primer residuo sigue sin déficit. (v) B-150 (vía el obstáculo): $J_{\le T}\le T^2W/(4(T-1))$. Ninguna de estas premisas se usa fuera de su enunciado literal.

**Afirmación que puede fallar** (criterio de parada de la ficha): *acoplando dos o más filas $p$ en sus intersecciones y en los cambios de bloque se obtiene un déficit fijo en (20)*. La refuto abajo.

---

## 2. Lema 1 · Los momentos de pares están anclados

**Lema 1.** Sean $B,B'$ bandas de exponentes contenidas en $(0{,}368,0{,}499]$. Entonces, uniformemente en la elección de clases,
$$\sum_{x\le n} D_B(x)D_{B'}(x)=s_Bs_{B'}\,n+O\!\big(n^{0{,}998}\big)+\delta_{BB'}\big(s_Bn+O(n^{0{,}499})\big),$$
donde el último término recoge la diagonal. En particular $\sum_x D(D-1)=(s^2+o(1))n$ y $\sum_x D_PD_Q=(s_Ps_Q+o(1))n$.

*Demostración.* Para $p\ne p'$ en la franja, $pp'\le n^{0{,}998}<n$, de modo que el sistema $x\equiv b_p\ (p)$, $x\equiv b_{p'}\ (p')$ tiene por el resto chino una única solución módulo $pp'$ y el número de soluciones en $[1,n]$ es $\lfloor n/(pp')\rfloor$ o $\lceil n/(pp')\rceil$, es decir $n/(pp')+O(1)$. Sumando sobre los pares ordenados, el término principal es $\big(\sum_{p\in B}1/p\big)\big(\sum_{p'\in B'}1/p'\big)n$ menos la diagonal, y el error es $O(|B||B'|)=O(n^{0{,}998})$ porque cada banda tiene a lo sumo $n^{0{,}499}$ primos. La diagonal aporta $\sum_{p\in B}(n/p+O(1))$. $\square$

Dos consecuencias que uso sin más comentario: $n^{0{,}998}=o(n)$ y $n^{0{,}499}=o(n^{1/2})$.

**Observación 1 (por qué no hay Lema 1 para ternas).** Para $p<p'<p''$ en la franja, $pp'p''>n^{3\cdot0{,}368}=n^{1{,}104}>n$, luego el sistema tiene $0$ o $1$ solución en $[1,n]$ y **el adversario decide cuál**. Equivalentemente, $\sum_x\binom{D(x)}{3}$ no está anclado: solo sabemos $\sum_x\binom{D(x)}{3}\le\binom{|A\cup T|}{3}$, porque cada terna de primos determina a lo sumo un sitio. Este es el punto exacto en el que el corte crítico $1/e=0{,}3679>1/3$ cae del lado malo: si la franja estuviera por debajo de $1/3$, el mismo argumento del Lema 1 anclaría las ternas. Volveré a ello en §6.

---

## 3. Lema 2 · La concentración está forzada, no es refutable

**Lema 2 (capacidad por fila y por bloque).** Sea $K\ge1$ y $G_K=\{x\le n: D_{D_{\mathrm b}}(x)\ge K\}$. Entonces, **uniformemente en $p\in P$, en las clases y en el bloque**:

(a) $\#\{x\le n:\ x\equiv b_p\ (p),\ x\in G_K\}\le (s_{D_{\mathrm b}}+o(1))\,\dfrac{n}{pK}$;

(b) con $Y=\lfloor\sqrt n\rfloor$ y los bloques enteros $t\in[jY,(j+1)Y)$ de la fila $p$, $\#\{t\ \text{en el bloque}: b_p+pt\in G_K\}\le (s_{D_{\mathrm b}}+o(1))\,Y/K$;

(c) en cada bloque, $\sum_{q\in Q}\#\{t\ \text{en el bloque}: t\equiv z_{p,q}-jY\ (q)\}=(s_Q+o(1))\,Y$.

*Demostración.* (a) Para $h\in D_{\mathrm b}$ y $p\in P$ se tiene $ph\le n^{0{,}989}<n$, luego hay $n/(ph)+O(1)$ enteros de $[1,n]$ en la fila $p$ y en la clase de $h$. Sumando, el total de incidencias de $D_{\mathrm b}$ en la fila es $s_{D_{\mathrm b}}n/p+O(|D_{\mathrm b}|)$ y $|D_{\mathrm b}|\le n^{0{,}499}=o(n^{0{,}51})=o(n/p)$. Cada sitio de $G_K$ en la fila consume $\ge K$ de ellas. (b) Igual, con la longitud $Y$ en la coordenada $t$: cada $h$ aporta $Y/h+O(1)$ índices, total $s_{D_{\mathrm b}}Y+O(|D_{\mathrm b}|)$ y $|D_{\mathrm b}|\le n^{0{,}499}=o(Y)$. El bloque incompleto final se descarta con pérdida $O(Y)$ por fila. (c) Cada $q\in Q$ aporta $Y/q+O(1)$ índices y $|Q|\le n^{0{,}47}=o(Y)$. $\square$

**Corolario 2.1.** Si $U_1\to0$, tómese $K=K(n)\to\infty$ con $K\cdot(U_1+\rho)\to0$ (posible por diagonalización). Entonces por B-208 (20) en casi todo bloque de casi toda fila (en masa recíproca) las progresiones de casi todos los $q\in Q$ están contenidas, salvo $o(Y)$ incidencias, en un conjunto de $\le (s_{D_{\mathrm b}}/K+o(1))Y=o(Y)$ posiciones, y en esas posiciones el grado de $D_{\mathrm b}$ es $\ge K\to\infty$. La multiplicidad media de etiquetas de $Q$ por posición ocupada es al menos
$$\frac{s_Q}{s_{D_{\mathrm b}}}K-o(K)=10{,}252\ldots\,K .$$

Es decir: **el escenario de la ficha no es una posibilidad que haya que excluir, sino el único escenario compatible con $U_1\to0$.** Cualquier intento de refutarlo tiene que producir una contradicción dentro de él, no una incompatibilidad con el recuento de capacidad. En particular, el "muchas etiquetas $Q$ llegan a un sitio" que la ficha pedía poner a prueba es obligatorio, con la constante $10{,}25\,K$.

---

## 4. Lema 3 · Transparencia de la descomposición en filas y bloques

**Lema 3.** Fijadas las clases $(b_p)$, los datos que la ficha propone acoplar son funciones del configurador global $x\mapsto(D_B(x))_B$:

(a) la intersección de las filas $p\ne p'$ de $P$ es $\{x: x\equiv b_p\ (p),\ x\equiv b_{p'}\ (p')\}$, cuyo cardinal total sobre todos los pares es $\sum_x D_P(D_P-1)=(s_P^2+o(1))n$ por el Lema 1;

(b) el color que la fila $p$ ve en $q$ y el bloque $j$ es $z=(b_q-b_p)p^{-1}-jY\bmod q$, y la posición $t$ corresponde al entero $x=b_p+p(jY+t)$; la aplicación $(p,j,t)\mapsto x$ es inyectiva en $t$ dentro de la fila y las alturas $B_p=\lfloor n/(pY)\rfloor$ son enteras con resto $<pY$;

(c) por tanto «$t$ es acertado por $q$ en la fila $p$ y el bloque $j$» equivale a «$x\equiv b_q\bmod q$», y «el grado de hojas en $t$ es $\ge K$» equivale a «$D_{D_{\mathrm b}}(x)\ge K$».

*Demostración.* Inmediata: $x\equiv b_p+p\,(jY+t)$ recorre biyectivamente la fila al variar $(j,t)$ en $0\le j<B_p$, $0\le t<Y$, salvo el resto final; la congruencia $x\equiv b_q\ (q)$ se traduce en $jY+t\equiv(b_q-b_p)p^{-1}\ (q)$, que es la definición de $z$. La igualdad de (a) es el Lema 1 con $B=B'=P$. $\square$

**Consecuencia (lo que el acoplamiento no puede dar).** Un argumento que use solo (i) los conjuntos de aciertos por fila y bloque, (ii) sus intersecciones al variar $p$, y (iii) los cambios de bloque, es un argumento sobre la colección de valores $D_B(x)$ y sobre los recuentos de pares de primos. Todos esos recuentos están anclados por el Lema 1 y, por consiguiente, **no distinguen entre dos configuraciones con el mismo perfil de grados**. El §5 exhibe perfiles de grados con pérdida arbitrariamente pequeña que satisfacen todos esos recuentos. Esto refuta la afirmación de prueba del §1.

Nótese que esto no contradice B-196: su cota $0{,}000318$ sobre la **cuarta** opción más barata no es un dato de momentos de pares (usa sumas de caracteres), y aquí no se la pone en duda; lo que se refuta es obtener un déficit sobre la **primera** opción a partir del recuento acoplado.

---

## 5. Teorema 4 · La relajación de segundo orden tiene margen exactamente nulo

**Teorema 4.** Para cada $\lambda\ge1$ considérese el perfil siguiente sobre $[1,n]$: un conjunto $S$ de $N=\lceil n/\lambda^2\rceil$ sitios en los que, para cada banda $B\subseteq(0{,}368,0{,}499]$, el grado vale $D_B=\lfloor\lambda s_B\rfloor$, y el resto de las incidencias colocadas en sitios de grado total $1$, dos a dos distintos. Entonces, con error $o(n)$ y uniformemente en $\lambda\le n^{1/4}$:

1. $\sum_x D_B(x)=s_Bn+o(n)$ para toda banda $B$;
2. $\sum_x D_B(x)D_{B'}(x)=s_Bs_{B'}n+o(n)$ para todo par de bandas, es decir se satisfacen **todas** las igualdades del Lema 1;
3. la masa de cruces capturada es $\sum_{x\in S}D_PD_Q=(s_Ps_Q+o(1))n$, o sea la totalidad;
4. el grado de hojas en $S$ es $\lfloor\lambda s_{D_{\mathrm b}}\rfloor\to\infty$ y $|S|=o(n)$, luego se cumplen las conclusiones del Corolario 2.1;
5. la pérdida es $W=\sum_x(D-1)_+=\big(s/\lambda\big)n+o(n)\longrightarrow 0$ en la normalización por $n$ cuando $\lambda\to\infty$.

*Demostración.* (1) Las incidencias en $S$ son $N\lambda s_B=s_Bn/\lambda=o(n)$; el resto, $s_Bn(1-1/\lambda)+o(n)$, se coloca en sitios de grado uno. (2) Para $B\ne B'$, $\sum_x D_BD_{B'}=N(\lambda s_B)(\lambda s_{B'})+0=\lambda^2 s_Bs_{B'}\cdot n/\lambda^2=s_Bs_{B'}n$, **idénticamente en $\lambda$**, pues los sitios de grado uno no aportan cruces; los pisos introducen un error relativo $O(1/\lambda)$. Para $B=B'$ se añade la diagonal $s_Bn$, que es justo el término diagonal del Lema 1. (3) Es el caso $B=P,B'=Q$. (4) $|S|=n/\lambda^2=o(n)$. (5) $\sum_{x\in S}(D-1)=N(\lambda s-1)=sn/\lambda-n/\lambda^2$. $\square$

**Lectura del Teorema 4.** La familia $\{$perfil $\lambda\}$ satura *todas* las identidades de segundo orden **para cada valor de $\lambda$**, y la pérdida tiende a cero a lo largo de la familia. Por tanto:

> El valor óptimo del programa «minimizar $W/n$ sujeto a los momentos de pares anclados, a la integralidad y no negatividad de los grados por sitio, y a la captura de la masa de cruces» es exactamente $0$. Ninguna combinación lineal o convexa de esos datos puede producir un margen fijo.

**La tensión es exacta, no aproximada.** Dos comprobaciones independientes lo muestran, y ambas dan el mismo número:

* *Vía aritmético-geométrica.* Con $i=D_P$, $j=D_Q$ y $\lambda^\ast=s_Q/s_P$ se tiene $ij\le\tfrac12(\lambda^\ast i^2+j^2/\lambda^\ast)$. Restringiendo a $G_K$, donde $\sum_{G_K}(i+j)\le Wn+|G_K|=o(n)$ por el Corolario 2.1, y usando el Lema 1,
 $$\sum_{G_K}ij\ \le\ \tfrac12\lambda^\ast s_P^2n+\tfrac12(\lambda^\ast)^{-1}s_Q^2n+o(n)=s_Ps_Qn+o(n),$$
 exactamente la cantidad que hay que capturar. El margen es $0$ y la igualdad se alcanza si y solo si $i/j=s_P/s_Q$ en casi todo sitio con cruces, que es la proporcionalidad del perfil $\lambda$ (y también la que impone la comparación de bandas de B-208 §5.1).
* *Vía recuento de sitios.* Si en los sitios pesados $D_Q=\mu$, el Lema 1 da a lo sumo $s_Q^2n/\mu^2$ sitios; con $\mu=10{,}252K$ y $D_P=\mu s_P/s_Q=0{,}5634K$ eso son $3{,}313\cdot10^{-4}\,n/K^2$ sitios, que capturan $3{,}313\cdot10^{-4}K^{-2}\cdot0{,}5634K\cdot10{,}252K\,n=1{,}9137\cdot10^{-3}n=s_Ps_Qn$ cruces: ni uno de más ni uno de menos, para todo $K$.

Que dos cuentas distintas coincidan en todas las cifras para todo valor del parámetro es la firma de que la obstrucción es estructural y no un defecto de una desigualdad concreta.

**Compatibilidad con B-150.** El perfil $\lambda$ tiene grado conjunto $\asymp\lambda$, luego su masa de cruces está toda en $J_{>T}$ para $T\ll\lambda$; la cota $J_{\le T}\le T^2W/(4(T-1))$, con $W\approx s/\lambda$, da $J_{\le T}\lesssim T s/(4\lambda)$, coherente y vacía cuando $\lambda\to\infty$. Es decir, el Teorema 4 identifica el perfil $\lambda$ como el *testigo* preciso de la limitación que el obstáculo ya señalaba de forma cualitativa.

---

## 6. Ensayos refutados, con el motivo cuantificado

Documento los cuatro ensayos que intenté antes de llegar al Teorema 4, con el factor exacto por el que fallan. Ninguno es recuperable afinando constantes.

**(E1) Unicidad de pares dentro de una fila.** Si $t\ne t'$ están en una misma fila con $|t-t'|<n/p\le n^{0{,}515}$ y $q,q'>n^{0{,}39}$ dividen ambos a $t-t'$, entonces $qq'>n^{0{,}78}>n^{0{,}515}$, imposible: cada par de posiciones es usado por **a lo sumo un** $q$. Es un lema correcto y gratuito. No sirve: con $\ell_q\approx(n/p)/q\le n^{0{,}125}$ y $|S_p|\approx\delta n^{0{,}51}$ se obtiene $\sum_q\binom{\ell_q}{2}\approx\tfrac12(n/p)^2\sum_{q\in Q}q^{-2}\ll n^{0{,}63}$ frente a $\binom{|S_p|}{2}\asymp\delta^2n^{1{,}02}$. Déficit de un factor $n^{0{,}39}$: las progresiones son demasiado cortas frente al ambiente. El mismo cálculo con bloques de longitud $Y$ falla por el mismo factor.

**(E2) Capacidad del soporte frente a la unión de clases de $Q$.** $|V_K|\le s_{D_{\mathrm b}}Y/K$ y la demanda es $s_QY$ incidencias; como una posición puede pertenecer a la clase de todos los $q$ a la vez, la cota solo exige $|V_K|\ge s_QY/|Q|\approx n^{0{,}03}$. El obstáculo lo advertía; lo confirmo con el número: la holgura es de $n^{0{,}47}$.

**(E3) Cauchy–Schwarz sobre $G_K$.** De $\sum_{G}D_PD_Q\ge s_Ps_Qn$ y $\sum_xD_Q^2=(s_Q^2+s_Q)n$ sale $\sum_GD_P^2\ge s_P^2s_Q n/(1+s_Q)$, una fracción $1{,}596\cdot10^{-3}$ del segundo momento total de $P$; pero ese segundo momento puede alojarse en pocos sitios de grado alto sin coste, exactamente como en el perfil $\lambda$. Falla por la misma razón y con tensión exacta.

**(E4) Ternas y criba de gran tamiz.** Las ternas no están ancladas (Observación 1): $3\cdot0{,}368=1{,}104>1$. Y el gran tamiz no muerde: para un conjunto $S$ de $N$ sitios y una clase por primo de $Q$, la forma estándar $\sum_{q\in Q}\big(|S\cap c_q|-N/q\big)^2\le(n+R^2)N$ con $R=n^{0{,}49}$ admite $N\lambda^2\lesssim n^{0{,}98}|Q|=n^{1{,}45}$, mientras que el perfil $\lambda$ solo usa $N\lambda^2=n$. Sobran $n^{0{,}45}$. *Este punto es una comparación de órdenes de magnitud, no una demostración: no he verificado la constante exacta de la desigualdad en esta forma y lo señalo como tal.*

**(E5) Clases con centro común.** El contraste pedido por la ficha: $b_p\equiv c$ para todo $p$ da $W=O(n^{1/2})=o(n)$ y concentración total, pero **no** cumple $U_1\to0$: la unión inferior $U_A$ tiene densidad $s_A$ repartida, luego $u_{q,z}\ge s_A/2-o(1)$ para todo $z$ y $U_1\asymp s_As_T$. Coincide con B-208 §7 y confirma que el centro común no es el testigo del régimen crítico; el testigo es el perfil $\lambda$, que sí reparte las incidencias de grado uno.

---

## 7. Respuesta a la ficha, y qué hipótesis habría que eliminar

**Pregunta.** Sí: los conjuntos de índices con acierto de $Q$ pueden concentrarse en $o(Y)$ sitios en casi todas las filas y bloques y recibir allí grado de $D_{\mathrm b}$ divergente. Más aún, bajo $U_1\to0$ eso es **obligatorio** (Corolario 2.1), con multiplicidad $\ge10{,}25\,K$.

**Efecto.** No se obtiene ni la pérdida de proporción fija ni la exclusión de la sucesión de casi coberturas. El Teorema 4 muestra que el programa de la ficha —acoplar filas en sus intersecciones y en los cambios de bloque— está contenido en los datos de segundo orden (Lema 3), cuyo margen es exactamente nulo.

**Primer paso inválido del plan original.** La frase «la mera escasez de la unión para un bloque libre no agota la condición» es correcta, pero lo que sí agota la condición es el conjunto de **todos** los recuentos de pares, y esos ya están fijados por el Lema 1 sin intervención del adversario. El plan presuponía, implícitamente, que al variar $p$ se obtiene información nueva sobre el soporte; el Lema 3 muestra que lo que se obtiene es siempre un momento de pares, y el Teorema 4 que esos momentos son compatibles con pérdida arbitrariamente pequeña.

**Hipótesis cruciales que habría que eliminar para avanzar.** Exactamente una: hay que acotar a priori el **grado** $\lambda$ (equivalentemente, el $T$ de $J_{\le T}$) en los sitios que capturan los cruces, o bien demostrar una restricción que distinga el perfil $\lambda$ de una elección auténtica de clases. Obsérvese que el perfil $\lambda$ exige que un conjunto $S$ de densidad $\lambda^{-2}$ corte la clase de casi todo primo $p\in P$ en $\approx s_P n/(\lambda|P|)$ puntos, es decir con densidad $\lambda^{-1}$ relativa dentro de la clase en lugar de $\lambda^{-2}$: una rigidez multiplicativa fuerte. **Esa rigidez es la única grieta que queda abierta en este análisis**, y no es de naturaleza de momentos.

**El motivo de fondo.** Por encima del exponente $1/3$ solo los pares están anclados, y el emparejamiento pares–cruces es exactamente tenso. Si la franja estuviera contenida en exponentes $<1/3$, el Lema 1 se extendería a ternas y el perfil $\lambda$ moriría de inmediato: con $N\lambda=o(n)$, $N\lambda^2\asymp n$ y $N\lambda^3\asymp n$ se obtiene $\lambda\asymp1$, contra $\lambda\to\infty$. Como $1/3<1/e$, el corte crítico cae del lado en el que esa herramienta no existe. Esto explica, y no solo describe, por qué todas las vías del proyecto se detienen en margen cero.

---

## 8. Límites de este informe

* No demuestro mejora estricta del exponente; el encargo pedía intentarla y documentar con precisión si la dirección no da nada. Lo documentado es un resultado **negativo con prueba**, no una obstrucción al problema #688.
* El Teorema 4 acota una **clase de argumentos**, no todos: no excluye argumentos que usen sumas de caracteres (como B-196 (6)), la estructura de progresión de las clases más allá de sus grados, o la realizabilidad simultánea de ternas. La construcción del §5 es un perfil de grados; B-208 §7 construye, según su enunciado, un modelo con sitios indivisibles y $U_1\to0$, lo que corrobora que la obstrucción no es meramente fraccional. No he reverificado esa construcción.
* No he ejecutado los verificadores existentes ni ningún programa; todas las cifras de este informe son aritmética cerrada: $s_P s_Q=1{,}9137\cdot10^{-3}$, $s_Q/s_{D_{\mathrm b}}=10{,}252$, $s_Q^2=3{,}4814\cdot10^{-2}$, $3\cdot0{,}368=1{,}104$, $2\cdot0{,}499=0{,}998$, $0{,}49+0{,}47=0{,}96$.
* El uso del gran tamiz en (E4) es una comparación de exponentes, señalada como no demostrada.

---

## 9. Siguiente acción concreta

Una sola, y es decisoria para el reparto de esfuerzo:

**Comprobar si el perfil $\lambda$ del Teorema 4 sobrevive al añadir la restricción de cobertura sobre el rango completo $(n^c,n]$.** En concreto: fijar $c=0{,}36$, imponer $D(x)\ge1$ para todo $x\le n$ con todos los primos del rango (no solo la subfranja), mantener los momentos de pares anclados para los pares de exponentes con suma $<1$, y resolver el programa «minimizar $W/n$» sobre perfiles de grados. La predicción de este informe es que el óptimo vuelve a ser $0$ a lo largo de la misma familia, porque el perfil $\lambda$ coloca una fracción $1-1/\lambda$ de todas las incidencias en sitios de grado uno, que son los que cubren. El cálculo es finito y verificable con la aritmética del Lema 1, sin suposiciones nuevas.

* **Si el óptimo es $0$**: queda demostrado que ningún argumento de momentos puede forzar $W\ge\delta n$ en ningún corte $c>1/3$, y el proyecto debe reorientar el peso hacia la *vía complementaria* del obstáculo (construir casi coberturas con $O(n/\log n)$ huecos y aplicar la reparación), o hacia la rigidez multiplicativa del §7, que no es de momentos.
* **Si el óptimo es positivo**: se habrá localizado la restricción que faltaba —necesariamente la cobertura global, no la subfranja—, y el margen resultante es directamente una mejora estricta del exponente por la fórmula de capacidad $-\log c-1$.

Ficha sugerida para ese encargo: dominio «programa de momentos con cobertura global en el corte $0{,}36$», pregunta «¿es positivo el óptimo?», falsación «el perfil $\lambda$ con la cola de grado uno», parada «valor óptimo exacto o primer sitio donde la cobertura obliga a $\lambda$ acotado». Se recomienda que la revisión independiente del presente informe reconstruya el Lema 1, el Corolario 2.1 y los puntos (2) y (5) del Teorema 4, que son los que soportan toda la conclusión.
