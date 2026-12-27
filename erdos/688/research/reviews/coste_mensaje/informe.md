# B-215 · Dictamen sobre el coste de comunicar las clases altas

Codex, revisión independiente de lectura_mensaje, 26 de diciembre de 2026. **Favorable a los §§1–5 de [prueba.md](../../packets/coste_mensaje/prueba.md), con las retiradas del §6.** El SHA-256 del texto que examino es `1accca8ede54b3e0cf8333ef64c994ba4514b5b489fdfe46d7578148c37358d6`. La prueba escrita es conjunta del productor Opus y el orquestador. El [informe inicial](../../packets/coste_mensaje/informe.md) está sustituido. El [control de producción](../../packets/coste_mensaje/verificar.py) es del orquestador.

Trabajé en la rama `r20/lectura_mensaje`, copia `eb06969bb62198426c649d2fefc6620d4feb8412`, versiones 51/7/89. Al inicio coincidía con `main` local, sin remoto y sin cambios. La reserva figura a partir de `7470458fc3dc9f38bc43719b4824509f8071b397`. Solo cambió el catálogo entre esa base y la copia. La clave de revisión es `38bbf5826daeb62221b2b33c644ee9080c2dc744022d03312d12c7375486a561`.

## 1. Qué se acepta

Sean $n$ entero creciente, $0<u<1$ fijo, $L=\log n$, $\ell=\log L$, $S=n/L$. En $P=(n^u,n/L]$ se elige una clase uniforme e independiente por primo, congelada en lo sucesivo. Para cada primo de $Q=(n/L,n]$ toda palabra prescribe una clase. Se cuenta en $[1,n]$ el tamaño de la unión nueva sobre las posiciones libres de $P$. Fijamos un libro no vacío $\mathcal B$ de a lo sumo $2^b$ palabras antes del sorteo. Sea $X_{\mathcal B}$ el mejor valor entre sus palabras tras el sorteo. Para cualquier entero $b=b_n\ge0$, defino
$$
 d=\min(1,\max(u,\log(\max(1,b))/L)),\qquad
 f_{n,b}=d\big(\ell+\gamma-J(u/d)\big).
$$
Aquí $\gamma$ es la constante de Euler, $J(w)=\int_0^1(1-r(c,w))\,dc/c$ y
$$
 r(c,w)=\max\{t\in[w,1]:cD(t\Vert w)\le1\},\qquad
 D(t\Vert w)=t\log(t/w)+(1-t)\log((1-t)/(1-w))
$$
con $r(c,1)=1$ y prolongación para $t=1$. Es la definición de la fuente por monotonía estricta de $D$ a la derecha de $w$. El caso de $c=0$ se prolonga por uno.

Para $u$ fijo existen $\eta_n,\delta_n\to0$, independientes de $b$ y del libro, tales que para cada $b$ y cada libro predeterminado
$$
 \mathbb E X_{\mathcal B}/S\le f_{n,b}+\eta_n,\qquad
 \Pr(X_{\mathcal B}/S>f_{n,b}+\eta_n)\le\delta_n .
$$
Por cada $b$ hay un libro predeterminado con $\mathbb E X_{\mathcal B}/S\ge f_{n,b}-\eta_n$ y $\Pr(X_{\mathcal B}/S<f_{n,b}-\eta_n)\le\delta_n$. Se admite cómputo sin límite. El resultado identifica $\max_{\mathcal B}\mathbb E X_{\mathcal B}$ a error $o(S)$. El libro inferior puede definirse por búsqueda finita con desempates lexicográficos. No se garantiza el mismo suceso para todos los libros.

**Ensayo y parada.** Busqué primero un primo con suficientes filas largas para el borrador pero con probabilidad de selección por sitio mucho mayor que $1/q$. Contrasté después el cambio de ley en dos filas, el umbral que toca uno y los dos extremos del coste en bits. El criterio fue localizar una falsación de (1) a escala $S$ o reconstruir ambas cotas con error uniforme $o(S)$. Encontré una falsación del paso retirado sobre filas escasas, resuelta por (5) en el texto vigente.

## 2. Reconstrucción por pasos

### 2.1. §2, sucesos pequeños y parejas

