# Dictamen B-227 · Revisión adversaria de §§1–6.3 (hasta (19c))

**Alcance.** Lectura completa de enunciado y prueba de §§1–6.3, incluida la cadena de soporte §§2–5 que alimenta (19a)–(19c). Los §§6.4–6.6, 7 y 8 solo se leyeron a nivel de enunciado para comprobar que no retroalimentan a §§1–6.3; **no** los dictamino. No ejecuté código ni comprobé huellas; todo lo que sigue es reconstrucción manual.

## 1. Conclusión

No he encontrado un error que invalide (1), (2), (3), (19a), (19b) o (19c) **en el dominio declarado**. Sí registro **un defecto de enunciado real** (no de prueba) en §1.1–§4 sobre el rango de uniformidad de las constantes, y **tres reservas** donde la prueba escrita es más delgada de lo que el texto sugiere. Detallo cada una con ecuación y tamaño.

### 1.1. Primer defecto: el rango de $u$ en que (12)–(14) son válidas

El §1.1 anuncia "uso incluso $1/3<u<v<1/2$ fijos para el cálculo, y $u\ge1/e$ al aplicarlo al #688". Pero el recuento (6) del §3.1 está enunciado **solo para $Q$ en el mismo bloque de anchura $\theta$ que $p$** ($n^\alpha/2\le Q\le\min(n^{\alpha+\theta},n^v)$), y (12) dice explícitamente "la suma se refiere a los demás primos del bloque". En cambio, (14) se enuncia "**dentro de un bloque** y para cualquier subconjunto de sus primos", lo cual es coherente, pero §5.1 lo usa así: "sumando primero las funciones de los bloques y aplicando Cauchy se pierde solo una constante por su número fijo", y el §5.1 advierte "no se deduce (14) entre bloques distintos".

Aquí la lógica **sí cierra** para (1), porque la cantidad acotada es $\mathbb E1_E|\sum_p I_p(\psi_p-b)|^2$ y la descomposición en bloques con Cauchy sobre un número $O_{u,v}(1)$ de bloques solo cuesta constante. Pero el precio escondido es que al aplicar Cauchy entre bloques se **pierde la estructura de la diagonal**: el término $\mathbb E1_E D_A$ de $\mathcal L_A(E)$ debe aparecer una vez por bloque, lo que es admisible, y el término $\mathbb E1_{I\setminus E}D_A(D_A-1)$ se restringe al bloque, que es **menor** que el global. Reconstruí esto: si $A=\bigsqcup_b A_b$, entonces $\mathcal L_{A_b}(E)\le\mathcal L_A(E)$ porque $\mathbb E1_E D_{A_b}\le\mathbb E1_E D_A$ y $D_{A_b}(D_{A_b}-1)\le D_A(D_A-1)$ puntualmente. Cauchy con $O(1)$ bloques da $\ll\mathcal L_A(E)+\lambda L$. El paso es correcto.

El defecto está, entonces, en el **enunciado** de §1.1, no en (1): las constantes de (1), (2), (3), (19a), (19c) dependen de $u,v$ **a través del número de bloques**, es decir a través de $1/\theta=1000/\omega$ y de $M=\lceil12/\theta\rceil$. El texto dice "las constantes pueden depender de $u,v$", de modo que es formalmente correcto, pero la afirmación paralela "las estimaciones son uniformes en subfamilias, clases y pruebas" **no se extiende** a uniformidad cuando $v\to1/2$ o $u\to1/3$: entonces $\omega\to0$, $M\to\infty$ y la constante implícita en (12), que depende de $M$ vía la geométrica de razón $2^{1-M}$ y vía el $O_M$ de §4.2, **explota**. Tamaño del alcance: ninguno para el #688, que fija $u\ge1/e>1/3$ y $v<1/2$ con margen; es una restricción de lectura, no un error. Lo señalo porque §8.1 afirma que "la prueba de los §§1–6.3 y la versión local (19e) se sostienen sin §6.5" — cierto — pero conviene añadir que se sostienen **con constantes que degeneran en los extremos de la banda**, y que por tanto ningún argumento posterior puede tomar límites $v\uparrow1/2$ dentro de estas cotas.

## 2. Reconstrucción de los pasos difíciles

### 2.1. El recuento (6) y el papel de $\log n$

