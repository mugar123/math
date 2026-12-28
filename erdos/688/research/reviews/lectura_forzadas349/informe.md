# B-349 · Dictamen sobre las muestras que fuerzan pérdida

**Favorable con una exclusión y una corrección.** En el [informe de autor](../../packets/muestras_forzadas/informe.md) la línea 282 usa una desigualdad puntual falsa. **Dejaría fuera (18) para perfiles y estados arbitrarios.** En el §2 de esta lectura reconstruyo (17) con el perfil cero, incluso sin su factor cuatro. Recupero también la proporción de perfiles de prueba y justifico el uso de una cota inferior en §4.2. Con esa sustitución son válidas las demás conclusiones de §§1–9, incluidos (19b), (20) y (24), en sus dominios.

El resultado separa dos preguntas. Se consigue pérdida positiva para todo relleno de ciertas muestras muy concentradas. Esas muestras cuestan demasiada probabilidad para aplicar el criterio de recuperación. **Sigue abierta (12) y la cota general permanece en $1/e$.** Esta es una revisión matemática escrita, sin cambio de estado ni comprobación en Lean.

## 1. Fuente y encargo

Codex, lector independiente `lectura_forzadas349`, lote 252 del 28 de diciembre de 2026 UTC. Autor del paquete `muestras_forzadas`, Codex del lote 248. Revisión de autor `c7beb93d0de9cb3f6eb88a1b6b4f06f356c94c5e`, base de reserva del lector `0dd9b4908dba2dd89a449843608f7bb0f11bb881`, copia `r20/lectura_forzadas349` en `36d682e24045613618fa28e206f4dffb2b2803e7`, versiones 148/15/313, sin remoto. La reserva de lectura solo modifica el catálogo.

| Fuente cotejada | SHA-256 |
|---|---|
| [B-349 §§1–9](../../packets/muestras_forzadas/informe.md) | `cb3fcfb35f087ebfa08d44067bd5a7ccf8f8f86d552e805577ff9c14e14fc618` |
| [Control de autor](../../packets/muestras_forzadas/verificar.py) | `dbbfe085652627cc7dce8fa9195919f591a7791471c60c73e7dd24e1b332ade8` |
| [B-346 §§1–10](../../packets/etiquetas_previas/informe.md) | `fb0a9ba79268a44099650767059fcedd39232e7741ee4616274d6e69dc7acda0` |
| [Lectura de B-346 y anexos A y B](../lectura_previas346/informe.md) | `d65af2e2e15b134b88f3b7b4ef6ef506248284c56cbfaa741236e420c566b2ef` |
| [B-197](../../packets/penalizacion/informe.md) y [precisión de su dictamen](../penalizacion/precision.md) | `40e289824d774c18b8393d0caf386fe15dc535fe3f1cf02456d581c67f4aa71b` y `f37bd34a2e82dbd997487dea1dc15785a21b6da0fd97bcea73a70a37822d196c` |
| [B-199 §§3–4.4](../../packets/comun_precio/informe.md) | `b24c465e3c84252ff6dc64d4c35ca1decc51d8972c6cf91bec87f2aff92bb4c0` |
| [B-190 §§1–4](../../packets/recuperacion/informe.md) | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |

Coinciden los dos archivos de autor con la revisión de origen, las siete huellas de la ficha B-349 y las 21 entradas de §9.1 contrastando el estado y el catálogo históricos en la copia de autor `06b174aab2d3ba0a21a0b798e5f66e494070f4bb` (147/15/309). En esta copia de lectura los SHA-256 de [STATE](../../../docs/STATE.md) y del [catálogo](../../../docs/research/priority-state.json) son `b87bf9f9c0658f719c785a0828b44d132360ae6dbdad1a485540a6e50dc38c05` y `dffd740cdafa99b22834a2d01783a25e79caa4c52c1e0b2f54816b3b73a8b48f`, respectivamente. Revisé los alcances de las fuentes, los relevos y la evidencia. La consulta del diario, la tabla histórica y [B-345 §§1–3](../../packets/semilla_global/informe.md) fue dirigida a los antecedentes del muestreo. B-345 solo da contexto.

**Pregunta comprobada.** Para $1/e<u<v\le1/2$ fijos tomo todos los primos $P$ de $(n^u,n^v]$, $I=[1,n]\cap\mathbb Z$, $E$ la media en $I$, $Q=\max P$, $N=|P|$, $s=\sum_P1/q$, $s_0=\log(v/u)$, $S_2=\sum_{p\ne q}1/(pq)$, $U=N^2/n$. Cada perfil $D$ elige una clase por primo. Sus aciertos en $x$ son $X_q$, su grado $d=\sum X_q$, su pérdida $w_D=E g(d)$ con $g(d)=(d-1)_+$ y el mínimo libre es $w_*$. En una ley producto de estado $z$ llamo $b'$ al grado aleatorio, $c$ a los aciertos comunes en la misma etiqueta, $f_q=z_{q,x\bmod q}$ e $Y=\sum_q f_q$. Todas las pérdidas se normalizan por $n$.

Se cruzan dos listas de $M=mT$ puestos, $m=\lceil\sqrt{Q^3/n}\rceil$, $L=\lceil\log_2 n\rceil$, $T=L^3$. La frecuencia $a_e$ de cada producto $e=pr$, $p\ne r$, incluye ambas orientaciones sobre $M^2$. Las diagonales siguen en el denominador. El primer ensayo fue buscar la pérdida de un factor de grado al pasar del pago a las derivadas y comparar el primer estado con una trayectoria realmente alcanzada. Para cerrar la lectura se exigió reconstruir las implicaciones hacia el mínimo y el #688 o aislar el primer fallo y comprobar qué parte se conserva.