**Favorable.** Para $R\subseteq P$ determinista, sea $w=\prod_{p\in R}(1-1/p)\ge u/2$ eventualmente por Mertens. Denoto por $B_R$ el máximo de la unión nueva usando como libres los sitios no tocados por $R$. Fijados $k\le2(L+1)$ sitios distintos, sustituyo primo a primo la máscara de impactos por Bernoulli independientes de parámetro $1/p$ en esos sitios.

Condicionadas todas las otras máscaras, un indicador creciente en las libertades es máximo si este primo no toca nada. Si ese máximo es cero las medias coinciden en cero. En otro caso las dos medias son al menos $1-k/p$. Por tanto si la distancia de variación total entre máscaras es $\nu_p$, cada media es a lo sumo la otra multiplicada por $1+\nu_p/(1-k/p)$. El factor sigue valiendo al promediar las demás máscaras. En un primo que divide alguna diferencia se puede usar $\nu_p\le k/p$ por la masa común sin impactos. Hay a lo sumo $\binom{k}{2}/u$ primos así porque cada diferencia no nula tiene módulo menor que $n$. En los restantes la única masa positiva del exceso de la ley real sobre la independiente está en los impactos simples. Así
$$
 \nu_p=\frac{k}{p}\left(1-(1-1/p)^{k-1}\right)\le k(k-1)/p^2 .
$$
Multiplicar los factores da $1+O_u(L^3n^{-u})$ en ambos sentidos, sin dividir por la probabilidad final del suceso. El modelo sustituido deja libertades independientes de parámetro $w$. Este carácter relativo es esencial incluso si la probabilidad es del orden de $1/n$.

Dos filas distintas de un primo son disjuntas. Dos filas de primos diferentes de $Q$ comparten como máximo un sitio porque $qq'>n$. Si lo comparten, en el modelo independiente escribo $a_i,b_i$ para las probabilidades de los dos éxitos condicionadas al indicador común $i$. Son crecientes en $i$, y el resto es independiente. Con $\Pr(i=1)=w$,
$$
 \mathbb E(a_i b_i)\le b_1\mathbb E a_i\le \mathbb E a_i\,\mathbb E b_i/w .
$$
Para $w=1$ todo es determinista. La comparación anterior sirve para la intersección como un único suceso creciente.

### 2.2. §3, extremos, descarte y sumas

**Favorable.** Para $q\in Q$ escribo $m=\lfloor n/q\rfloor$, $M=\lceil n/q\rceil$, $s=n-mq$. Hay $s$ clases de longitud $m+1$ y $q-s$ de longitud $m$, usando representantes de $1$ a $q$. Se tiene $m<L$ y puede ocurrir $M>L$. Para cada $1\le j<L$, la condición $m\ge j$ es $q\le n/j$. Se suma sobre esos $j$ y se añade $|Q|$ descontando los divisores de $n$ en $Q$, a lo sumo uno. Esto prueba la identidad de (3), incluido $q=n$.

Uso como entrada clásica el teorema de los números primos $\pi(x)=\operatorname{Li}(x)+O_B(x/\log^B x)$ para cada $B$ fijo. En $n/(L+1)\le x\le n$ se tiene $\log x=L+O(1+\ell)$. El término armónico en (3) es $(\ell+\gamma)S+O(S(1+\ell)^2/L)$ y la sustracción repetida de $\pi(n/L)$ vale $(1+o(1))S$, cancelada por $|Q|$. Para $s<\tau q$, $\tau=L^{-1/4}$, el intervalo de descarte es $(n/(m+\tau),n/m]$. Su longitud es a lo sumo $\tau n/m^2$. Con $B=6$, multiplicar los errores de los dos extremos por $m+1$ y sumar cuesta $O(n/L^5)$. La integral cuesta en total $O(\tau S(1+\ell))$. Ambos costes son $o(S)$.

Para $m<L$ en un intervalo completo $(n/(m+1),n/m]$, la cuenta ponderada por $m+1$ es $S/m$ con error $O(S(1+\ell)/(mL)+n/L^6)$. El último intervalo truncado cuesta $O(S/L)$ por inclusión en el completo. El divisor posible solo resta una unidad al sumar $M$. Esto deja para (4) la suma $\sum_{m<L}(1-r(m/L,w))/m$ tras dividir por $S$. Si $c_0\log(2/u)<1$ y $0<c_0<1$, el integrando se anula para $c\le c_0$. Para $w\in[u/2,1]$ la raíz es continua incluso al llegar a uno, por monotonicidad y la condición de saturación. En $w$ cercano a uno se satura en todo $0<c\le1$. Se obtiene la suma de Riemann uniforme y, de paso, la continuidad uniforme de $J$.