Es el corazón. Verifiqué la cadena de reducción: la pareja $(q,k)$ con $\|hq/p-kp/q\|\le s_0pQ/n$ produce $m$ con $|hq/p-m|\le2J$ y $|h(q/p)^2-mq/p-k|\le t$. Comprobé el escalado: multiplicar el error circular por $q/p$ da $|hq^2/p^2-k|\cdot$(error), y el paso a $m$ requiere $|k|p/q\le J$ junto con $s_0pQ/n=o(1)$. Con $J=2\sigma np/Q^3$ y $|k|\le2\sigma n/q^2$ se tiene $|k|p/q\le 2\sigma np/q^3\le 2\sigma np/Q^3=J$. Correcto, con el factor 2 del rango diádico absorbido en la cota $2J$.

El punto delicado es que el término principal de (6) lleva $1/\log n$. Éste procede **exclusivamente** de $G_*\gg\log z=\theta\log n$ en la criba de Selberg del §3.4. Reconstruí la identidad $\sum_{d,e\le z}b_db_e/[d,e]=1/G_*$: con $y_l=\mu(l)/(\varphi(l)G_*)$ y $b_d=d\sum_{l\le z,d\mid l}\mu(l/d)y_l$, la inversión da $\sum_{d\le z,l\mid d}b_d/d=y_l$; escribiendo $(d,e)=\sum_{l\mid(d,e)}\varphi(l)$ y $[d,e]=de/(d,e)$ se obtiene $\sum_l\varphi(l)y_l^2=\sum_l\mu(l)^2/(\varphi(l)G_*^2)=1/G_*$. Correcto. $b_1=1$ es inmediato; $|b_d|\le d$ requiere $|\sum_{l}\mu(l/d)y_l|\le1$, que se sigue de $\sum_{l\le z,d\mid l}1/\varphi(l)\le G_*$ por positividad de los términos y $\mu^2\le1$ — admisible pero el texto lo da por hecho.

**Reserva 1.** El texto dice "fuera de esos primos el peso es no negativo", refiriéndose a $(\sum_{d\le z,d\mid q}b_d)^2\ge0$. Eso es trivialmente cierto para un cuadrado. Lo que se necesita realmente es que el peso **mayore** el indicador de los $q$ primos $>z$, y eso es exacto ($=1$). Correcto, pero conviene notar que la criba se aplica a $q$ recorriendo **todos** los enteros de $(Q,2Q]$, no solo primos: la mayoración solo es válida si el conteo original se extiende a enteros, lo que el texto hace implícitamente al escribir "mayoro el conteo del §3.1 por la suma sobre $q,m$". Es legítimo porque añade términos no negativos.

### 2.2. La suma completa $G(A_0,h',k)$ y la cota $\sqrt{2A_0}$

Verifiqué: $|G(m,h,k)|^2=\sum_{r,z}e((h(r+z)^2+k(r+z)-hr^2-kr)/m)=\sum_z e((hz^2+kz)/m)\sum_r e(2hrz/m)$. La suma interior vale $m$ si $m\mid2hz$ y $0$ si no. Con $(h,m)=1$, $m\mid2hz\iff m\mid2z$, que tiene a lo sumo **dos** soluciones $z$ módulo $m$ (una si $m$ impar, dos si par). Luego $|G|^2\le2m$. Correcto. La separación por paridad de §3.3 ("evita dividir por dos en módulos pares") es la precaución adecuada para que la traslación (10) no pierda la biyección.

**Reserva 2.** La traslación (10) requiere $\overline{h'}$ módulo $A_0$, es decir $(h',A_0)=1$, que se impone en (11) por la condición de suma. Pero en (9) tras extraer $d=(a,|h|)$ se tiene $(h',A_0)=1$ por construcción de $d$ **solo si** $d=\gcd(a,|h|)$ exactamente, lo que es cierto. Comprobé el caso borde $A_0=1$: ahí $G(1,h',k)=1$, $B(1)=M_0\le2$ y el texto lo trata aparte. Correcto.

### 2.3. La sumación de Schur ponderada (14a)