Usaré que $s=s_0+O(1/L)<1/2$ eventualmente, $Q\asymp n^v$, $N\asymp n^v/L$, $U=O(L^{-2})$ y $S_2=s^2+O(n^{-u})$. Los pisos del binomio central dan $\psi(2a)-\psi(a)\le\log\binom{2a}a\le\psi(2a)$, donde $\psi$ cuenta potencias con peso $\log p$. El máximo de los $2a+1$ coeficientes es al menos $4^a/(2a+1)$. Sumando la primera cota en potencias de dos y usando la segunda se obtiene $\psi(t)\asymp t$. Retirar potencias de orden mayor cuesta $O(\sqrt t\log^2 t)$, suficiente para las cotas del número y el máximo de primos. En $\log\lfloor t\rfloor!$ retirar los pisos cuesta $O(\psi(t))$, y tras dividir por $t$ las potencias superiores pesan $O(1)$. De $\sum_{p\le t}\log(p)/p=\log t+O(1)$ sale la fórmula de $s$ por sumación parcial. El resto chino da errores de a lo sumo $1/n$ por clase o pareja de etiquetas distintas. En particular $C_D=E d(d-1)$, $E\mathbb E_z b'(b'-1)$ y $E\mathbb E_z(db'-c)$ distan de $S_2$ a lo sumo $U$. La diagonal se retira completa. Una terna de primos distintos tiene a lo sumo un sitio común porque $3u>1$.


Con las notaciones del autor, $K=\sum_{a_e>0}\lceil n/e\rceil$ y $B(\omega)=\sum_{a_e>0}\min(a_e,(4+s)n/(e(N-2)))$. Para una palabra de etiquetas con respuestas, $F_\iota$ es $s^2pr$ por el indicador de la intersección registrada, cero si $p=r$, y $y_\iota$ suma los $f_q$ ajenos a ambas etiquetas. La barra denota media en los pares de puestos y $F=\overline{F_\iota}$. Al contrastar con las respuestas literales de $D$, el pago y su desviación son
$$
 H_\omega(z,D)=E\overline{F_\iota\big(1/2+\min(1/2,(d-2-y_\iota)a(y_\iota))\big)},\qquad
 Z_D=\left(\sup_z(V_D(z)-H_\omega(z,D))\right)_++(s^2/2)\overline{pr/n}.
$$
Aquí $a$ interpola las pendientes de B de B-346 como en §3.2 de esta lectura y $V_D$ se define en §2. Para una ley de muestras independiente del perfil, $\beta_n(t)=\sup_D\Pr_\omega(Z_D>t)$ tiene el supremo **fuera** de la probabilidad.

## 2. El fallo en §6.1 y cómo recuperar (17)

Escribo $j(d,b',c)=g(d)k_d[d(d-2-b')+2c]$, $J_D=E\mathbb E_z j$, $V_D=C_D/2+J_D$ con las pendientes de §3. La prueba de (18) pasa de $g(d)k_d/d\le1/8$ a $j\ge-(db'-c)/8$. Ese paso pierde un factor $d$. Para $(d,b',c)=(2,1,0)$ se tiene
$$
     j=-1/2<-1/4=-(db'-c)/8 .
$$
En $n=169$, $u=0.37$, $v=1/2$ los primos son $7,11,13$. Tomo $D$ todo cero y el estado vértice de restos $(1,1,12)$. En $x=77$ se da exactamente esa terna. El mismo fallo local existe en tamaños grandes tomando $x=pr\le n$ en el perfil cero y haciendo que el otro perfil acierte allí solo en un tercer primo. **El ejemplo refuta el paso puntual. La desigualdad promediada (18) en toda su generalidad queda sin justificar.**

### 2.1. Cota suficiente para todos los estados

Para cualquier $d,b',c$ admisibles vale
$$
 j+\frac{db'-c}4+\frac{b'(b'-1)}{12}\ge0,
 \qquad V_D(z)\ge\frac{S_2-5U}{6}. \tag{R1}
$$
La segunda se sigue de la primera por los tres recuentos de §1. Para la primera los grados $d=0,1$ son inmediatos. En $d\ge2$ el coeficiente de $c$ es $2(d-1)k_d-1/4>0$, basta $c=0$. En $d=2$ queda $b'(b'-1)/12$ y en $d=3$ queda $((b'-2)^2+8)/12$. Para $d\ge4$ solo hay que estudiar $b'>d-2$. Como $(d-1)k_d\le1/2$, el lado izquierdo multiplicado por 48 es al menos
$$
      (2b'-3d-1)^2+15d^2-54d-1>0 .
$$
Esto da $V_D\ge0$ eventualmente donde se menciona en §4.2. Para acotar el fallo del supremo con parte positiva bastaba ya $V_D\le C_D\le2$. Esta cota superior viene de $db'\ge2c$ si $d\ge2$ y $(d-2)k_d\le1/2$.

### 2.2. Un perfil fijo basta para (17)

El perfil $\mathbf0$ tiene $d\le2$ en todo $I$. En $d=2$ se tiene $j=-(b'-c)/2\ge-(db'-c)/4$, de modo que $V_{\mathbf0}(z)\ge(S_2-3U)/4$ para todo $z$. Con las respuestas literales de este perfil, el primer estado $z^\nu$ de (3) satisface
$$
 H_\omega(z^\nu,\mathbf0)
 \le s^2\sum_{e:a_e>0}\min\left(\frac{a_e}2,\frac{\lfloor n/e\rfloor}{N-2}\right)
 \le \frac{s^2}2 B(\omega). \tag{R2}
$$
En efecto $1/2-ya(y)\le1/(2+y)\le1/2$ y cada sitio del producto $e$ pesa $s^2a_e e/n\le A\nu(x)\le s^2\nu(x)$, donde $A=EF$. Usar $y\ge(N-2)\nu(x)$ da el segundo tope, y contar los múltiplos de $e$ da el primero. Si $A=0$ no hay contribución. La última comparación se hace producto por producto con (1), pues $4+s>2$.

Así, para constantes $a<1/2$ y $0<t<1/4-a/2$, eventualmente
$$
 \{B(\omega)\le a\}\subseteq\{Z_{\mathbf0}(\omega)>t s^2\}.
$$
Sirve aun calculando $Z$ con el solo estado inicial, ya que el sumando de redondeo en (6) es no negativo. En (17) se puede usar factor **uno** para $a=1/4$, $t=1/32$, incluso para $a\le3/8$ con esa tolerancia. La misma conclusión vale para $a<3/8$ y la tolerancia $\epsilon$ del autor con $a<3/8-2\epsilon$.

### 2.3. Por qué también se conserva la proporción de perfiles de prueba

Para (19) fijo $\omega$ y elijo clases uniformes independientes, una por primo, coherentes en las repeticiones. La media del número de sitios de $e$ es $n/e$, lo que da la contribución $\le s^2a_e$. Para la otra cota, el paréntesis de (6) está acotado por $(d+2)/(2(N-2)\nu(x))$ en cada sitio activo, por (2). Sustituyo antes de condicionar $s^2a_e e/n\le A\nu(x)\le2s^2\nu(x)$. Dadas las dos clases incidentes en $x$, el grado medio más dos es $4+s-1/p-1/r$. Sumando y tomando el mínimo **de ambas cotas de esperanza para cada producto** se obtiene $\mathbb E_D H_\omega(z^\nu,D)\le s^2 B(\omega)$.

Para conservar la conclusión de Markov del autor introduzco $f(d)=d(d-1)k_d$ en este párrafo. Es creciente con incrementos a lo sumo uno. Sus valores hasta cuatro son $0,0,1/2,1,14/9$ y desde cuatro vale $d/2-d/(d-1)^2$. Como $k$ decrece desde dos,
$$
 g(d)k_d(d-2X_q)\le f(d-X_q),\qquad
 A_{q,j}=q E[X_{q,j}f(d-X_q)] .
$$
Cuando $X_q=0$ hay igualdad y en $d\le2$ con $X_q=1$ ambos miembros son cero. Por tanto
$$
 V_D(z)\ge C_D/2-\sum_{q,j}(z_{q,j}/q)A_{q,j}\ge C_D/2-s\max_{q,j}A_{q,j}.
 \tag{R3}
$$
Se ha descartado solo la parte no negativa $g(d)k_d d(d-2)$. Para $D$ aleatorio como en (19), $f(t)\le t(t-1)/4$ y la media de $A_{q,j}$ es $\le(1+q/n)s^2/4$ por independencia fuera de $q$. Cambiar la clase de $q$ cuesta cero. Cambiar la de $p\ne q$ afecta a lo sumo dos intersecciones, con recorrido $\le 2q(1/(pq)+1/n)\le4/p$. La suma de los cuadrados de los recorridos es $\le16s n^{-u}$. Por el argumento exponencial de §3.1 más abajo, para cada $\delta>0$ fijo,
$$
  \Pr_D\left\{\max_{q,j} A_{q,j}>s^2/4+\delta\right\}
    \le n\exp(-\Omega_\delta(n^u)).
$$
Hay $\le n$ consultas y $q/n=o(1)$ uniformemente. Tomando $\delta=s_0(1-2s_0)/16$ en (R3) queda $V_D\ge (3S_2-5U)/8$ eventualmente salvo esa excepción, simultáneamente para todo $z$. Queda así acreditada (18) **para casi todos los perfiles uniformes**.

Si $B\le1/4$ y $Z_D\le s^2/32$, fuera de la excepción se necesita $H_\omega\ge65s^2/192$ para $n$ grande, pues $3/8-1/32=66/192$. Por (19) esa probabilidad es $\le48/65$. Al sumar la excepción sigue siendo menor que $3/4$ eventualmente. Esto da al menos $1/4$ de perfiles con fallo en cada muestra en cuestión. Para $0<a<3/8$ y $a<3/8-2\epsilon$ se puede intercalar $3/8-3\epsilon/2$ como umbral del pago dividido por $s^2$. Queda margen para absorber la excepción y dar el factor declarado. Si $a=0$ todas las parejas son diagonales y el estado uniforme da $V_D\ge(1/2-s/4)C_D$ para todos los perfiles. Promediar en las muestras y fijar un perfil previo respeta el supremo exterior de $\beta_n$. No se utiliza una distribución sobre los rellenos en el mínimo de (12).


## 3. Lo que se conserva de B-346 y lo que cambia

### 3.1. Los dos anexos de su lectura

He cotejado los anexos A y B con los §§2–6 y 9 de B-346. Con $\rho=1/L$, se mantienen los bloques originales de dos listas independientes de $m$ extracciones cada uno con ley $\mu(q)=1/(sq)$ y la actualización por pesos. Se fija un perfil antes de extraerlos. En el anexo A se fija también un guion de sustituciones antes de condicionar por el pasado.

En los sitios de una pareja literal distinta hay $d-2$ aciertos de otras etiquetas. El recorte por $2/d$ acota la suma de pagos ponderados de las clases verdaderas por cuatro y la predicción por dos, por pareja. Para el segundo momento de un pago recortado de una etiqueta, el tope de una celda es $2m^2$ por unicidad triple, y el de su media condicionada en un lado es cuatro al cancelar la ley del otro primo y usar $pq\le n$. Si su media es $\alpha\le4$, el cuadrado de la media empírica tiene esperanza $\le\alpha^2+8\alpha/m+2\alpha\le56$. Se separan índices disjuntos, uno compartido y ambos compartidos.

Con $l_c(z)=L\log(1+(z-c)/L)$ y $0\le c\le3$, para $L\ge8$ la derivada está entre cero y dos y $l_c(z)\ge z-c-(z-c)^2/L$. El coste es $\le(56+9+1)/L$ contando el piso del precio. Un cambio de un dato original con historia fija tiene recorrido $\le(2\cdot 2\cdot4+2)/m=18/m$. Para una variable de recorrido $a$, la segunda derivada del logaritmo del momento exponencial es la varianza bajo inclinación, $\le a^2/4$. Integrando dos veces para la variable centrada se obtiene $\le h^2a^2/8$. Exponiendo sucesivamente los $2m$ datos y condicionando por cada historia queda $81h^2/m$ por ronda. Markov con $h=m\eta/162$ cuesta $\exp(-M\eta^2/324)$.

En la trayectoria recibida, al comparar las clases verdaderas con la suma de los pesos de su primo, el coste inicial es $(L/T)\sum_q(\log q)/q\le1/L$. Eliminar contribuciones tocadas cuesta $8H/M$ en los logaritmos y $2H/M$ en la predicción para $H$ sustituciones. Las contribuciones nuevas de los pagos son no negativas. Hay $\le(1+2M\sum q)^H\le e^{4HL}$ guiones. Tomar $\eta=18\sqrt{(4HL+\log(2/p_n))/M}$ permite elegir el guion tras ver todos los datos con fallo $\le p_n/2$. El error en (9) de B-346 es $67/L+\eta+10H/M=o(1)$ si $H=o(mL^2)$ y $\log(1/p_n)=o(M)$. El recorte no perjudica la cota lineal de su (8). Si $k_{2+\lfloor y\rfloor}>2/d$, con $j=2+\lfloor y\rfloor$ se tiene $d>2j$ y $(d-2)(2/d-k_d)\ge1-2/d>1-1/j>y k_j$. En otro caso basta la monotonía.

En B se conserva el factor de (10) de B-349. En C comprobé los dos certificados de B-199 §4.4 con las filas **modificadas** de $d=4,5$. Para $d=2,\ldots,10$, la diferencia de (5) de B-199, con cada precio, es creciente en $b'$ desde once. En efecto el incremento es al menos $a_d-\sum_j r_{dj}/((j+1)(j+2))-d/132\ge0$. En la fila ajustada de cinco resulta $23/600>5/132$. Los 537 casos por precio hasta once dan los mínimos escritos. Desde $d=11$, con $x=d-c$, basta minimizar $A_i x(x-1)-x/2$ en 5 y 4 respectivamente, pues $K_i-1>4/45$. Los grados cero y uno se comprueban directamente.

Para no perder la ley producto, en cada ronda se desarrolla $\sum_q\log(1-r f_q)$ usando $\sum_q f_q^j\le v_0=\sum_q f_q^2$ para $j\ge2$. La tangente de la exponencial en $j\log(1-r)$ e integración de cero a uno dan
$\mathbb E_z T_j(b')\ge\max(0,(j-v_0)/((j+1)^2(j+2)))$
con $T_j$ de B-199 §4.1. Para $t_0=\sum z_{q,D_q}/q$ y $V=\sum z_{q,j}^2/q$, se usa $E[g(d)v_0]\le sV+U$ por $g(d)\le d-X_q$, $t_0^2\le sV$ y $E\mathbb E_z x(x-1)\le(s-t_0)^2+U$ por independencia de las dos omisiones. Con $M_0=4/45$, los términos a maximizar son
$$
 K_iw_D+A_i(s-t_0)^2+M_0 s t_0-M_0\max(w_D,t_0^2).
$$
Se puede sustituir $w_D$ por su tope $w_0$. Para $t_0\le2s/5$ se usa el primer precio, cuya diferencia respecto a su valor en cero es $A_1 t_0(t_0-2s/5)\le0$ si $2s/5\le\sqrt{w_0}$. Después se usa el segundo, creciente hasta $\sqrt{w_0}$ y decreciente desde allí por $M_0-6A_2/5>0$, $M_0-2A_2<0$ y $A_2<M_0$. Se escoge el certificado antes de promediar las rondas. En $u=0.36$, $w_0=\log(25/9)-1+2\cdot10^{-7}$, los máximos de (13) de B-346 son menores que $0.0315419$ si $v=0.48$ y $0.0306926$ si $v=0.4665$, respectivamente. Los controles de B-346 y de su lector reproducen ambas comparaciones estrictas y $2s_0/5<\sqrt{w_0}<s_0$. Por ello permanecen suficientes $0.031542$ y $0.030693$ en la variante C del anexo A. Este ejemplo usa $u>1/3$ y queda fuera de las bandas de §1 de B-349.

En el anexo B, solo para la salida preferente de A, la muestra de etiqueta constante $Q$ tiene pagos y precios nulos. El exceso medio en cada sitio es $s-1+\prod(1-1/q)>0$ si hay al menos dos primos. El desempate escoge 1 cuando $q\nmid n$ y cero en los a lo sumo dos divisores primos de la banda. Al quitar estos últimos se pierde $O(n^{-u})$. Fuera de 1 se paga exactamente una vez por pareja de los restantes cada vez que su producto divide $x-1$. El error agregado de los pisos es $O(U)$ y el sitio 1 aporta $O(N/n)$. Se obtiene $s_0^2/2+o(1)$ con probabilidad de esa muestra $(sQ)^{-2M}=\exp(-\Theta(M\log n))$.

Para ver por qué una probabilidad $\exp(-o(M))$ sí bastaría en A, la comparación de su (9) usa $g(d)(d-2-b')\ge g(d)^2-g(d)g(b')-2g(d)$. Polarizar y usar $g(d)^2+g(d)=d(d-1)$ da su (11), con $5w_D+o(1)$ para la media de la pérdida y la distancia cuadrática. Si $w_D=o(1)$, la media $\Phi$ de los excesos esperados cumple $E\Phi=o(1)$, $\|\Phi-g_D\|_2=o(1)$ y $\langle\Phi,D\rangle=s^2+o(1)$. La elección preferente mejora el último producto escalar. Desarrollar el cuadrado con $g_C=C-1_{C>0}$ da $w_C+\|g_C-\Phi\|_2^2=o(1)$. La contradicción precisa intersectar el suceso con una lectura buena del minimizante previo.

### 3.2. La regla de B-349 §§3–4

Ahora las $M^2$ parejas se mantienen durante toda la optimización. Se cambia el estado inicial, se interpola la pendiente B con una meseta y se usa un redondeo por dos recorridos. No se afirma que la lectura literal de una muestra única sirva para todos los perfiles. En la representación simultánea de B-346 §7 cada perfil puede recibir sus propias respuestas auxiliares.

Las pendientes $k_2=1/4,k_3=1/6,k_4=7/54$ enlazan con $1/(2j)-1/j^3$ decreciente para $j=d-1\ge3$. La interpolación desde la mitad de cada intervalo queda encima de la cuerda completa, que domina $1/(2(2+y))$ por convexidad y $k_d\ge1/(2d)$. En $j\le y\le j+1$, $a(y)\le k_{j+2}\le1/(2(j+1))$. Así $ya(y)\le1/2$. La función $a=\phi^{\prime}$ es 1-Lipschitz porque sus tramos inclinados tienen pendiente de módulo $2(k_{j+2}-k_{j+3})\le1/2$. En (3) se proyecta una misma medida para dar las marginales pero al calcular $\mathbb E_z H(b')$ las clases se eligen independientemente. En un segmento hacia $D$, la derivada de $y_\iota$ es $\sum_{q\in P_\iota}X_q-y_\iota$. La derivada del término multiafín con su signo es
$$
 E\sum_q(f_q-X_q)\mathbb E_z h_{1+B_{-q}}
 =E\mathbb E_z[(b'-c)h_{b'}-(d-c)h_{b'+1}].
$$
Es lícito reemplazar $f_q$ por el acierto aleatorio dentro de la esperanza por independencia de los demás. Al cancelar las coincidencias resultan los dos incrementos distintos de (4).

El máximo de la derivada hacia un vértice se separa por primo. La constante de Lipschitz de la derivada en el segmento es a lo sumo $2N^2+N(N-1)$, porque $EF\le2s^2\le2$ y cada derivada mixta de la esperanza es un promedio de $h_{j+2}-h_{j+1}$. Un paso $1/(3LN^2)$ cuando la brecha supera $1/L$ gana al menos $1/(6L^2 N^2)$. El recorrido $\le3N$ basta para las $18L^2 N^3$ actualizaciones. Los denominadores del estado se multiplican a lo sumo por $3LN^2$ por paso desde la proyección inicial racional. Las evaluaciones de la ley por productos de polinomios se rehacen con esos datos. Con los primos dados o calculables el coste es polinómico en $n$ por palabra.

Las esperanzas condicionadas, fijando solo clases de peso positivo, dejan un vértice a cada lado de $\bar w$. El camino por reemplazos unitarios puede no ser monótono. Si se alcanza igualdad se devuelve esa pérdida, y ante el primer exceso su predecesor dista de $\bar w$ a lo sumo $\lceil n/q\rceil/n\le n^{-u}+1/n$ por el número de aciertos añadidos. Esto prueba ambos sentidos de (5). El recorrido por el mínimo por sí solo garantiza únicamente la cota superior.


## 4. Concentración, constante y criterio del #688

### 4.1. Orden de la comparación

En una pareja literal que aporta masa tenemos $d\ge2$ y ambas anclas verdaderas. La monotonía de $a$ da $(d-2-y)a(y)\ge(d-2-y)k_d$ en ambos signos. El recorte superior conserva esta cota porque $(d-2)k_d\le1/2$. El desplazamiento por $1/2$ hace no negativo el pago por $ya(y)\le1/2$. Con dos etiquetas independientes de ley $\mu$ se cancela $s^2pr$. Las $d(d-1)$ parejas ordenadas excluyen cada etiqueta común $2(d-1)$ veces. Esto da $V_D(z)$ al tomar la esperanza de la minoración lineal. La igualdad está en la minoración, mientras que para el pago recortado se tiene $\mathbb E H_\omega\ge V_D$.

Los grupos completos de tamaño $1\le b\le L$ son independientes entre grupos y lados, con marginal $\mu$ en cada puesto. Sean $\ell=\lfloor M/b\rfloor$ y los restos independientes como en §4.2 del autor. Al retirarlos se afecta una fracción $\le2b/M$ del promedio. La parte lineal positiva está acotada por $2s^2$ por celda. En su varianza como media de $\ell^2$ parejas de grupos intervienen a lo sumo $2\ell^3$ parejas ordenadas de celdas que comparten un grupo. Basta el error medio $O(\ell^{-1/2})$.

Para la parte negativa fijo una coordenada de cada lado dentro del grupo. Así tengo dos listas independientes de $\ell$ extracciones independientes. Cada consulta $W_{q,j}$ de B-349 §4.2 está en $[0,Q^3/n]\subset[0,m^2]$ por unicidad triple. Fijado $p\ne q$, la media sobre $r$ es $\le spq E[X_pX_{q,j}]\le2$ al usar $dk_d\le1$. También vale en columnas y aunque $j$ sea una clase falsa. Para una variable de media $a_0$ y valores en $[0,B_0]$, el segundo momento es $\le B_0a_0$. Con $e^x\le1+x+x^2$ en $[0,1]$ y parámetro $y/(2B_0(a_0+y))$ se obtiene la cola $\exp(-\ell y^2/(4B_0(a_0+y)))$ para el exceso $y$ de la media.

Tomo $A_0=8L$, $\delta=256/L\le1$ eventualmente. La primera lista controla la media de filas con exceso $\delta$ y cada columna con exceso $2+8m^2A_0/\ell$, dejando tope $B_1=4+8m^2A_0/\ell$. Sobre la primera lista satisfactoria el exceso adicional de la segunda es $\le\delta$ con el mismo fallo $\le e^{-A_0}$. En efecto $\ell\ge mL^2/2$ da $\ell\delta^2\ge32768m\ge512L+16384m\ge16A_0B_1$ eventualmente. La unión sobre $b^2 n(N+2)$ pruebas cuesta $o(1/L)$. Las $b^2$ pruebas de coordenadas pueden ser dependientes. Ahora sí se suman los excesos con pesos $z_{q,j}/q$ y se cobra $2s\delta$ simultáneamente para todo estado. Sumando la parte positiva, el fallo con $V_D\le C_D$, los restos y $\mathbb E s^2R_\omega=U$ se obtiene $\mathbb E Z_D=O(1/L)$.

Un grupo nuevo altera a lo sumo $b/M\le1/\ell$ de las parejas. Para un estado fijo el pago por pareja pertenece a $[0,2s^2]$. El supremo y la parte positiva preservan el recorrido, y el término adicional de $R_\omega$ cuesta $\le s^2/(2\ell)$. Exponer sucesivamente los $\le2(\ell+1)$ grupos con recorridos $\le5/(2\ell)$ y usar la demostración exponencial de §3.1 da $\exp(-2\eta^2/\sum_i a_i^2)\le\exp(-\ell\eta^2/10)$ para $\ell\ge2$. En este cálculo $a_i$ son los recorridos. El supremo se tomó antes de concentrar. No se condiciona en un estado elegido con las muestras.

### 4.2. Sustituciones y factor $39/25$

Al sustituir $r$ datos tras observarlo todo, se tocan a lo sumo $r/M$ de las parejas. En las intactas, retirar el recorte superior da su contribución a $G'+A'/2$. Cada contribución nueva a $G'+A'/2$ sigue siendo no negativa incluso con respuestas incoherentes, por $ya(y)\le1/2$. Se pierden a lo sumo $2s^2r/M$ por los datos y $s^2r/(2M)$ por el cambio en $R$. Como $A'\le s^2(1+R_{\omega'})$ y la brecha final domina $G'+P$, queda
$$
 J_D+P\le L^{-1}+Z_D+(s^2-C_D)/2+(5/2)s^2r/M .
$$
No se necesita enumerar las modificaciones ni invocar una ley nueva después de ellas.

Para (10) calculé la holgura con $u_{b'}=b'h_{b'}-g(b')=1_{b'=3}/100$. En $d=0$ es $u_{b'}$. En $d=1,c=0$ es $b'/2+u_{b'}-h_{b'+1}$, no negativa en $b'=0,1$ por sustitución y en $b'\ge2$ por $h\le1$. Para $d=c=1$ es $(b'-1)(h_{b'}-1/2)$, con igualdad en $(1,2,1)$. Para $d\ge2$ el coeficiente de $c$ es $2(d-1)k_d-1/2+h_{b'+1}-h_{b'}\ge0$. En $c=0$ pongo $j=d-1$, $t=b'+1$. Tras descontar $u_{b'}-(d/300)1_{b'=2}$ la holgura es
$$
 (d/2-d(d-1)k_d)(t-j)+d/t+3d/50-39/25.
$$
Para $d=2,3$ el coeficiente es $1/2$ y $t/2+d/t\ge\sqrt{2d}$ cubre incluso el coste $d/300$. Desde cuatro da $d(t-j)^2/(j^2t)+1/j+3j/50-1/2$. La parte independiente de $t$ vale $1/75,-1/100,0$ en $j=3,4,5$ y crece después. En $b'=2$ hay igualdad para $j=3$, y para $j\ge4$ el cuadrado aporta $\ge d/48$. Si $j=4$ la corrección positiva paga el caso $t=4$ y el cuadrado aporta $\ge1/16$ para los demás enteros $t$. El último término de parejas de (10) cuesta a lo sumo $U$ al promediar. Por (5) y (8) se sigue (11) con error $O(1/L)+\eta+(5/2)s^2r/M$.

Para (12) fijo primero un minimizante de $w_*$. En toda muestra modificada a distancia $\le r$ su lectura literal es un relleno coherente cubierto por (11). Esto acota simultáneamente el **máximo de los mínimos**. Con $r=o(M)$, $p_n>0$ y $\log(1/p_n)=o(\ell)$, la elección $\eta=\sqrt{10\log(2/p_n)/\ell}$ deja fallo $\le p_n/2$. Si para todo $n$ grande (12) vale con $d_0>0$ fijo, la intersección da $\liminf w_*\ge25d_0/39$. Para $0<c\le u$, el corte estricto del #688 incluye todos los primos de $P$. Con $H$ huecos, las incidencias totales son $n-H$ más el exceso, que domina $nw_*$. La capacidad por sitio es $\le-\log c+O_c(1/L)$ incluyendo $\pi(n)/n$. De aquí
$$
 H/n\ge1+\log c+w_*-O_c(1/L),\qquad
 \limsup\varepsilon_n\le \exp(-1-25d_0/39)
$$
con la segunda conclusión condicionada a (12). Se excluye cada corte fijo estrictamente entre esa cota y $u$. Una cobertura para un corte más alto se extendería añadiendo clases. No se supone alcanzado el supremo finito.

## 5. Derivadas iniciales y productos concentrados

### 5.1. La salida en §5 del autor

Supongo $v<1/2$ y relleno coherente. Cada producto efectivo usa una sola progresión. Si la unión $S$ de sus sitios tiene tamaño $k\le K$, cada primo de un perfil de prueba puede contar su primera visita a $S$ y pagar las restantes con pares de sus sitios. Como $x-y\ne0$ tiene a lo sumo dos divisores primos de $P$, se obtiene $N+2\binom{k}{2}$ en (13). Para $A>0$ y $x\in S$, cada marginal proyectada domina el átomo $\nu(x)=F(x)/(nA)$. Así $y_\iota\ge(N-2)\nu(x)$ y
$$
 a(y)(d-y)\le d/(2y)-1/2+1/(2+y).
$$
Sustituir $\sum_{q\in P_\iota}X_q$ por $d$ da una cota superior. Sumar contra $A\nu$ cuesta $A(N+k(k-1))/(2(N-2))-A/2+Ak/(N-2)$, que es (14). Si $A=0$, $G=0$.

Para la proyección desde cualquier probabilidad, $V=\sum_{q,j}z_{q,j}^2/q$ es la esperanza del peso recíproco de los divisores de una diferencia de dos sitios independientes. La diagonal pesa $s\sum_x\nu(x)^2$ y el resto $\le2n^{-u}$. Por parejas de etiquetas se obtiene $E\sum f_q^2\le V+N/n$, $E(Y-s)^2\le V+U+2sN/n$. Si la fracción no diagonal es $\alpha>0$, $A\ge s^2\alpha(1-Q^2/n)$ mientras $F(x)/n\le s^2\alpha Q^2/n$. Por tanto $\|\nu\|_\infty\le Q^2/(n-Q^2)$ aun si $\alpha$ es minúscula. Para $A=0$ sirve $V=\sum_q q^{-2}$. Son errores de potencia para los exponentes fijos de esta sección.

La distancia en variación total de una Bernoulli de parámetro $t$ a una Poisson de media $t$ es $t(1-e^{-t})\le t^2$. Convolucionar y ajustar la media con una Poisson adicional da error $\le\sum f_q^2+|Y-s|$ por sitio y $\le f_q$ adicional al retirar $q$. Al estimar la esperanza de $h$ se trunca el primer término por uno. Su cuadrado y $(\max f_q)^2$ están acotados por $\sum f_q^2$. Así el máximo en $q$ del error del precio frente a la misma constante $\lambda_s$ tiene norma cuadrática $o(1/L)$. La suma de los módulos de los coeficientes es $\le Y+d$, de norma cuadrática acotada, y $|E(Y-d)|\le2N/n$. Cauchy da $\sup_D|P(z^\nu,D)|=o(1/L)$. Además la probabilidad de cero y el primer momento dan $\bar w=s_0-1+e^{-s_0}+o(1)$.

Si $K^2\le N/L^2$, (14) da $\sup G=O(L^{-2})$. La parada en la primera evaluación es uniforme, y (5) conserva el límite positivo en **todos** los rellenos. Para $u=0.42,v=0.43$ entran $\lfloor n^{0.05}\rfloor$ productos, ya que $K\le n^{0.05}(1+n^{0.16})$ y $n^{0.42}=o(N/L^2)$. En $v=1/2$ este control de los átomos puede fallar. En las proyecciones de esta sección se recupera también (18) eventualmente, pues $f(d)=d(d-1)k_d\le d/2$, $\|Y-s\|_2=o(1)$ y $V_D\ge C_D/2-E[f(d)Y]\ge(1/2-s/4)C_D-o(1)$.

### 5.2. Cuota por producto de §6.3

Vuelve a permitirse $v=1/2$. Para el perfil cero las progresiones de múltiplos de productos distintos son disjuntas, aunque compartan un primo. Sean $\ell_e=\lfloor n/e\rfloor$, $\alpha_\Delta=1-\sum a_e$ y $\lambda=\min(s,1/2-s)$. El déficit $\mathcal D$ es el máximo de
$$
 \alpha_\Delta+\sum_{e\in\mathcal F}\left(a_e-\frac{s\ell_e}{N-2}\right)
$$
sobre familias de productos. Se toman exactamente los términos positivos, con libertad en los nulos. Cada cambio de $r$ puestos toca a lo sumo $r/M$ de la masa y altera cualquier máximo en esa cuantía como mucho. En la familia positiva, $k=\sum_\mathcal F\ell_e$ satisface $sk/(N-2)\le1$, y $\tau=\lambda k/(N-2)\le1$. El estado de prueba mezcla por primo el uniforme y, con peso $\tau$, la proyección uniforme de esos $k$ sitios. Para $k=0$ solo se usa el primero.

Como $\tau^2/k\le1/(N-2)$ para $k>0$, (15) da $\|Y-s\|_2=O(1/L)$. En los dobles la contribución a $V_{\mathbf0}$ es $1-(Y-\mathbb E_z c)/2$. Se deduce $V_{\mathbf0}\ge s^2(1/2-s/4)-O(1/L)$. En cada pareja activa
$$
 y_\iota\ge(1-\tau)(s-2n^{-u})+\lambda1_{e\in\mathcal F}.
$$
El lado derecho es $\le1/2$ y $ya(y)\ge\min(y,1/2)/4$ por la meseta, por $y(2-y)/6$ en la segunda mitad de $[0,1]$ y por (2) después. Con $EF_\iota\le s^2$ por los pisos del perfil cero resulta
$$
 H_\omega/s^2\le(1-\alpha_\Delta)(1/2-s/4)
    +s\tau/4-(\lambda/4)\sum_{\mathcal F} a_e+O(n^{-u}).
$$
Al restar, el coste $s\tau/4$ es exactamente el de la familia y $1/2-s/4\ge\lambda/4$ paga la diagonal. Sale (19b) sin (18). Se requiere el supremo sobre estados para usar esta mezcla, mientras que para (17) basta el inicial. Si una familia lleva las parejas salvo fracción $\xi$ y diagonales, $B\le\xi+(4+s)\sum_\mathcal F\lceil n/e\rceil/(N-2)$. En particular $K=o(N)$ y una modificación de $o(M)$ puestos para llegar allí quedan descartados por (17) en el presupuesto de (12). La cota (19b) permite además detectar una fracción fija concentrada aunque el resto esté disperso.


## 6. Agrupación y ley de las respuestas de §7

Para (20) la partición de masa recíproca máxima $\xi=o(1)$ está fijada antes de observar la muestra. Las $k$ celdas que cubren ambas listas salvo $o(M)$ puestos pueden depender de ella, con $k\xi=o(1)$ y el tope de omisiones prefijado. Marco independientemente las celdas con probabilidad $\theta=17/20$. Impongo cero en las marcadas y elijo clases uniformes independientes fuera. Condicionada cada muestra, marcar el testigo cuesta probabilidad $\ge\theta^k$. La masa marcada $c_0$ tiene entonces media $\theta s+O(k\xi)$ y varianza $\le \xi s$. La franja $4s/5\le c_0\le9s/10$ tiene probabilidad condicional $1-o(1)$ uniformemente.

Con $t=s-c_0$, grados $J\le2$ en las marcadas y $R$ fuera, en el estado uniforme $z^0$ se obtiene
$$
 V_D(z^0)\ge(1/2-s/4)C_D+\tfrac16 E[d(d-1)1_{d\ge3}].
$$
Se usan $k_d\le1/4$ y $(d-2)k_d\ge1/6$ desde tres. El último numerador domina puntualmente $3J(J-1)R$ porque para $J=2,R\ge1$ la diferencia es $(R-1)(R-2)$. En la media sobre clases no marcadas queda al menos $(1/2-s/4)s^2+c_0^2t/2-o(1)$ para $V_D$. En las parejas marcadas distintas el grado extra es $R$ y $a(y)=1/4$ pues $y=s-1/p-1/r\le1/2$. Los pisos dan $EF_\iota\le s^2$, también en la raíz. Retirar el recorte superior y cobrar $o(1)$ por las entradas fuera del testigo da la cota $s^2(1/2+(t-s)/4)+o(1)$ de (22). Las diagonales pagan cero. Queda una diferencia media al menos
$$
 t(c_0^2/2-s^2/4)-o(1)\ge7s^3/1000-o(1).
$$
Eventualmente supera $s_0^3/200$, y su máximo es $\le2$. Superar $s_0^3/500$ tiene probabilidad $\ge3s_0^3/2000$. Al incluir el suceso de masa condicional y las marcas del testigo, promediar en muestras y elegir un solo perfil previo resulta (20). La ley de etiquetas debe estar fijada con independencia del perfil. El estado uniforme de este ensayo puede ser distinto del inicial.

En la partición en etiquetas individuales $M n^{-u}=o(1)$. Para residuos módulo $h=\lfloor n^\beta\rfloor$, $\gamma=(3v-1)/2<\beta<u$, sumar una progresión armónica da $\xi\ll n^{-u}+L/h=o(1/M)$. Si casi todos los productos están en $o(M)$ restos, una fila y una columna con pocas excepciones dan por inversión modular $o(M)$ celdas para los dos lados. Aquí los productos modulares se cuentan también en las diagonales. Con una cola $\exp(-cM)$ para el fallo se excluye tal concentración a coste $\exp(-o(M))$.

En §7.2, $\gamma=0.0535$, $h=\lfloor n^{0.28}\rfloor$, $W=\lfloor n^{0.35}\rfloor$. La ley de grupos por celda conserva cada marginal. En cada rectángulo los productos coinciden módulo $h$ y las razones difieren de uno en $O(n^{-0.018})$. Se cumple $h>1+n^{0.264}$ eventualmente. Las coincidencias de etiquetas entre grupos cuestan $O(M^2n^{-u})$ y dentro $O(Mb hL/W)=o(1)$ al sumar el mayor peso individual por celda. La masa de cada celda es $O(n^{-0.298})$. En la ley producto original se necesitan $2\ell(b-1)$ coincidencias de celda para la estructura de grupos, $2\le b\le L$. Esto cuesta $\exp(-\Omega(M\log n))$, y una realización posible con todos distintos ya tiene probabilidad $\ge(sQ)^{-2M}$. En la ley agrupada, las $2\ell$ celdas de los grupos cubren todo salvo los restos. Por (20) y (8) el exponente de fallo para esa tolerancia fija es de orden $\ell$. La optimalidad concierne al pago de comparación. Con todas las etiquetas distintas, cada producto pesa $1/M^2\ll n/(Q^2N)$ y $B=1$. No se deduce una cota sobre la salida.

En §7.3 se agrupan también las respuestas y la ley de etiquetas se puede adaptar al perfil previo. Es válida (8) **por ese perfil** al mantenerse las marginales y la independencia entre grupos. La familia de palabras que define $R_{\rm grupos}$ es común. Con $u=0.45,v=0.451,\gamma=0.1765$ hay $O(n^{0.442})$ celdas y $b=L$ divide $M$. El coste entre grupos es $O(M^2 n^{-u})$, y la probabilidad por grupo de repetición interna es $O(b^2 n^{0.442-u})=o(L^{-2})$. Por Markov se rehace como mucho la fracción $L^{-2}$ con probabilidad tendente a uno. Descontar $2M$ entradas y $O(b n^{0.442})$ sobrantes deja $\gg M$ etiquetas. Con $\eta=1/L$ el fallo de (11) tiende a cero. Aplicada al minimizante, con $r\le2M/L^2$, da $w_*\le R_{\rm grupos}\le(39/25)w_*+O(1/L)$. Esta elección de ley no se introduce en (20).

Para dos etiquetas distintas del grupo, $a=(p'-p)/h\ne0$, $c'=(j_{p'}-j_p)/h$ satisfacen $|a|,|c'|\le W/h\ll n^{0.23}$. El entero $a j_p-c'p=a j_{p'}-c'p'$ tiene tamaño $O(n^{0.681})$, y $a$ es invertible en ambos primos. Si además $i\equiv i'\pmod h$, los sitios $j_p+ip$ y $j_{p'}+i'p'$ coinciden módulo $h$. Una coincidencia de clase en dos primos exteriores distintos $r,q$ obligaría a que la diferencia fuera múltiplo de $hrq>n$ por $0.21+2u>1$. Solo es posible para el mismo sitio. La congruencia de índices es una hipótesis real.

## 7. Las trayectorias originales de §8

Se vuelve a los pagos A y B de B-346 sin modificaciones, dos listas de $m$ por ronda y $\rho=1/L$. Los $a_{t,e}$ cuentan solo las $m^2$ parejas de esa ronda. Con $d_0=3u-1>0$, cada perfil $D_a$ de resto $-a$ en todos los primos para $0\le a\le\lfloor n^{1+d_0/2}\rfloor$ tiene $d\le2$ porque $0<x+a<n^{3u}$. Sobre los cruces de $e$, $S_e(a)$, no hay tercer acierto verdadero. El pago $B_q^*$ de B-346 se anula tanto en la ronda real como en la prueba fresca. En ambas se conserva el estado de entrada real y por tanto todos los precios, incluidos los pisos. La diferencia es exactamente $P_t-\mathbb E_\mu P_t$ como dice (25). Aquí $\mathbb E_\mu$ usa dos listas independientes nuevas aun si la ley real no lo hace.

Escribo $\kappa=1,1/2$ en A y B. Para $j=\lfloor y\rfloor$ se usa $a_{\rm ant}(y)=k_{j+2}$ de la tabla respectiva. En A la distancia de $ya_{\rm ant}(y)$ a uno es al menos $1/(j+2)$. En B la distancia a $1/2$ es al menos $1/4,1/6$ en los dos primeros tramos y $1/(j+1)^2$ desde $j=2$. Por tanto $ya_{\rm ant}(y)\le\kappa-(2+y)^{-2}$ y tiende a $\kappa$. Al cancelar $s^2pr$ la predicción fresca suma dos orientaciones en cada sitio de grado dos, de medida conjunta $C/2$ con $C=C_{D_a}$. Como $y\le Y$ y $EY\le s+N/n$, Jensen condicionado en esos sitios da
$$
 \mathbb E_\mu P_t\le\kappa C-C/(2+2(s+N/n)/C)^2
            =\kappa s^2-\Delta+o(1),\qquad \Delta=s_0^2/(2+2/s_0)^2 .
$$
Es uniforme en el estado. Falta comparar con el pago real donde el estado sí depende de todo el pasado.

Para cada sitio $x$ sigo los pesos reales de sus clases $x\bmod q$, incluso las falsas. Su suma $B_t(x)$ de logaritmos reescalados con pesos $1/q$ es $\ge-6s$ ya que $\widehat C\le3$ y $L\ge8$. La suma de pesos del primo empieza en $q$ y domina al final el peso de esa clase. En el logaritmo de su multiplicador medio uso $\log(1+t)\le t$, elimino los precios no negativos y sumo. La suma ponderada de los pagos medios es precisamente $P_t$ en las listas reales. Por tanto $\operatorname{av}B_t(x)\le 1/L+\operatorname{av}P_t\le2$ de modo determinista.

Si $x\in S_e(a)$, $a_{t,e}\ge n^{-d_0/2}$ y $y_{t,e}(x)\le H$ fijo, la contribución a cada clase $x\bmod q$ ajena a $e$ es $\gg_{H,u,v} n^{d_0/2}$ por $qe/n>n^{d_0}$. Su logaritmo reescalado es al menos $d_0(\log2)L^2/8$ eventualmente. La suma recíproca ajena supera $s_0/2$. Así $B_t(x)\ge\sigma L^2-6s$ en esas rondas, $\sigma=d_0s_0\log(2)/16$. Comparar con el promedio prueba (27), incluso con $8/(\sigma L^2)$ como fracción máxima. No se ha estimado la probabilidad de llegar a un estado determinado.

Elijo $H$ para perder a lo sumo $\Delta/64$ por encima de él. Para cada sitio de un producto de (23), la fracción ponderada de contribuciones con $y\le H$ se acota por $n^{-d_0/2}+8/(\sigma L^2)$, distinguiendo la frecuencia del producto. **Primero** se promedia por sitio y **después** se suma con $e/n$, usando $c_e(a)=e|S_e(a)|/n\le2$. Con $|\mathcal F|\le \sigma\Delta L^2/512$ el coste de los sitios bajos es $\le\Delta/32+o(1)$ y el resto cuesta $\le2s^2\Delta/64$. Sale (28) descartando productos exteriores por no negatividad.

Para $v<1/2$ se tiene $c_e(0)=1+o(1)$ uniformemente y (23) da $W_{\mathbf0}\ge7\Delta/8-o(1)$. Hasta $v=1/2$ se promedia en $a$ con la familia testigo escogida solo por las etiquetas. Contar $a$ por sitio da $\mathbb E_a c_e(a)=1+O(n^{-d_0/2})$. Las estimaciones anteriores se hicieron en la trayectoria de cada $D_a$ antes de este promedio. En cada muestra de (23) la media de $W_{D_a}$ es $\ge3\Delta/4$ eventualmente. Como $W_{D_a}\le2$, superar $\Delta/2$ cuesta probabilidad al menos $\Delta/8$ en $a$. Integrar y fijar un $a$ prueba (24) por variante. Cada puesto toca a lo sumo $m$ parejas de las $Tm^2$. Obtener tras $o(M)$ cambios una familia de ese tamaño con fracción $1-o(1)$ ya implicaba (23) originalmente.

Por último, con a lo sumo un producto efectivo entre rondas, en A las anclas no cobran y no hay precios. Con un producto, la progresión común de longitud $k=n/e+O(1)$ tiene sitios distintos módulo todo tercer primo. Si sus $k$ clases son equiprobables en cada tercer primo, $y$ es constante en la progresión y el multiplicador también dentro de ese primo. La inducción desde los pesos iniciales da peso normalizado máximo $\le1/k$ en los terceros primos. Con $v<1/2$, $k\to\infty$ uniformemente y $V\le s/k+O(n^{-u})$. Sin producto todos los estados son uniformes. La segunda línea de (15) y la prueba de Poisson se aplican sin requerir proyección común. En cada ronda resulta la pérdida esperada de (16). Seleccionar la mejor ronda y usar (5) conserva su límite y en buenas lecturas mantiene $w_{\rm sal}\le5 w_D+o(1)$ por (11) de B-346. Este último redondeo difiere de la salida preferente del anexo B.


## 8. Controles, alcance y relevo

Python 3.12.14 y Git 2.56.1, en la rama asignada. El [control independiente](control.py), SHA-256 `9fff6e5f7b3f0c00b75103d9cf7f305f564080ba0f6402ce4a7f0da60eec43ec`, emplea exclusivamente enteros y racionales de la biblioteca estándar. En los ensayos aritméticos toma la banda $(n^{0.37},\sqrt n]$ por comparación de enteros. En el anexo se restringe su extremo superior a $n^{0.43}$. Sus resultados son

~~~text
CONTROL_OK (77, '-1/2', '-1/4') (4901, 67, 2637) (46189, '40/2907', '3/46') (512, (23, 29, 32, 32, 36, 36, 37), 29, 33201) (70, 9366, 2, (133870, 986361, 31266, 754)) (11664, '598174/15030015') (23, 3371) (0, [0, 1], 522982) (3439, [0], 133947) (95, 102785, 98915, 7397099, 5332750, 7312805)
VIOLATION: paso local de (18) en x=77, (2, 1, 0), J=-1/2 < -1/4
~~~

* La primera prueba realiza el contraejemplo en $77$. La opción `--self-test` exige el paso falso y lo detecta. En 4901 extremos de coincidencia para $0\le d\le40$, $0\le b'\le60$ se verifican (10) y (R1), con 67 igualdades en (10) y 2637 fallos del paso local de (18). Se contrastan (2), (7) y la cota inferior de $ya(y)$ en una malla de sextos.
* Con $n=529$ la consulta $A_{23,0}$ de (R3) se evalúa en los 46 189 perfiles de los otros cuatro primos. Su media es $40/2907$, con recorrido máximo $3/46$ al cambiar una respuesta. Son comprobaciones de las entradas de la concentración.
* Con $n=961$ y dos listas de cuatro puestos se proyecta una medida con masas desiguales. Se enumeran 512 perfiles del soporte, se contrasta la pérdida con la generatriz por sitio y se calcula la derivada del precio hacia el perfil cero por diferencias finitas del polinomio en el paso. La media de pérdida está entre $0.033201$ y $0.033202$. En el camino de 23 a 37 incidencias de exceso se devuelven 29, justo antes del primer exceso de la media.
* Con $n=499^2$ se usan dos listas de longitud literal $M$, comprimidas por multiplicidades. Hay 70 primos, 9366 sitios dobles del perfil cero y dos sitios en la familia elegida. Se comprueba el máximo de (19a) entre todas las subfamilias de los productos observados y se mantienen los errores finitos de (19b). Los pisos por $10^6$ corresponden a $B,\mathcal D,V-H$ inicial y $V-H$ en la mezcla.
* Para $n=169$ se forman dos grupos de dos y un resto por lado. El acoplamiento dentro de cada grupo es asimétrico y se invierte entre grupos. En las 11 664 muestras se comprueban la media de parejas, la cota simultánea de las consultas en cuatro estados y el recorrido al cambiar un grupo. Se usan listas cortas para estas identidades. En $n=529$ se enumeran las 23 clases del único primo no marcado de un ejemplo de (21)–(22).
* Con $n=841$ se comprueban las primeras 48 rondas reales de A y B con producto $23\cdot29$, desplazamientos 0 y 7 respectivamente. Se conservan los pesos enteros proporcionales por primo, se calculan los pisos de los precios con la ley producto de los demás y se contrasta el aumento medio con $P_t$ restituyendo los precios. Se verifica la cota de (26) y se suman los pisos de $10^6(P_t-\mathbb E_\mu P_t)$ en cada trayectoria. Estos prefijos ilustran el cálculo y no prueban (27) ni la cola asintótica.

Reproduje los siete programas de §9.2 del autor y el mío en modo ordinario y optimizado, con y sin prueba negativa. Mediante `subprocess.run` limité cada ejecución a 7 segundos de pared, 7 de CPU y $2\,000\,000\,000$ bytes de espacio de direcciones. Las 32 ejecuciones dieron códigos 0 y 10 respectivamente, canal de errores vacío y salida idéntica byte a byte entre ambos modos. Mi control positivo tardó 1.738 y 1.795 segundos en esta serie. Los SHA-256 de las salidas positiva y negativa con salto final son `a03233254fd1abed58f6f3b1135c8d1c27071db7d065c2e8f030f95cea7729db` y `42109026423f1830e708979d85f2e6203dc212e1dad438d311b829d1168c9418`. Los del control de autor coinciden con su §9.2 y el positivo con su recibo. Ese control verifica $g(d)k_d\le d/8$, lo cual explica por qué no detecta el paso posterior de (18).

Comandos de reproducción sin el envoltorio de recursos, comprobando cada código por separado.

~~~sh
for f in research/packets/{etiquetas_previas,semilla_global,recuperacion,penalizacion,comun_precio,muestras_forzadas}/verificar.py research/reviews/{lectura_previas346,lectura_forzadas349}/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_forzadas349/control.py
git diff --check
for f in research/reviews/lectura_forzadas349/{control.py,informe.md}
do
  git diff --no-index --check /dev/null "$f"
done
python3 tools/check_public.py
~~~

El control estático pasó sin errores ni avisos. `git diff --check` terminó con código 0. La comparación adicional de cada archivo nuevo con `/dev/null` devolvió 1 por la diferencia de contenido sin diagnóstico de espacios. La comprobación pública pasó en los dos modos con 3080 archivos, 522 módulos, 320 lemas y objetivos, 209 investigaciones y cinco reservas. La referencia local `main` avanzó durante el trabajo. En `7ad08a350e17b39eefbb5d055334c1e11cb937c1` (148/15/316) el catálogo difería y las fuentes matemáticas y controles cotejados seguían idénticos.

**Primer paso siguiente.** Al integrar, conservar (17) mediante (R2), marcar (18) general como pendiente y separar explícitamente las reparaciones del lector. Para avanzar sobre (12), ensayaría en §7.3 el máximo, en cada cuarto primo $q$, de las coincidencias en una clase de dos sitios distintos de los cruces con un tercer primo común. Hay que sumar las contribuciones de todas las parejas interiores al grupo antes de tomar ese máximo. El término con índices congruentes es cero. Falta una cota uniforme en las respuestas agrupadas para los índices incongruentes, con los pesos de (4). Las pruebas de escasez de productos no acotan ese término ni el mínimo libre.

## Anexo del lector. Una barrera para demostrar (18) solo por recuentos

Esta construcción **no usa clases aritméticas**. Aísla el dato que faltaría para demostrar la cota general (18) tras el fallo puntual. Aun imponiendo en $n$ sitios los pisos exactos para las dos clases elegidas por etiqueta entre ambos perfiles, para todas sus parejas de primos distintos y la unicidad de la intersección por terna de clases, los recuentos por sí solos permiten violar (18).

Tomo $1/e<u<v<1/2$ fijos, $w_i=1/p_i$ para $p_i\in P$. Asigno dos marcas disjuntas $D_i,B_i$ a cada etiqueta, una por perfil. En cada sitio el estado del segundo perfil será determinista. Para cada $i<j$ y $k$ distinto de ambos creo con probabilidad
$$
 \frac{3n w_i w_j w_k}{4s}
$$
un sitio que lleva solo $D_i,D_j,B_k$. Los sorteos son independientes y las probabilidades son $o(1)$ por $3u>1$. Cada terna de marcas tiene a lo sumo un sitio. Para cualquier pareja $D_i,D_j$ o $D_i,B_j$ de etiquetas distintas su recuento en estos sitios es suma de Bernoulli independientes de media
$$
 \frac34 n w_iw_j\left(1-\frac{w_i+w_j}s\right).
$$
La probabilidad de superar $\lfloor n w_i w_j\rfloor$ es $\le \exp(-c n w_iw_j)$ para $c=\log(4/3)-1/4>0$. En efecto el momento exponencial a parámetro $\log(4/3)$ está acotado por $\exp(nw_iw_j/4)$ y superar el piso implica superar el real. Como $nw_iw_j\ge n^{1-2v}$ y hay $O(N^2)$ pruebas, con probabilidad $1-o(1)$ se respetan todas las cuotas. El número total $T_3$ de esos sitios tiene media $(3/8+o(1))nS_2$ sumando las parejas $D_i,D_j$, y varianza a lo sumo su media. Puedo exigir simultáneamente $T_3\ge n S_2/3$ por Chebyshev.

Completo cada pareja de etiquetas distintas, incluidas las $B_i,B_j$, con sitios de solo esas dos marcas hasta su piso. Cada marca está ahora en a lo sumo $2nw_i(s-w_i)<nw_i$ sitios por la suma de las cuotas que la tocan. Completo cada una con sitios individuales hasta $\lfloor nw_i\rfloor$. La suma de incidencias es $\le2ns<n$ y se completa hasta $n$ con sitios vacíos. Por construcción no se repite una terna de marcas ni se juntan $D_i$ y $B_i$.

Aquí $c=0$ y el único término no nulo de $j$ ocurre en los $T_3$ sitios de tipo $(2,1,0)$. Así
$$
 V_D=C_D/2-T_3/(2n)\le S_2/3<(3S_2-5U)/8
$$
eventualmente, porque $C_D\le S_2$, $U\to0$ y $S_2\to s_0^2>0$. La prueba aritmética de (18), si existe, debe utilizar más que estos recuentos. La tabla no impone que los sitios de una marca constituyan una progresión de paso primo.

El control aporta además una realización determinista en $n=10^7$, $u=0.37,v=0.43$. En índices desde cero recorre $i<j$ y prueba $k=(i+j+r)\bmod N$ con $0\le r<N$, añadiendo una terna si hay cupo en las tres parejas y los tres índices son distintos. Recuenta las parejas a partir del conjunto de ternas, completa los pisos y obtiene 95 etiquetas, 102 785 dobles de $D$, 98 915 ternas y 7 397 099 sitios vacíos. El valor $0.00533275$ queda por debajo de la cota de (18), cuyo piso a nueve decimales es $0.007312805$. Este anexo se entrega separado de la prueba de autor.