### 2.3. §4, transición de la cola binomial

**Favorable, incluido $c\log(1/w)=1$.** Doy márgenes explícitos para evitar una elección de errores dependiente de $R$. En los primos retenidos $s\ge\tau q$ y $M=m+1$. Para $m<c_0L$ la probabilidad binomial de éxito pleno es $w^M$ y
$$
 s w^M\ge n L^{-5/4}(u/2)^{c_0L+1}.
$$
El exponente de $n$ es estrictamente positivo. Esto evita pagar siquiera una unidad por primo en este tramo abundante.

Para $m\ge c_0L$ pongo $c=m/L$, $\epsilon=L^{-1/4}$ y $k=\max(0,\lceil M(r-\epsilon)\rceil)$. Sea $p_q$ la probabilidad binomial de satisfacer el umbral correspondiente en cada tramo. Si $k\le Mw$, la cola contiene una moda y tiene masa $\ge1/(M+1)$. En particular se incluye $w=1$. Si $k>Mw$, entonces $w<k/M\le r-\epsilon/2$ eventualmente. Para $w\le a\le b\le1$ y $w<1$,
$$
 D(b\Vert w)-D(a\Vert w)\ge2(b-a)^2
$$
por $D'(a\Vert w)\ge0$ y $D''(t\Vert w)=1/(t(1-t))\ge4$, pasando al límite en uno. Como $cD(r\Vert w)\le1$, se obtiene
$$
 MD(k/M\Vert w)\le L+1/c_0-c_0\sqrt L/2 .
$$
La masa de $k$ a parámetro $k/M$ es al menos $1/(M+1)$ por ser una moda. Multiplicar por $\exp(-MD(k/M\Vert w))$ da la masa exacta a parámetro $w$. Por tanto $s p_q$ supera cualquier potencia fija de $L$ uniformemente. Si se prefiere un margen $\epsilon>0$ fijo como en la fuente, se reemplaza $\sqrt L$ por $\epsilon^2 L$, obteniendo la potencia positiva de $n$ allí indicada.

Si $r+\epsilon\le1$, necesariamente $r<1$, $cD(r\Vert w)=1$ y $MD(r+\epsilon\Vert w)\ge L+2c_0\sqrt L$. La desigualdad exponencial de Chernoff, optimizando la generatriz binomial $(1-w+we^t)^M$ para $t\ge0$, da el tope $\exp(-MD(r+\epsilon\Vert w))$ para la cola. En el extremo uno se obtiene por límite. Con la dominación de las filas cortas en el modelo independiente, la comparación relativa y la suma sobre $q\le n$ filas, el fallo individual por primo cuesta $O(\exp(-2c_0\sqrt L))$. Para $r+\epsilon>1$ basta la longitud de la fila. El coste agregado del margen y de los fallos es $o(S)$ por (3). Esta variante incluye todos los parámetros a la vez sin tomar un suceso común sobre $R$.

### 2.4. §4, segundo momento y cruce tras seleccionar

**Favorable a (5).** Con $\Delta=L^3n^{-u}$, el número $N_q$ de éxitos largos tiene media $\mu_q=(1+O_u(\Delta))s_qp_q$. Como dos de esas filas son disjuntas, $\mathbb E[N_q(N_q-1)]\le(1+O_u(\Delta))s_q(s_q-1)p_q^2$. Basta $\operatorname{Var}(N_q)/\mu_q^2\ll_u1/\mu_q+\Delta$. Al omitir $N_q<\mu_q/2$ el déficit esperado es $o(S)$ tras sumar el coste de longitud por Chebyshev y (3).

Sea $H_q(x)$ el indicador de que la fila de $x$ es larga y exitosa. Dado el prefijo, la probabilidad de que dos filas elegidas contengan $x$ es
$$
 \frac{H_q(x)H_{q'}(x)}{N_qN_{q'}}\,1_{\{2N_q\ge\mu_q,\ 2N_{q'}\ge\mu_{q'}\}},