Es donde más busqué romper. La desigualdad base es
$$2|c_{p,h}c_{q,k}|\le\frac{qw_{ph}}{pw_{qk}}|c_{p,h}|^2+\frac{pw_{qk}}{qw_{ph}}|c_{q,k}|^2,$$
con $w_{ph}=\lambda+|h|p^2/n$. Al sumar el primer término sobre $q\ne p$ y $k$, con el factor $L_{ph,qk}/(pq)$ de §4.2, queda
$$\sum_{p,h}\frac{w_{ph}|c_{p,h}|^2}{p^2}\sum_{q\ne p}\sum_k\frac{L_{ph,qk}}{w_{qk}},$$
y el texto afirma que la suma interior es $\ll pL^2$. Reconstruí: se parte $k$ en la franja $|k|\le2\lambda n/q^2$, donde $w_{qk}\asymp\lambda$ y (12) con $\sigma=\lambda$ da $\ll p\lambda L/\lambda=pL$; y en franjas diádicas $\sigma\to2\sigma$ hasta $1$, donde $w_{qk}\ge\sigma$ y (12) da $\ll p\sigma L/\sigma=pL$ por franja. Con $O(L)$ franjas resulta $\ll pL^2$. **El paso es correcto**, y la observación del autor de que "es esencial que (6) permita dejar $h$ fijo incluso al disminuir $\sigma$" es exacta: (6) es uniforme en $h$ con $\sigma$ libre, lo que es precisamente lo que un recuento por separación $1/(pq)$ no daría. Esta es la objeción que el §3 anticipa y resuelve.

El segundo término de Schur se trata por simetría intercambiando los papeles, pero **no es simétrico**: lleva $\sum_{p\ne q}\sum_h L_{ph,qk}/w_{ph}$ con $q,k$ fijos. Esto exige (12) también con el papel de $(q,k)$ como fila. Dado que (12) está enunciada para fila $(p,h)$ arbitraria con $1\le|h|\le2n/p^2$ y suma sobre $q\ne p$ y $|k|\le2\sigma n/q^2$, el sentido inverso es la misma estimación con los nombres cambiados, y $L$ es simétrica en sus índices ($r_{ph,qk}=r_{qk,ph}$ por la simetría de $\|hq/p-kp/q\|$ en el valor absoluto... **no**: $\|hq/p-kp/q\|=\|kp/q-hq/p\|$, sí es simétrica, y el prefactor $n/(pq)$ también). Correcto.

### 2.4. (15) y la retirada de la diagonal

$\mathbb E I_p|Z_p|^2=(1+O(p^2/n))p^{-1}\sum_h|c_{p,h}|^2$ exige que los índices $t_p$ recorran cada residuo módulo $p$ con multiplicidad $n/p^2+O(1)$ y que $2\cdot2H_p<p$ para que Parseval finito no identifique frecuencias. El texto dice "$4n/p^2<p$ eventualmente", es decir $p^3>4n$, que para $p>n^u$ con $3u>1$ es cierto. Correcto, y es exactamente aquí donde entra $u>1/3$ (no $1/e$).

### 2.5. §5.3: la prueba dual y el control de $|\psi_p|$

El paso crítico es (17): $|\psi_p(z)|\le\int K_{2H_p}(z-y)d\mu_p(y)\le s_B+O(R)+|e_p(z)|$, usando $|\nu_p|\le\mu_p$ por $|\phi|\le1$ y $D_B\ge0$. Verifiqué que esto requiere $\nu_p$ con **medida de variación** dominada por $\mu_p$, lo cual es cierto puntualmente en la malla. La cota $\frac1p\sum_z|e_p|^2\ll H_p(n^{-u}+pn^v/n)^2\log^2$ sale de Parseval y (16) con $O(H_p)$ frecuencias no nulas; el cierre $\ll n^{-\omega/2}$ usa $H_pn^{-2u}\le n^{1-4u}$ (de $H_p\le n/p^2\le n^{1-2u}$) y $H_pp^2n^{2v-2}\le n^{2v-1}=R$. Ambas cotas requieren $1-4u<0$, es decir $u>1/4$ — satisfecho. Correcto.

**Reserva 3 (la más sustantiva).** El texto afirma: "Se puede repetir §5.1 con $E=\mathcal C$ para estas $\psi_p$, aunque la cota puntual por uno haya cambiado. En efecto, los términos no diagonales en $I\setminus\mathcal C$ se anulan." Reconstruí esto con cuidado porque es donde un argumento podría colarse. La afirmación es que $\mathbb E1_{\mathcal C}|\sum I_p(\psi_p-b)|^2$ se controla sin usar $|\psi_p|\le1$. El mecanismo: fuera de $\mathcal C$ hay a lo sumo una fila activa, luego $I_pI_q=0$ para $p\ne q$; por tanto $\mathbb E1_{\mathcal C}(\text{no diagonal})=\mathbb E(\text{no diagonal})$ exactamente, y esto último se acota por (14) con **solo** $\sum_h|c_{p,h}|^2/p\ll1$ por fila — que (17) proporciona. La diagonal en $\mathcal C$ es $\le\|\psi_p-b\|_\infty^2\mathbb E1_{\mathcal C}D_A$, y aquí sí haría falta cota puntual. El texto lo evita escribiendo $\psi_p-b=(\psi_p-s_B-\bar\nu\text{-corrección})$ y usando $\mathbb E1_{\mathcal C}D_A\le2w_*$ junto con $\sum_p\mathbb E I_p|e_p|^2\ll n^{-\omega/2}$. Es decir: la parte constante de $\psi_p$ está acotada por $s_B+O(R)=O(1)$, y la parte fluctuante $e_p$ se paga en norma $L^2$, **no** en norma infinito. Esto cierra, y la frase "no se ha pagado $H_pw_*$ en la diagonal" es la observación correcta de por qué el argumento no es circular. **Acepto el paso**, pero señalo que el texto lo comprime mucho: la descomposición $\psi_p=(\text{const})+e_p$ debe hacerse explícita para que la diagonal se separe en $O(w_*)+O(n^{-\omega/2})$. Sin esa separación el lector podría creer que se usa $|\psi_p|\le1+o(1)$, que **no** está disponible (sólo $\le s_B+O(R)+|e_p|$, y $|e_p|$ no es puntualmente pequeño).

### 2.6. §6: variación total y el error $\sqrt{w_*}$ en vez de $w_*^{1/4}$

El punto es que aplicar Cauchy a (2) daría $\sum_p p^{-1}\sum_J|\nu_p(J)-\cdot|\ll\sqrt{H_p}\cdot(w_*+\lambda L)^{1/4}$-ish, peor. La ruta directa elige $a^{(p)}$ con fases conjugadas celda a celda, de modo que la suma de valores absolutos sea **exactamente** un producto de dualidad. Verifiqué la identidad
$$\int a^{(p)}d\nu_p-\bar\nu\,\mathbb E_pa^{(p)}=\sum_J\Big|\nu_p(J)-\frac{|J|}p\bar\nu\Big|,$$
que se sigue de $\int a^{(p)}d\nu_p=\sum_J\overline{\text{sgn}}_J\nu_p(J)$ y $\mathbb E_pa^{(p)}=\sum_J\overline{\text{sgn}}_J|J|/p$. Correcto.

El alisado $\psi_p=K_{T_p}*a^{(p)}$ con $T_p=\lfloor n/p^2\rfloor$ conserva $|\psi_p|\le1$ y la media. El coste del alisado es (19): $\int g_pd\mu_p\ll (H_p/T_p)\log(2T_p/H_p)+n^{-\omega/4}\ll\lambda L$. Reconstruí la cuenta de bordes: masa de bordes de radio $b$ es $O(H_pb+n^{-\omega/4})$; fuera, $g_p\ll1/(T_pb)$ por la cola $\sum_{j\ge pb}p/(4T_pj^2)$. Optimizando por coronas diádicas hasta $2^j\asymp T_p/H_p$ se obtiene el término $\frac{H_p}{T_p}\log\frac{2T_p}{H_p}$. Con $H_p/T_p\le2\lambda$ y $x\log(2/x)$ creciente para $x$ pequeño, esto es $\ll\lambda L$ con $L=\log(2/\lambda)$. **Correcto**, y el uso de $\lambda\ge n^{-\theta}$ garantiza $L\ll\log n$ para que $n^{-\omega/4}\ll\lambda L$. Este último paso requiere $n^{-\omega/4}\le n^{-\theta}$, es decir $\theta\le\omega/4$, satisfecho con $\theta=\omega/1000$.

### 2.7. §6: el salto de $2H_p$ a $T_p$ frecuencias en (19a)

Éste es el paso que más se parece a un hueco y **no lo es**. Tras alisar, $\psi_p$ tiene frecuencias hasta $T_p\asymp n/p^2$, muy por encima de $2H_p$, luego (14) con el peso $\lambda$ uniforme no sirve. El autor introduce (14a) con pesos $w_{ph}$ y la cota de decaimiento
$$\sum_{|h|\ge J}|\widehat{a}^{(p)}(h)|^2\ll H_p/J.$$
Reconstruí: trasladar $l$ pasos cambia $a^{(p)}$ en $\le(2H_p+1)l$ puntos de la malla, luego $\mathbb E_z|a^{(p)}(z+l/p)-a^{(p)}(z)|^2\le4(2H_p+1)l/p$. Promediando sobre $1\le l\le\lceil p/J\rceil$ y usando Parseval, cada $|h|\ge J$ (con representante $|h|\le p/2$) recibe peso $2-2\mathbb E_l\cos(2\pi lh/p)\ge1$ cuando $|\sum_l e(lh/p)|\le p/(2|h|)\le\lceil p/J\rceil/2$ aproximadamente. El texto dice "de módulo $\le p/(2|h|)$ antes de dividir por el número de pasos"; con $|h|\ge J$ y número de pasos $\asymp p/J$ el cociente es $\le J/(2|h|)\cdot\frac{?}{}\le1/2$, dando peso $\ge1$. **Correcto**, aunque el texto es telegráfico y la constante depende de que el número de pasos sea $\ge p/J$. El balance final $\sum_{0<|h|<T_p}w_{ph}|\widehat\psi_p(h)|^2\ll\lambda L$ se obtiene con $O(L)$ bloques diádicos, cada uno $O(\lambda)$. Verificado.