$$
con valor cero si alguno se omite. La independencia usada aquí es la de los dos sorteos auxiliares una vez observado el prefijo. Se acota el inverso de los denominadores y después se quita la restricción. Al promediar queda a lo sumo
$$
 \frac{4\mathbb E[H_q(x)H_{q'}(x)]}{\mu_q\mu_{q'}}
 \ll_u\frac1{s_qs_{q'}}\le\frac1{\tau^2qq'}\cdot O_u(1).
$$
No se condiciona la ley del prefijo al éxito de la fila de $x$. Por suma parcial del teorema de los números primos $\sum_Q 1/q=O((1+\ell)/L)$. Los cruces esperados cuestan $O_u(n(1+\ell)^2/L^{3/2})=o(S)$. En grado $j$ la desigualdad $1_{j>0}\ge j-\binom j2$ permite restar todas las parejas, aun en una coincidencia múltiple. Completar con cualquier clase los primos omitidos solo puede aumentar la unión nueva. El máximo determinista domina la media de la selección auxiliar. En sentido contrario lo domina la suma de máximos individuales. Así resulta (2).

**Falsación del paso retirado.** Para cada primo $q$ grande tomo $n=q+\lceil q/(\log q)^2\rceil$. Entonces $q\in Q$, $m=1$, $s_q\sim q/L^2$ y $s_q\ge n/L^3$ como exigía el borrador. Con $R=P$ la fila larga de $1$ es $\{1,1+q\}$ y está libre con probabilidad $\prod_{p\in P}(1-2/p)=u^2+o(1)$, pues $p\ne q$. Por el segundo momento anterior, válido aquí porque $s_q w^2\to\infty$, la probabilidad de descartar por pocos éxitos es $o(1)$. Al elegir uniformemente una fila larga libre, la probabilidad de seleccionar la de $1$ es al menos $(u^2-o(1))/s_q$. Multiplicada por $q$ diverge. El requisito $s_q\ge\tau q$ de la versión vigente excluye este ejemplo y (5) paga explícitamente $\tau^{-2}$ en los retenidos.

### 2.5. §5, información y desviaciones

**Favorable para toda sucesión de presupuestos.** Cambiar la etiqueta de $p$ mueve a lo sumo $2\lceil n/p\rceil$ sitios en el conjunto libre. La misma cota de diferencia vale al maximizar sobre cualquier familia fija porque se puede comparar la palabra ganadora en ambos conjuntos. En $p>y\ge2$ la suma de cuadrados es $\le16n^2\sum_{j>y}j^{-2}\ll n^2/y$. Al revelar etiquetas independientes, cada incremento de la martingala de medias condicionales tiene rango de longitud a lo sumo esa diferencia individual. La cota exponencial de Hoeffding para cada incremento, seguida de optimización, da fallo $\le2\exp(-c'y/L^4)$ a tolerancia $S/L$ con $c'>0$ absoluto. Para $B_R$ se toma $y=n^u$. Si no hay etiquetas aleatorias el error es cero.

Sea $B=\max(1,b)$ y $y_-=B/L^6$, $y_+=BL^6$. Para calcular productos, trunco cada $y$ a $Y\in[n^u,n/L]$. Escribo $R=P\cap(1,Y]$, $w$ su supervivencia y $v$ la de los restantes. La proyección de $\log y/L$ a $[u,1-\ell/L]$ difiere de $d$ en a lo sumo $7\ell/L$ eventualmente. La suma parcial del mismo teorema de los números primos da $\sum_{x<p\le t}1/p=\log(\log t/\log x)+O(1/\log x)$ uniformemente para $t\ge x\ge n^u$. Los términos de orden $p^{-2}$ suman $O(n^{-u})$. Así
$$
 v=\frac{\log Y}{L-\ell}+O_u(1/L)=d+O_u(\ell/L),\qquad
 w=\frac{uL}{\log Y}+O_u(1/L)=u/d+O_u(\ell/L).
$$
Se permiten los dos extremos y los productos vacíos. La corrección por el factor $\ell$ cuesta $O_u(\ell^2/L)=o(1)$ y para $J$ basta continuidad uniforme. De (2) se deduce $v\mathbb E B_R/S=f_{n,b}+o(1)$ en ambos cortes.

* **Inferior.** En $y_-$ un vector de clases reveladas determina una palabra que maximiza la unión en sus huecos. Si $R$ es vacío se necesita una sola. En otro caso $b\ge1$ y la cantidad de vectores es a lo sumo $n^{y_-}$, con $\lceil y_-\log_2 n\rceil\le b$ eventualmente. Este libro está fijado de antemano. Condicionada la parte transmitida, cada punto de la unión nueva sobrevive a los primos ocultos con probabilidad $v$. Por linealidad la media de esa palabra es $vB_R$. Se aplica concentración a $B_R$ y, condicionando, a dicha palabra en las etiquetas ocultas. La palabra que elige el mejor mensaje puede mejorarla.
* **Superior.** En $y_+$ revelo gratis $R$. Cada palabra del libro ya fijado tiene media condicional a lo sumo $vB_R$. Los primos ocultos cumplen $p>y_+$ incluso si $y_+<n^u$. Si hay alguno, la unión sobre el libro cuesta a lo sumo $2\exp(b\log 2-c'BL^2)=o(L^{-2})$ uniformemente, incluso si $b=0$. Si $y_+>n/L$ no queda ninguno y no es preciso unir sucesos. De nuevo $B_R$ se concentra. Como todos los valores están entre cero y $n$, estos fallos cuestan $o(S)$ también en esperanza.

La prueba admite libros con palabras arbitrarias y mensajes calculados tras observar todas las clases de $P$. No autoriza construir el libro después. Si el suceso superior fuese común a todos los libros unipersonales, se aplicaría al máximo completo que, por (2) para $R=P$, supera el valor de cero bits en $((1-u)\ell+O_u(1))S$ con alta probabilidad. El valor a información completa es el de $d=1$, sin exigir que el libro enumere todas las asignaciones de $Q$.

### 2.6. §§1 y 6, parámetros y significado

**Favorable en el alcance corregido.** En $b=0$, $d=u$, $J(1)=0$. Para $b=\lfloor n^{1-a/\ell}\rfloor$ con $a>0$ fijo, $d=1-a/\ell+o(1/\ell)$, $b/(n/L^2)\to0$ y $J(u/d)\to J(u)$. La pérdida frente a la mejor continuación del mismo prefijo es al menos $(a-o(1))S$ para cualquier libro predeterminado y $(a+o(1))S$ para el libro construido, en esperanza y con alta probabilidad. Para $d$ fijo hay que conservar $J(u/d)$. Por ejemplo con $u=1/4$ y $d=3/4$, $u/d=1/3<1/e$ y $0<J(1/3)<J(1/4)$. La desigualdad estricta sale de $\partial_w D(t\Vert w)=(w-t)/(w(1-w))<0$ para $w<t$ y de la existencia de un intervalo de $c$ con la raíz sin saturar. La aproximación proporcional del primer texto no conserva aquí la constante.

En particular el error óptimo de comunicación es $o(S)$ en este modelo exactamente cuando $(1-d)\ell\to0$. Si $d$ no tiende a uno, una subsucesión pierde una fracción fija del término en $\ell$. Si tiende a uno, la pérdida normalizada es $(1-d)\ell+o(1)$ por continuidad. Para $a>0$ fijo se deduce también que ningún libro de ese presupuesto puede garantizar error $o(S)$ para **todos** los prefijos, pues ya falla en probabilidad para uno aleatorio. Esto no señala un mismo prefijo adverso para todos los libros.

## 3. Comparación y alcance para el #688

* [B-212](../../packets/prueba_extremo/completo.md), con las [correcciones](../../packets/prueba_extremo/nota.md), usa marcas independientes de la configuración, clases altas visibles y una consulta de ausencia por primo. Puede contar el mismo sitio varias veces. B-215 cambia la distribución inferior, permite un índice elegido después de ver las etiquetas y mide la unión simultánea de las clases altas. El descuento de cruces es el paso que hacía falta para esa unión.
* [B-200](../../packets/sustitucion/alcance.md) y [B-206](../../packets/precision_alta/alcance.md) tienen pesos comunes y palabras que pueden depender del perfil. En [B-206 §6](../../packets/precision_alta/informe.md) se fijan las clases altas de un óptimo y se aproxima la parte inferior, con la cola superior libre y un extremo distinto. B-215 trata la continuación de un prefijo congelado sin comunicar al decodificador sus huecos como dato común. No invalida sus garantías.
* En [B-119](../../packets/reparar/informe.md) y [RepairLimit](../../../RepairLimit.lean) se necesita tratar todas las asignaciones para excluir pocos huecos. Aquí el prefijo deja $(u+o(1))n$ huecos con alta probabilidad por su esperanza y las mismas diferencias acotadas. Las clases de $Q$ aportan a lo sumo $(\ell+\gamma+o(1))S=o(n)$. El óptimo conjunto del problema original podría usar prefijos excepcionales. El dictamen no modifica $1/e$ ni responde a ninguna de las dos preguntas.

La [nota separada](frontera.md) plantea el contraste para $K\sim\kappa L^A$ en la frontera $n/K$. El primer ensayo pendiente es validar (II) de esa nota para $K=L^2$ con $w\to1$ y $m/L$ sin cota fija, antes de usar su constante para el corte binario de B-206. Esa nota requiere revisión propia.

## 4. Evidencia y reproducibilidad

Leí íntegros el texto sometido a examen, el anterior, el código de producción, los seis antecedentes de la ficha y los informes de B-200, B-206 y B-119. Cotejé las instrucciones, el estado, el obstáculo, los relevos y los antecedentes pertinentes del diario y de los intentos. El resto del proyecto se consultó selectivamente. La prueba de B-215 usa entradas clásicas de teoría de primos y probabilidad en las formas indicadas arriba. Los otros paquetes sitúan la pregunta y la reparación. No ejecuté Lean, no reaudité la cadena formal y no consulté bibliografía externa.

Los SHA-256 de las cuatro fuentes inmediatas de producción y las seis fuentes de la ficha son los siguientes.

~~~text
1accca8ede54b3e0cf8333ef64c994ba4514b5b489fdfe46d7578148c37358d6  research/packets/coste_mensaje/prueba.md
5a77e941762b2b6ba0fa38fa45f6289aeb18d49374196f87f10289f87ac6798b  research/packets/coste_mensaje/informe.md
8a833d9a19168275e6e7a1d36c8ec9e074be32e7067ab57e154fe06ca99d44e3  research/packets/coste_mensaje/informe.sha256
8edc5487b21780a4bb3fc540a7c5445e5e77a31a382db97ef2dc5eb31492142c  research/packets/coste_mensaje/verificar.py
dc0d29355af52e0e2d9db9e6d44f0f49b5c78ad815fcb23fb820c69e6e23d3d9  research/packets/prueba_extremo/completo.md
7d4dece9f06e02bebd0f195a01ac36e8393bdf97bf7d6723ae0c87e5627aff97  research/packets/prueba_extremo/nota.md
e4b3990199cb0cecfcf78b2d619531f66840893770b35f5dc7a4740bebf70709  research/packets/prueba_extremo/verificar.py
cd69eee4a32738881739b254981e1fa823c4ad400f3d0e34e7506c98086b234d  research/packets/precision_alta/alcance.md
ef7ee9f4433cdf83aba22bec5550cbc9349b2fb81a79883d096ce98f160f65e9  research/packets/sustitucion/alcance.md
ef2e447dff201ea5c05a95eaee8fd4c19c5a2fa2dc1b1dcf8d5aafa748d749e6  RepairLimit.lean
~~~

Con Python 3.12.14 reproduje estas órdenes desde la raíz de la copia. Para los seis programas comparé también los códigos de salida, la salida de error y la identidad de la salida ordinaria con y sin optimización.

~~~sh
sha256sum --check research/packets/coste_mensaje/informe.sha256
for f in research/packets/{coste_mensaje,prueba_extremo,precision_alta,sustitucion}/verificar.py \
         research/reviews/precision_alta/contraste.py research/reviews/coste_mensaje/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/coste_mensaje/control.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

**Resultados.** Todos dieron 0 y `CONTROL_OK` en las pruebas normales, 10 y `VIOLATION:` en las mutaciones, sin errores por el otro canal ni diferencias al optimizar.

* El verificador de producción reprodujo su recibo, SHA-256 de salida `e36573bb75c92dc05d154beae8d4df3f429e398ea354706fb6f489336a41632f`. Hubo 246 redondeos, 100 umbrales, seis separaciones estrictas y 38 930 puntuaciones. El mutante omite el descuento del divisor en $n=5$.
* El de B-212 reprodujo $4/7$ y $123/115$ y detectó el error de residuos compartidos en $q=23$. El de B-206 dio 144 identidades, 625 combinaciones y siete contrastes de parámetros. El complementario dio 384 conteos, 8190 rangos y 245 comparaciones con 31 fallos de la elección ávida. Sus mutaciones reutilizan una muestra o quitan las correcciones de la propia etiqueta y del tope. B-200 dio 336, 220 y 150 casos y variación $-3/44$. Sin parejas exigiría $15/16\ge3/2$.
* El [control independiente de esta revisión](control.py), SHA-256 `8ea807c9ac78975c322ccf7c8f4212c96521ae668f6a5ab1b44da30bc042d288`, usa enteros y fracciones. Las salidas exactas son

~~~text
CONTROL_OK colisiones (3140, 1054, 1472, '25/273') sustitución (192, 6, 3, 36) binomiales (1375, 144) libros por seis prefijos [[8, 10, 12, 12], [8, 11, 12, 12], [8, 12, 12, 12], [12, 15, 18, 19], [12, 16, 20, 20]]
VIOLATION: filas largas 60 59 53 1 25/273 > 23296/13930785
~~~

En $n=60,67$, $u=2/5$, enumero cada uno de los $7\cdot11\cdot13=1001$ prefijos y una selección de pares de primos altos. Para cada par, sitio y dos reglas de umbral calculo por fracciones la probabilidad tras truncar por $N_q\ge\mu_q/2$. Se contrastan los 3140 valores con la primera desigualdad de (5), incluyendo deliberadamente filas escasas anteriores al descarte determinista. Hay 1054 probabilidades positivas y 1472 omisiones por pocos éxitos, contadas por primo, prefijo y regla. En $n=60$, $q=59$, $q'=53$, sitio 1 y umbral de libertad total, hay una y siete filas largas respectivamente. Sustituir $s_q$ por $q$ en el denominador de la media, conservando la tasa de éxito de las largas, produce la desigualdad falsa impresa arriba.

Aparte, con $R=\{11,13\}$ y seis parejas de filas se contrastan 192 intersecciones de umbrales con la cota relativa de §2.1, incluidas probabilidades nulas. En tres parejas hay un sitio común. En 36 ensayos la conjunta en el modelo independiente de sitios supera el producto de las marginales de las filas. Los 1375 ensayos binomiales usan directamente $\exp(-MD(k/M\Vert w))$ como racional. En 144 casos con $w=1/h$ y $n=h^m-1,h^m,h^m+1$ se prueba el contacto de la malla de tipos con uno, sin sustituir $m$ por $M=m+1$ en $c$.

Finalmente, en $8\le n\le12$, $u=1/4$, se usan las bandas completas. Para cada subconjunto de las seis configuraciones de $P=\{2,3\}$ hallo la máxima suma con una palabra común. Para añadir un bit maximizo la suma de dos de esos óptimos sobre todas las biparticiones, permitiendo una parte vacía. Esto enumera implícitamente todos los codificadores y decodificadores porque el primer bit elige una de las dos partes. El caso de un bit se coteja además enumerando pares de palabras. Para $n=11$ los máximos esperados con $0,1,2,3$ bits son $12/6,15/6,18/6,19/6$. La última columna permite comunicar todo el prefijo. Los ensayos son finitos y no certifican el límite.

**Cierre local.** La inspección estática del programa propio pasó sin errores ni avisos. El manifiesto de producción coincidió. En el cotejo de las 19:51 UTC la referencia local `main` era `51225a7727a88ca22b76847199e6b9939d1782f7`, versiones 52/7/89. Comprobé los SHA-256 de las seis fuentes y las seis evidencias del relevo de productor en la base de la reserva, la copia y dicha referencia. Son idénticos. En esa referencia se añadió el contraste independiente de B-212. Lo leí mediante `git show` y lo ejecuté por entrada estándar en los cuatro modos anteriores. Dio cinco casos y tres contactos, con falsación $439/700>3133013/5000000$ en $q=131$. La prueba vigente de B-215 no depende de este contraste adicional.

La revisión de diferencias no produjo diagnósticos de espacios. El control público de la copia dio «2039 archivos, 383 módulos, 201 lemas y objetivos, 74 investigaciones y 5 reservas. Control local OK.». Dejo la integración y cualquier decisión de estado al orquestador.