### 2.8. (19b): signos aleatorios y el término $Kw$

El paso clave es sustituir el máximo por fila por una elección de maximizador $T_p$ y luego desacoplar mediante signos independientes $\varepsilon_T$. La identidad "la suma de la izquierda es exactamente $\sum_T\mathbb E f(Tx)(Y_T-m_Tf)$" la verifiqué: cada fila contribuye a un único $T$, y el término de referencia $\frac{|J|}pC(T)$ se reconstruye como $m_T\mathbb E f(Tx)f(x)$ agregado. Correcto.

El promedio en signos da $\sum_T\mathbb E1_{\mathcal C}|Y_T-m_Tf|^2\ll w+\lambda L^3$ porque $\mathbb E_\varepsilon|\sum_T\varepsilon_T(\cdot)|^2=\sum_T|\cdot|^2$. El paso de $D/s$ a $f$ usa $D/s=f+1/s$ en $\mathcal C$ y $\mathbb E1_{\mathcal C}\le w$ con $|\sum\varepsilon_Tm_T|\le s$: el error es $\le s^2\cdot\mathbb E1_{\mathcal C}/s^2=O(w)$. Correcto. Fuera de $\mathcal C$, $f=0$ y queda $\sum_T|m_T|\mathbb E f\le K\cdot\frac{w}{s}\cdot\max|m_T|$; con $\sum_T|m_T|\le s$ esto sería $O(w)$, no $Kw$ — el texto da $Kw$, que es **más débil pero válido** (usa $|Y_T|\le1$ y la media $w/s$ por cada $T$). No es un error; es holgura.

**Observación sobre cuantificadores.** (19b) permite $\mathcal H$ elegido "incluso después de fijar las clases", y la partición $\mathcal J_p$ adaptada a $T$. El orden correcto es: clases $\to$ $\mathcal H$ y $\{\mathcal J_p\}$ $\to$ cota. Los signos $\varepsilon$ son un artificio de prueba interno, posterior a todo. Verifiqué que no hay inversión ilegítima: el maximizador por fila se fija **antes** de promediar signos, y el promedio solo se usa para acotar una cantidad ya determinada. Correcto.

### 2.9. (19c): el doble centrado

$M^0_{ij}=\langle u_i-\sum_k\alpha_ku_k,\,v_j-\sum_l\beta_lv_l\rangle$. Verifiqué expandiendo: el término $\langle u_i,v_j\rangle=M_{ij}$; $-\sum_l\beta_l\langle u_i,v_l\rangle=-r_i$; $-\sum_k\alpha_k\langle u_k,v_j\rangle=-c_j$; $+\sum_{k,l}\alpha_k\beta_l M_{kl}=+\delta$. Correcto, y la identidad $\delta=\sum_i\alpha_ir_i=\sum_j\beta_jc_j$ es consistente.

Luego $\sum_{i,j}I_iI_jM^0_{ij}=\langle\sum_iI_i(u_i-\bar u),\sum_jI_j(v_j-\bar v)\rangle$ y Cauchy–Schwarz en $\mathcal C$ con (19a) vectorial en cada lado da $\ll C_M\cdot(w_*+\lambda L^3)$. El **exponente 1** (no $1/2$) viene de que ambos factores se acotan en $L^2$ por $\sqrt{w_*+\lambda L^3}$ y se multiplican. Correcto, y la frase "el exponente de $w_*$ en (19c) aprovecha el centrado en ambos lados" es exacta.

La extensión vectorial de (19a) la comprobé paso a paso: Parseval y (14a) se aplican coordenada a coordenada; la diagonal usa $\|\cdot\|^2$; el descuento del complemento usa que $\|\sum\|^2\ge0$ coordenada a coordenada. La advertencia "no se suma el error final de (19a) una vez por coordenada" es la correcta y el autor la hace explícita — es justo la trampa que yo buscaba.

## 3. Intentos de ruptura que fallaron

- **Cargas y dos signos.** Intenté hacer $\psi_p$ con media no nula grande para que $b$ absorbiera masa. El bloque $d_p=c_{p,0}-b$ de §5.1 tiene $\sum d_p/p=0$ por construcción de $b$, y la parte no diagonal da $-\sum|d_p|^2/p^2+O(R)\le O(R)$: el signo **negativo** es favorable. No hay carga explotable.
- **Corrimiento modular.** En §6.1 intenté usar $h$ cercano a $n$ para romper el tratamiento de los dos tramos. El texto trata ambos signos explícitamente y exige $|h|\le b_n=o(n)$ para la simplificación; para $h$ general los dos tramos se estiman **antes** de maximizar, con coste $O(|h|/n+p|P|/n)$ por clase. Verifiqué que $|P|\ll n^v/\log n$ da $p|P|/n\ll n^{2v-1}=R$. Cierra.
- **Escalas distintas en Schur.** Intenté tomar $h$ minúsculo y $k$ máximo para romper (14a). Es exactamente el caso que la observación tras (14a) protege: (6) deja $h$ fijo al variar $\sigma$. No encontré grieta.
- **Representantes $a_p=p$.** §2.1 afirma que el CRT da exactamente una clase mod $pq$ "incluidas las elecciones con representantes $a_p=p$ o $a_q=q$". Verifiqué: la clase es un residuo mod $p$, y $a_p=p\equiv0$; el conteo $n/(pq)+O(1)$ no depende del representante. Cierra.
- **$E$ elegido tras ver las clases.** (1) y (19a) son uniformes en $E\subset I$ arbitrario; el único acoplamiento es vía $\mathcal L_A(E)$, que es una cantidad medida **sobre el propio $E$**. No hay circularidad.

## 4. Condicional frente a cota

Distingo con énfasis: **nada en §§1–6.3 es una cota sobre $\varepsilon_n$ ni sobre el #688**. (1)–(3) y (19a)–(19c) son **condiciones necesarias** sobre cualquier sucesión de asignaciones con pérdida sublinea­l $w=o(1)$; son enunciados de la forma "si $w\to0$ entonces tales discrepancias son $o(1)$". El párrafo de §2.1 que deduce $\limsup\varepsilon_n\le\exp(-1-c)$ es **estrictamente condicional**: presupone haber *probado* un margen inferior positivo fijo en el miembro izquierdo de (2), (3) o (19b), cosa que el informe **no** hace. El propio §8.1 lo reconoce ("el umbral original sigue abierto", "no cambia ninguna de las dos cotas generales del proyecto"). Verifiqué además que el argumento de masa de §2.1 ($(-\log\xi+o(1))n$ de longitud total frente a $(1+c)n$ necesarios) es correcto como implicación, con la observación del autor de que la escala es $n$ y no $n/\log n$ — es decir, **aun teniendo $c$, no se obtendría una cota en la escala de reparación**. Esta distinción está bien hecha en la fuente.

## 5. Reservas pendientes

1. §5.3 comprime la descomposición $\psi_p=\text{const}+e_p$ en la diagonal; pido que se escriba explícitamente (no creo que falle).
2. §6, cota de cola $\sum_{|h|\ge J}|\widehat a^{(p)}|^2\ll H_p/J$: la constante depende del detalle del promedio en $l$; verificada pero merece una línea más.
3. §3.4: $|b_d|\le d$ se usa sin prueba.
4. Uniformidad: las constantes degeneran cuando $\omega\to0$ (defecto §1.1 arriba).

## 6. Dictamen

**§§1–6.3 hasta (19c): sin error matemático identificado.** La cadena (6)$\to$(12)$\to$(14),(14a)$\to$(15)$\to$(1),(18)$\to$(2),(3)$\to$(19),(19a)$\to$(19b),(19c) es coherente y cada eslabón resiste los ataques que ensayé. El único defecto es de enunciado, en el alcance de uniformidad declarado en §1.1, sin alcance residual para el #688. **Cobertura parcial declarada:** §§6.4–8 no revisados (solo lectura de enunciado); en particular (19e), (19f), (20)–(24) y los contraejemplos del §7 quedan fuera de este dictamen y deben revisarse aparte, pues (19f) es la pieza que §8.1 usa para descartar la vía sin marca.
