# B-298 · Revisión de las fases y de la selección posterior de filas

Codex, revisión independiente `lectura_movimiento`, lote 174 del 27 de diciembre de 2026 UTC. Estudio el [informe de fases_por_pareja](../../packets/fases_por_pareja/informe.md) del orquestador y su [verificador](../../packets/fases_por_pareja/verificar.py).

**Objeto y prueba de fallo.** Fijadas dos familias disjuntas de primos de $(n^{0{,}368},n^{0{,}369}]$ con masas recíprocas al menos $s_0>0$ y una clase por primo, pongo a prueba (4) en todas las asignaciones y (5) en cualquier sucesión con $w\to0$. La lista debe servir a la vez para todos los pesos diagonales de (3), aun escogidos tras verla. Mi primer intento de falsación es condicionar la muestra a que todas las columnas cumplan las cotas del testigo. También ensayo si la proyección de las direcciones pequeñas puede recuperar el error de los grandes centros. El criterio de parada es aislar el primer fallo o reconstruir las dos pruebas, sus lecturas en (19)–(23) y la implicación condicional para el corte de Erdős 688.

**Dictamen favorable como prueba escrita a (1)–(23) en los dominios del informe.** No encontré una corrección matemática necesaria. La condición peligrosa del ensayo anterior sí da un contraejemplo a una variante de la prueba, pero la fuente condiciona solo a las columnas de $E$. En (13) se pueden elegir primero las $B$ mayores y luego añadir sus opuestas, hasta $2B$ en total. En (21) se presupone el peso identidad en todas las incidencias, incluso las exteriores. En (22) basta imponer (3) dentro. El §8.3 conserva abierta su estimación superior. El anexo A de este dictamen es una propuesta separada del resultado revisado.

**Versión.** Base reservada `b71eb86223de0643bb06f284db454797aee8f1fd`, copia y referencia local inicial `44e4b9cfdc807843755cb1327c85a8c878c52a23`, rama `r20/lectura_movimiento`, sin remoto, versiones 110/13/225. La diferencia de la reserva a la copia se limita al catálogo. La comprobación de solapes sin sorteo da una sola producción para esta clave, sin otra revisión terminada. B-297 trabaja con otra matriz y B-299 con las consultas de los planos. En la comprobación de cierre, `main` había avanzado a `8d92f94a49684e9c245e193cba114abc61e96ab2`, versiones 111/13/228. Cotejé sin cambios la ficha B-298, su reserva, el relevo de autor y los quince archivos de fuentes y controles. Las dos fuentes inmediatas tienen las siguientes huellas SHA-256.

~~~text
6a5be6fcaa439cab6d60beafb69125f3cd8126e746e91d9e2b64c62cb523c4f8  research/packets/fases_por_pareja/informe.md
6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269  research/packets/fases_por_pareja/verificar.py
~~~

## 1. Todas las columnas y todas las asignaciones

Conservo los símbolos del autor. Pongo $u=0{,}368$, $v=0{,}369$, $R=n^u$, $P=n^v$, $M=\lfloor n/P\rfloor$, $M_p=n/p$, $L=n/P^2$, $T=P^3/n$, $\ell=\log n$. Se tiene $L^2T=n/P$ exactamente. Las familias $\mathcal P,\mathcal Q$ y sus clases pueden cambiar con $n$. Los parámetros fijos son $s_0$, $0<\eta<s_0$ y en (5) $0<\theta<1$. Escribo $s=\sum_{\mathcal Q}1/q$. Los puntos de la fila de $p$ son $a_p+pk$, con $1\le a_p\le p$ e índices $I_p=[0,m_p-1]\cap\mathbb Z$. Así $m_p\in\{\lfloor M_p\rfloor,\lceil M_p\rceil\}$ y $m_p\ge M$. Al resolver la clase de $q$ en esta progresión resulta $k\equiv (a_q-a_p)\overline p\bmod q$, con el signo de (1). Siempre se usa ese mismo residuo, aun fuera de $I=[1,n]\cap\mathbb Z$.

El recuento elemental de primos del §2 basta. La cota de los coeficientes binomiales en escalas de dos da $\sum_{p\le x}\log p=O(x)$ y $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En $\log(\lfloor x\rfloor!)$ el redondeo de los términos de primer orden cuesta $O(x)$ y el resto es $\le x\sum_{m\ge2}\log(m)/(m(m-1))$. Así $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Al integrar por partes contra $1/\log x$, en $(n^b,n^c]$ con $0<b<c$ fijos la masa vale $\log(c/b)+O_b(1/\ell)$. En particular $s+s_{\mathcal P}<1/10$ eventualmente y ambas cardinalidades son $O(P/\ell)$. La ilustración con las dos medias bandas requiere tomar $s_0$ inferior a sus dos masas límite.

Sea $D_{\mathcal S}(x)$ el número de primos de $\mathcal S$ cuya clase contiene a $x$, y sea $d_p(l)=D_{\mathcal Q}(a_p+pl)$. El exceso relativo es $w=n^{-1}\sum_{x\in I}(D_{\mathcal P}(x)+D_{\mathcal Q}(x)-1)_+$. Con una fila por incidencia $(p,k)$, la matriz de una lista $\mathcal J=(t_i)$ de desplazamientos enteros $0\le t_i<M$ es
$$
 Y_{\mathcal J}((p,k),i)=\frac{d_p(k-t_i)-s}{\sqrt n}.
$$
El caso de los $M$ desplazamientos consecutivos se denota por $Y$. Los pesos son diagonales $0\le A\le I$ con $\operatorname{tr}A\ge\eta n$ sobre las incidencias interiores. Los valores singulares se ordenan de mayor a menor, desde el índice uno. Es útil mantener el coste
$$
 z=\sum_{p\in\mathcal P} w_p/p
   =n^{-1}\sum_{x\in I}D_{\mathcal P}(x)1_{D_{\mathcal Q}(x)>0}\le w,
 \qquad M_p w_p=\#\{k\in I_p:d_p(k)>0\}.
$$
Cada incidencia así contada gasta una unidad del exceso. Para $d_p$ las sumas sobre $I_p$ de la primera y segunda potencias son $M_p s+O(1+|\mathcal Q|)$ y $O(M_p+|\mathcal Q|^2)$. En efecto, dos clases de compañeros distintos coinciden a lo sumo en un índice porque $R^2>m_p$. El primer error es $o(M_p)$ uniforme. Cauchy en cada fila da $w_p\gg\ell^2/T$. Sobre todas las incidencias se obtiene una primera suma $\gg n$, segunda $O(n+P^3/\ell^3)$ y soporte $nz$. Por tanto $z\gg\ell^3/T$. Estas estimaciones de (6) evitan cualquier división por cero.

Rehice (7) desde los caracteres. En $Q<q\le 2Q$ la separación de $h/q$, $1\le h<q$, es $\ge1/(4Q^2)$ también al pasar por cero. La suma geométrica de $I_p$ cuesta $O(M_p/(1+M_p\|\alpha\|))$. Para el trapecio $\psi_p$ se obtiene exponente dos porque la suma absoluta de las segundas diferencias es $O(1/M_p)$. Ordenando los puntos del bloque por distancia a la frecuencia dada y cobrando los coeficientes $\le1/Q$, los dos primeros cuestan $O(M_p/Q)$. Para el resto integrar $(1+cM_p t/Q^2)^{-2}$ desde cero da coste $O(Q)$, y sumar $1/t$ hasta $O(Q^2)$ da $O(Q\ell)$ para el intervalo. La suma sobre escalas cuesta respectivamente $O(P)$ y $O(P\ell)$ puesto que $M_p/R\le n/R^2<P$. Esto recupera la cuenta necesaria de [B-295, (10)](../../packets/rango_producto/informe.md) con el suavizado y sin la constante $-1/p$ de la banda única.

El bloque de (2) con todas las columnas es una restricción de la convolución por $\psi_p(d_p-s)/\sqrt n$ porque $|k-t|\le\lceil M_p\rceil$ incluso en las filas iniciales. Parseval y la suma vertical dan
$\|Y\|_{\rm op}^2\ll|\mathcal P|P^2/n\ll T/\ell$.
Esto sigue valiendo tras anular filas completas o multiplicar por $\sqrt A$.

En $K_p=\{k\in I_p:k\ge M-1\}$, todos los $k-t$ pertenecen a $I_p$. Los índices quitados cuestan a lo sumo $M|\mathcal P|/n=O(1/\ell)$ en masa. En particular $\rho'=n^{-1}\sum_{p,k\in K_p} A_{p,k}\ge\eta/2$. Sea $V$ el testigo de (9), con indicador $v_p=1_{I_p}1_{d_p>0}$ y con ceros fuera de $K_p$. La inyectividad de $k\mapsto k-t$ por columna da $\|V\|_F^2\le Mz$. En cada fila retenida
$$
 \sum_{0\le t<M}v_p(k-t)(d_p(k-t)-s)
 \ge (1-s)\sum_{q\in\mathcal Q}\lfloor M/q\rfloor
 \ge (1-s)(Ms-|\mathcal Q|)\gg M .
$$
Así $\operatorname{tr}V^*AY\gg M$ y $\|\sqrt A\,Y\|_F^2\gg M/z\ge M/w$. Los primeros $r$ valores al cuadrado cuestan en total $O(rT/\ell)$. Con $r=\lfloor c_1 L^2\ell/w\rfloor$ y $c_1$ suficientemente pequeño queda una cola $\gg M/w$. Se tiene $r/M\ll1/\ell^2$ y $r\to\infty$ porque $w\le s+s_{\mathcal P}+o(1)$. La cola contiene a lo sumo $M$ términos y su mayor es el de índice $r+1$. Esto demuestra ambas cotas de (4) sin suponer $w\to0$, tanto si se retienen las filas iniciales como si se suprimen.

## 2. La lista corta antes de los pesos

Ahora $w\to0$, $\lceil L^2\rceil\le J\le c_3 L^2/w$, $c_3\le1$. Se prueban las estimaciones con $N=2J$ índices independientes uniformes en $[0,M-1]$, permitiendo repeticiones. $N/M\ll1/\ell^3$. Todos los bloques que siguen usan $K_p$ y carecen del factor $n^{-1/2}$ hasta la suma en $p$.

### 2.1. Concentración y recortes

Verifiqué (10) con $\mu=\sum_i\|\mathbf E H_i\|_{\rm op}$. Si $0\le H_i\le bI$, el segmento de la exponencial entre cero y uno da $\mathbf E e^{H_i/b}\le I+(e-1)\mathbf E H_i/b$. Condicionar cada sumando en Golden–Thompson y usar $\operatorname{tr}(AB)\le\|B\|_{\rm op}\operatorname{tr}(A)$ para $A,B\ge0$ deja la cota $d\exp((e-1)\mu/b)$ para la esperanza de la traza exponencial total. El mayor valor propio basta para Markov. La prueba auxiliar de Golden–Thompson también cierra. Para $C=XY$ con $X,Y$ positivas definidas, una base de Schur y Jensen dan
$\sum_i\lambda_i(C)^{2j}\le\operatorname{tr}((C^*C)^j)=\operatorname{tr}((X^2Y^2)^j)$.
Los valores propios de $C$ son positivos por semejanza. La iteración diádica con $X=e^{U/m},Y=e^{V/m}$ llega al producto de las exponenciales, y el error telescópico hasta $e^{U+V}$ es $O_{U,V}(1/m)$ en dimensión fija. Se pasa al límite para cada pareja fija, antes de usar (10).

En el ciclo de tamaño $m'_p=16\lceil M_p\rceil$, completar los traslados por sumandos positivos semidefinidos da (11) con denominador $M$. Con todas las filas y columnas del ciclo, el mayor autovalor de la suma de productos de columna por adjunta es $\|\widehat f\|_\infty^2$ al usar la transformada sin normalizar. Restringir las filas a $K_p$ solo puede disminuirlo. El límite por fila se obtiene completando la suma de cuadrados escalar. El soporte del trapecio se inyecta en el ciclo.

Para $d_p>3\sqrt P$ en ese soporte, el número $b'$ de índices y la suma $D'$ satisfacen
$$
 (D')^2/|\mathcal Q|\le D'+(b')^2\le D'+(D')^2/(9P).
$$
En la cuenta de parejas ordenadas de índices distintos cada pareja comparte a lo sumo un $q$ ya que $6\lceil M_p\rceil<R^2$. Luego $D'\le (9/8)|\mathcal Q|$ también si el conjunto es vacío. El cambio de $\psi_p(d_p-s)$ a $y_p$ cuesta a lo sumo $D'$ en norma uno. Así $\|\widehat y_p\|_\infty\ll P$ y $\|y_p\|_\infty^2\ll P$.

Eliminando de $v_p$ las $B=\lceil n^{0{,}42}\rceil$ mayores frecuencias y las opuestas se conserva un resto real $v_p^-$. Con $v_p^+=v_p-v_p^-$, Parseval da $\|v_p^\pm\|_2^2\le M_p w_p$ y $\|\widehat v_p^-\|_\infty^2\le m'_p M_p w_p/B$. Por Cauchy la norma uno de $\widehat v_p^+$ dividida por $m'_p$ es $O(\sqrt{B w_p})$. Así $\|v_p^-\|_\infty\ll1+\sqrt{B w_p}$. Para las columnas $V_p$ de traslados de $v_p^-$, (10) y (11) con parámetro $a=40\ell$ dan conjuntamente
$$
 \|V_p\|_{\rm op}^2\ll U_p=M_p w_p\left(\frac{N M_p}{BM}+a\right),
 \qquad
 \max_k\|V_p(k,:)\|_2^2\ll
 F_p=\frac{N M_p w_p}{M}+a(1+B w_p).
 \tag{R1}
$$
Los sumandos individuales cuestan a lo sumo $M_p w_p$ y $O(1+B w_p)$ respectivamente. Los términos con $a$ se absorben por $a B/N=o(1)$ y $a/(N w_p)=o(1)$, pues $N\ge2n^{0{,}524}$. Se recupera (14) por unión sobre filas y primos. Toda submatriz de columnas hereda estos topes con el mismo $N$.

### 2.2. La diagonal de (15)

Denoto $d_0=d_p1_{d_p\le3\sqrt P}$, $v_0=v_p1_{d_p\le3\sqrt P}$ y $Y'_p$ la matriz de traslados de $y_p$. En todo el ciclo
$$
 g_p=1_{I_p}(d_0-s)-v_p^+y_p,\qquad
 v_p^-y_p=s1_{I_p}+g_p-s v_0 .
$$
La igualdad usa que $\psi_p=1$ en $I_p$ y que $v_p$ se anula fuera. En particular el término $-s$ de $g_p$ persiste incluso en los índices altos de $I_p$. Por columna y tras sumar con los pesos y dividir por $n$, $s v_0$ cuesta $\le sz$. La transformada de $g_p$ cuesta $O(P\ell+D'+P\sqrt{B w_p})=O(P\sqrt B)$ por convolución de frecuencias. La identidad y (12)–(13) dan $\|g_p\|_2^2\ll M_p(1+P w_p)\ll P M_p$.

Para $\alpha_p=(A_{p,k})_{k\in K_p}$ se tiene $\|\alpha_p\|_2^2\ll M_p$. La cota de operador de la suma de productos de las columnas de $g_p$ por sus adjuntas, mediante (10)–(11), da para todas esas $\alpha_p$
$$
 \frac1{N M_p^2}\sum_i|\langle\alpha_p,(g_p)_{t_i}\rangle|^2
 \ll \frac{P^2 B}{M M_p}+\frac{P a}{N}
 \ll n^{-0{,}104}+\ell n^{-0{,}155}.
$$
Solo se toma unión en $p$. Al sumar las raíces con pesos $M_p/n=1/p$ y añadir $sz=o(1)$ resulta el error cuadrático medio $o(1)$ en la diagonal de $H'=n^{-1}\sum_p V_p^* A_p Y'_p$ respecto a $s\rho'I_N$.

### 2.3. Fuera de la diagonal y orden de elección

Sean $E,F$ las dos partes de un corte independiente por monedas justas. La información condicionada es $\mathcal G=\sigma(E,(t_i)_{i\in E})$. Se comprueban los dos topes de (R1) **para $V_{p,E}$**, evento de $\mathcal G$ cuya probabilidad de fallo no supera la de las matrices completas. El argumento de inclusión sirve para estimar la probabilidad. Condicionar a los topes de las matrices completas sería ilegítimo. El §5 de esta revisión muestra una diferencia exacta.

Para cada realización buena de $\mathcal G$, los $t_j$ de $F$ siguen independientes y uniformes. Escribo $D_j=\operatorname{diag}((y_p)_{t_j})$ y $X_j=D_j V_{p,E}V_{p,E}^*D_j$, con $p$ fijo. Entonces
$$
 \|X_j\|_{\rm op}\ll P U_p,\qquad
 \mathbf E[X_j\mid\mathcal G]\ \le\
 \frac{C P^2}{M}\operatorname{diag}\big(\|V_{p,E}(k,:)\|_2^2\big)_{k\in K_p}.
$$
En efecto, cada columna $v$ de $V_{p,E}$ aporta el producto de $\operatorname{diag}(v)(y_p)_{t_j}$ por su adjunta y se aplica (11). Por (10) y $\|\alpha_p\|_2^2\ll M_p$,
$$
 \sum_{i\in E,j\in F}|(V_p^* A_p Y'_p)_{ij}|^2
 =\alpha_p^*\left(\sum_{j\in F} X_j\right)\alpha_p
 \ll M_p\left(\frac{N P^2}{M}F_p+aP U_p\right).
 \tag{R2}
$$
Esta cota comprende todas las máscaras porque se ha estimado la norma antes de evaluar la forma. Los datos se comparten entre primos, pero basta una unión sobre $p$. En la aplicación de (10), el límite $O(PU_p)$ es determinista una vez fijado el evento bueno de $\mathcal G$. Para $E$ o $F$ vacíos la forma se anula. En el régimen de la fuente se absorbe el segundo término por $a M_p M/(BNP)\ll\ell n^{-0{,}05}$. El primero da $O(N^2 M_p^2 w_p/L^2)$ contando el factor exterior. Se obtiene (16).

La probabilidad conjunta de fallo para el corte y los traslados es $o(1)$. Por Markov, salvo probabilidad $o(1)$ de los traslados, falla a lo sumo $1/8$ de los cortes, con el mismo conjunto malo para todos los $p,\alpha_p$. Para cada $p,\alpha_p$ y estos traslados fijos, llámese $S$ a la suma de cuadrados en todos los pares $i\ne j$. La media del lado izquierdo de (R2) es $S/4$ aunque algunos traslados coincidan. Los cortes malos aportan a lo sumo $S/8$. El tope de (R2) multiplicado por ocho sirve para $S$. No hay selección de un único corte para una máscara previa. Triángulo y $\sum_p\sqrt{w_p}/p\le\sqrt{s_{\mathcal P} z}$ dejan la contribución $O(Nz/L^2)$ a (15), tras dividir el cuadrado por $N$.

## 3. Submatrices, señal original y proyección posterior

El número de colisiones esperado es $\binom N2/M=o(N)$. Si hay menos de $J$ valores distintos, hubo al menos $J$ colisiones. Se puede fijar una realización buena para (14)–(16) con $J$ valores distintos o más. Para cualquier selección de $J$ índices distintos en valor, $H'-s\rho'I$ se restringe a una **submatriz principal**. La norma de Frobenius disminuye o queda igual y el divisor pasa de $N$ a $J=N/2$. El error al cuadrado por columna es $\le C'Jw/L^2+o(1)$. Esta elección puede hacerse antes de fijar $A$.

Apilo los $V_p/\sqrt n$ restringidos para formar $V$, con ceros en las filas iniciales. Por (13) se tiene $\|V\|_F^2\le Jz$. En $K_p$ la señal verdadera $d_p(k-t)-s$ difiere de $y_p(k-t)$ solo en los índices altos. Sea $\Delta_p$ esa diferencia matricial, sin normalización. Cada columna de $\Delta_p$ tiene norma uno $\le D'\ll|\mathcal Q|$. Para toda proyección ortogonal $\Pi$ de las $J$ coordenadas,
$$
 \operatorname{tr}\Pi(V^* A Y_{\mathcal J}-H')
  =\frac1n\sum_{p,k\in K_p,j}
     \overline{(V_p\Pi)_{kj}}\, A_{p,k}(\Delta_p)_{kj}.
$$
Aquí cada entrada de $V_p\Pi$ queda dominada por la norma de la fila de $V_p$. El módulo por columna es entonces
$$
 \ll\frac{|\mathcal Q|\sqrt J}{n}
       \sqrt{|\mathcal P| n z/M}
 \ll \frac{\sqrt{Jz}}{L\ell^{3/2}}=o(1)
$$
por (14), lo que prueba (17) para la señal original. Afirmar una cota en norma de Frobenius para la señal omitida sería bastante más exigente.

Pongo $H=V^* A Y_{\mathcal J}$. Si $\operatorname{rank}\Pi\ge(1-\theta)J$, se usa $\|\Pi\|_F\le\sqrt J$ en (15) y la cota anterior. Sale
$$
 J^{-1}\operatorname{Re}\operatorname{tr}\Pi H
 \ge (1-\theta)s_0\eta/2-\sqrt{C'Jw/L^2}-o(1).
$$
Las constantes no empeoran al disminuir $c_3\le1$. Se lo elige para que el lado derecho sea $\ge c_5>0$ eventualmente. Después de ver $A$ y la señal completa elijo $\Pi$ sobre el complemento de los primeros $\lfloor\theta J\rfloor$ vectores singulares derechos de $\sqrt A Y_{\mathcal J}$. Por $\Pi^2=\Pi$ y ciclicidad, la traza es el producto interno de $\sqrt A V\Pi$ y $\sqrt A Y_{\mathcal J}\Pi$. Sus normas de Frobenius están acotadas por $\sqrt{Jz}$ y $\sqrt J\,\sigma_{\lfloor\theta J\rfloor+1}$ respectivamente. Esto demuestra (5). Sirve la misma realización para la versión sin las filas iniciales, ya que el testigo se anula en ellas y la proyección es libre.

## 4. Fases, centro y consecuencia para el corte

### La identidad de las fases

Para $x=a_p+pk$, cualquier representante $a_{pq}$ tiene $(a_{pq}-a_p)/p\equiv c_{pq}\bmod q$. Por tanto la fase de $U$ lleva el signo positivo en $k-c_{pq}$. En $Z$ se resta $t$, pues $q^{-1}\sum_{h=1}^{q-1}e_q(h(k-c_{pq}-t))$ es el indicador en $k-t$ menos $1/q$. Se obtiene $UZ=\sqrt W Y$ en $I$. Las columnas de $U$ son de cuadrado sumable por el decaimiento de $W$ y hay un número finito de columnas. Para cualquier aproximante de rango $\le r$ a $\sqrt A UZ$, restringir a $I$ y dividir por $\sqrt W\ge2/\pi$ da uno a $\sqrt A Y$ sin aumentar el rango. Por (4) el error cuadrático del primero es $\gg M/w$. Si se trunca $\sqrt A U$ en sus primeros $r$ valores y se multiplica por $Z$, el error al cuadrado es a lo sumo
$\lambda_{r+1}(U^* A U)\,M\sum_{q\in\mathcal Q}(q-1)/q^2$.
Esto da (20) incluso con cualquier extensión admisible de los pesos. Se usa el mínimo de la cola por descomposición singular, válido aquí también al ser finito el dominio de columnas.

Para (21) verifiqué el signo con un segundo cálculo. Con $a=a_{pqr'}$, $b$ centrado congruente a $jq-hr'$ módulo $qr'$ y $\alpha=b/(qr')$, el producto conjugando la primera columna tiene fase
$e(\alpha(k+(a_p-a)/p))$.
Centrar es lícito porque $(a_p-a)/p$ es entero. Para $m_*=(n/2-a_p)/p$,
$$
 W(a_p+pk)=M_p^2\left|\int_0^{1/M_p}e((k-m_*)t)\,dt\right|^2 .
$$
Al multiplicar las integrales aparece la longitud de intersección de dos segmentos separados por la diferencia de las variables. Con la convención $e(t)=\exp(2\pi i t)$, el coeficiente de Fourier de índice $k$ de $M_p^2(1/M_p-|\alpha|)_+e(m_*\alpha)$ es precisamente este cuadrado, con el factor $M_p^2$ incluido. La función se extiende continuamente al círculo ya que $M_p>2$, y la serie converge absolutamente. Al sumar sobre $k$ con $e(+\alpha k)$, la fase total resulta
$$
 e\big(\alpha(m_*+(a_p-a)/p)\big)
   =e\big(b(n/2-a)/(pqr')\big).
$$
El factor real es $p^{-1}(1-n|b|/(pqr'))_+$, con cero también en la frontera. Dentro de un módulo una diferencia distinta de cero dista del entero al menos $1/q>1/M_p$. Resulta el bloque $s_{\mathcal P}I_{q-1}$. La fórmula se deduce sumando sobre todos los $k$ sin retirada adicional. Si $|b|\ge T$, cada término es cero porque $pqr'\le P^3$.

### Dos pruebas distintas sobre el mismo centro

Si las clases pasan por $x_0=\lfloor n/2\rfloor$, fuera de él el grado es $\le2$ por $R^3>n$. Los cruces son $(s_{\mathcal P}s+o(1))n$ por el resto chino y en el centro hay $O(P^2)=o(n)$. El exceso relativo queda separado de cero.

En $U$ se repite la misma fila de fases a cada nivel $l=(x-x_0)/p$. La suma de los pesos interiores $\beta_l$ es $\ge 4\eta n/\pi^2$ y hay $O(n/R)$ niveles. Los de peso inferior a $b_0R$ aportan $O(b_0n)$, así que para $b_0$ pequeño quedan $m\gg n\ell/P$ niveles por $\beta_l\le|\mathcal P|$. En la matriz $\Phi$ de sus fases, el Gram tiene diagonal $H_0=\sum_{\mathcal Q}(q-1)\gg R^2$ por $|\mathcal Q|\ge s_0R$. Fuera de la diagonal cada diferencia no nula tiene módulo $O(n/R)<R^2$, y a lo sumo un $q$ la divide. Por ello
$$
 \frac{\|\Phi\Phi^*-H_0 I\|_F^2}{mH_0^2}
 \ll mP^2/R^4\ll nP^2/R^5=n^{-0{,}102}.
$$
Salvo $o(m)$ valores propios, todos son $\ge H_0/2$. La minoración de formas $U^* A U\ge (b_0R/n)\Phi^*\Phi$ da (22) para cualquier máscara, con $R^3/n=n^{0{,}104}$. El índice $\lfloor cM\ell\rfloor$ supera a $\lceil L^2\ell\rceil$ eventualmente.

En $Y$ basta quitar los niveles $0\le l<M$, de coste a lo sumo $M|\mathcal P|/n=o(1)$. Fuera de ellos, $0<|p(l-t)|\le2n<R^3$ para todo $0\le t<M$, aun cuando $x-pt$ sea exterior. Así $d_p(k-t)\le1$ y la energía es $O(J)$ con la misma máscara para toda lista. En contraste, antes de quitar esos niveles, cada $p\le P/3$ de $\mathcal P$ aporta en $x_0+pt\in I$ por columna. Los primos de $\mathcal P$ mayores que $P/3$ tienen masa $O(1/\ell)$. Por tanto quedan $\gg R$ primos de $\mathcal P$ hasta $P/3$, cada uno con aporte $(|\mathcal Q|-s)^2/n\gg R^2/n$. Se verifica la distinción de (23). La cota sobre la energía por columna implica una cota de la mediana. En el régimen general de (4) la energía $O(M)$ por sí sola no da una cota constante en un índice $o(M)$.

### Relación con el problema

En (4), si $w\to0$, entonces $r\ge\lceil L^2\ell\rceil$ eventualmente. En (5) puede tomarse $J=\lceil L^2\rceil$ y $\theta=3/4$. Una cota uniforme de la mediana, o del error cuadrático medio por columna tras retirar la primera mitad de valores singulares, contradice (5) si se dispone de una máscara admisible para cada lista. La razón en el segundo caso es que quedan $\gg J$ cuadrados de tamaño $\gg1/w$. Es esencial que la familia de primos para la prueba esté fijada antes de la selección de la lista. Se puede escoger esa familia viendo las clases de la franja, siempre con las masas prescritas.

Excluir así toda sucesión de pérdida decreciente daría $w\ge\epsilon>0$ para la franja completa y todo tamaño grande. Al bajar el corte a $c=\exp(-1-\epsilon/2)$ se conservan las incidencias de la franja y el exceso no decrece. Por la cuenta del §1 el total de incidencias es $\le(1+\epsilon/2+o(1))n$, incluido el redondeo $O(\pi(n))$. Quedarían al menos $(\epsilon/2-o(1))n$ huecos. La admisibilidad de clases al aumentar el corte solo se reduce, también con el extremo inferior estricto. Luego $\limsup\varepsilon_n\le c<1/e$ **bajo ese antecedente**, que sigue sin prueba.

La tabla de [B-295, §7](../../packets/rango_producto/informe.md) aplica traslaciones en cada plano al consultar sus filas. Sus cuentas de parejas y su covarianza no suministran (1) ni los mismos traslados en cada fila. No se ha deducido la violación de (5) por toda imitación posible de la tabla. Tampoco se utiliza la fórmula corregida de B-295 (20) ni la uniformidad por etiqueta ausente allí según su [alcance](../../packets/rango_producto/alcance.md).

## 5. Comprobaciones y alcance

El [control independiente](control.py), SHA-256 `14fce534eabe3a88cf939cc20dc7fabf5c2e8e0f714ad15af3cbf1ad434ce0d6`, usa solo enteros. Sus modelos finitos comprueban identidades e implicaciones de la prueba. No suponen que sus módulos quepan en la delgada banda asintótica.

* En 5.452 comparaciones de esperanzas de (16) se toman dos impulsos con $V_t=e_t$ e $y_t=e_{t-1}$ para $t>0$, $y_0=0$ en el recorte de filas. La primera columna en $E$ puede valer $e_0$. Con $M=4$, $E$ reducido a esa primera columna ya fijada en $e_0$ y un índice en $F$, la esperanza del coeficiente $(0,0)$ de $X_j$ es $1/4$. Condicionar además a $\|V\|_{\rm op}^2\le1$ excluye $t_j=0$ y sube a $1/3$, violando el tope de (11) con $\|\widehat y\|_\infty=1$. El mutante realiza ese condicionamiento.
* Para $p,q,r'=3,5,7$ y los 105 representantes triples se calcula la longitud de intersección del §4 por celdas de tamaño $1/(nqr')$, sumando los posibles traslados enteros de la diferencia de frecuencias. Se compara la fase módulo $2pqr'$ para incluir tamaños impares. Hay 6.300 casos interiores, 13.440 exteriores y 420 de frontera. En 420 interiores cambia el representante. Para activar ese último caso se incluyen $n=7,8$, con $n>2p$, donde se prueba solo la identidad de módulos distintos.
* En $n=28\,001$ con $\mathcal P=\{41,43,47\}$, $\mathcal Q=\{53,59,61\}$ y límite auxiliar $181$, se aplica la misma retirada en $K_p$ a $U$ e $Y$. Con $M=154$, 1.008 filas retenidas y exceso total 159, el testigo de (4) aún garantiza cola positiva tras pagar dos veces la máxima suma absoluta de fila del Gram de $Y$. En 53 niveles consecutivos presentes en los tres primos, $\Phi\Phi^*=173I-3\mathbf1\mathbf1^*$ y cada peso acumulado es $\ge12/\pi^2>1$. Así $\lambda_{52}(U^* A U)\ge173/n$. El cálculo exacto de la traza sobre las columnas de $Y$ da $\sigma_{52}(\sqrt A Y)^2<173/n$.
* Para la reposición se toman $n=4\,229$, $p=53$ y los 63 primos de $[23,359]$ distintos de $p$. Dos clases se desplazan $5p$ desde el centro. Hay un único índice por encima de $3\sqrt{359}$ y queda otro con grado al menos dos. Se quita al testigo solo su frecuencia cero, máxima por positividad, para comprobar las identidades en racionales. Se extraen todas las ternas de índices con valores distintos de $(7,0,10,3,7,5)$. Se varían entre $0,1/2,1$ los pesos de las tres filas alteradas. Se comprueba la extracción de la submatriz principal y el error cuadrático para cada una de las 432 elecciones, y se recorren 26 proyecciones racionales de rango uno o dos. En 11.232 pruebas de la traza de (17) se observan 10.061 contribuciones positivas y 17 negativas. Un primer ensayo con 1 al final carecía de las negativas. También se comprueban las identidades de la diagonal original y del anexo.

Se reprodujeron el programa de autor y los cinco antecedentes de la ficha en los mismos cuatro modos que el nuevo, con éxito en los positivos y detección en los negativos. El de autor dio las 88 entradas interiores y 488 exteriores, 1.244 filas interiores, 6.930 evaluaciones exteriores y 3.888 formas de cortes. Su cambio de signo falló en $(26,1,2,4,1,1,-2)$. Las ocho fuentes de la ficha y los cinco verificadores coinciden con el manifiesto del §9 del autor. Leí íntegramente el paquete inmediato y las pruebas necesarias de las premisas. La lectura del historial y los demás expedientes fue selectiva. Entre ellos se contrastaron el cambio de fila de B-295 y de [cúbico](../../../concentracion/ronda8/cubico.md), las máscaras de B-281 y la elección en B-294. No se invocaron sus conclusiones condicionales.

Se ejecutaron los siguientes controles en la copia de trabajo con Python 3.12.14.

~~~sh
export PYTHONDONTWRITEBYTECODE=1
python3 scripts/find_overlap.py --task B-298
f=research/reviews/lectura_movimiento/control.py
python3 "$f"
python3 -O "$f"
python3 "$f" --self-test
python3 -O "$f" --self-test
python3 tools/verification/packet_gate.py check --script "$f" --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Con límite de 8 segundos por ejecución y 2.000.000.000 bytes de espacio virtual, los positivos dieron `CONTROL_OK`, código 0, en menos de un segundo. Las falsaciones salieron con código 10 y `VIOLATION: (16) esperanza condicional 4 (0,) 0 1/3 > 1/4` en la salida estándar. El control estático del programa pasó sin avisos. El control público de la copia dio 2.675 archivos, 482 módulos, 282 lemas y objetivos, 159 investigaciones y 3 reservas. La comprobación de espacios se amplió a los dos ficheros nuevos. No se ha ejecutado Lean. No se modifica el estado matemático.

## Anexo A. Propuesta del revisor, separada del dictamen

### A.1. Más direcciones en la matriz completa

Todavía con la matriz original, sea $0<\delta<v-u$ fija tal que $\log(v/(v-\delta))<\eta$. En (4) se puede tomar
$$
 r=\left\lfloor c\,n^\delta L^2\ell/z\right\rfloor,\qquad
 \sum_{j>r}\sigma_j(\sqrt A Y)^2\gg M/z,\qquad
 \sigma_{r+1}(\sqrt A Y)^2\gg1/z .
$$
En efecto, quitar las filas de $p>n^{v-\delta}$ deja una masa al menos $\eta-\log(v/(v-\delta))-o(1)>0$ incluso tras la retirada inicial. Se mantienen todas las columnas y todos los $q$. En el §1 la norma de operador al cuadrado de la matriz restringida baja a $O(n^{-\delta}T/\ell)$ por el número de primos restantes. La prueba de traza aún da energía $\gg M/z$. Pagando $r$ veces la nueva cota con $c$ pequeño queda al menos media minoración, lo que fuerza también $r<M$. Añadir las filas no disminuye ningún valor singular por el orden de formas del Gram. Con la misma demostración del §4 se refuerza (20) a ese índice $r+1$.

### A.2. Listas aleatorias más cortas y otro orden de elección

Existen constantes $C$ grande y $c,c_*>0$ pequeñas, dependientes solo de $s_0,\eta,\theta$, con la siguiente propiedad para todo $n$ grande y toda asignación, sin suponer $w\to0$. Si $a$ es real y $J$ entero tales que
$$
 40\ell\le a\le c n^{0{,}077}/z,\qquad C a^2 P z\le J\le c L^2/z ,
 \tag{A1}
$$
una lista uniforme de $J$ valores distintos de $[0,M-1]$ satisface, salvo probabilidad $\le e^{-a/2}$,
$$
 \sigma_{\lfloor\theta J\rfloor+1}(\sqrt A Y_{\mathcal J})^2
       \ge c_*/z\qquad\text{simultáneamente para todo }A\text{ de (3)}.
 \tag{A2}
$$
El coste $z$ es el del §1. El intervalo de (A1) permite, por ejemplo, $J$ de orden $P\ell^2$ para $a=40\ell$ y constante multiplicativa suficientemente grande. La prueba conserva los términos aditivos de (R1).

**Diagonal unilateral.** Mantengo $N=2J$ traslados independientes y elijo $B=\lceil n^{0{,}447}\rceil$. Con la notación de §2.2, defino
$$
 \widetilde g_p=(1-s)1_{I_p}(d_0-s)-v_p^+y_p.
$$
Se tiene la identidad en todo el ciclo
$$
 v_p^-y_p=s(1-s)1_{I_p}+\widetilde g_p+s(1_{I_p}d_0-v_0).
$$
El último sumando es no negativo. Por tanto contribuye a $H'$ en la diagonal mediante una matriz diagonal no negativa, cuyo producto con cualquier proyección tiene traza no negativa. Fuera de la diagonal se estima $H'$ como antes. La transformada de $\widetilde g_p$ sigue acotada por $O(P\sqrt B)$. La identidad da $\|\widetilde g_p\|_2^2\ll P M_p w_p$ porque $\|v_p^-y_p\|_2^2\ll P M_p w_p$, el último sumando tiene soporte de tamaño $\le M_pw_p$ y cuadrado $O(P)$, y $P w_p\gg1$ por (6). Escribo
$$
 H'=s(1-s)\rho'I_N+D_++E_0,\qquad D_+\ \text{diagonal no negativa}.
$$
Aquí $D_+$ recoge exactamente el último sumando. Por (10)–(11) y la cuenta de §2.2 con $a$ de (A1), al promediar en $p$ con pesos $1/p$ y usar Cauchy se obtiene
$$
 N^{-1}\sum_i |(E_0)_{ii}|^2\ll B/L^2+aP z/N.
$$

**Términos restantes.** (R1)–(R2) siguen valiendo con estos $a,B$, sin absorber ningún sumando. Tras pasar del corte a todos los pares, uso
$\|n^{-1}\sum_p Z_p\|_F^2\le s_{\mathcal P}\sum_p\|Z_p\|_F^2/(p M_p^2)$
en las partes fuera de la diagonal de $V_p^*A_pY'_p$. Así
$$
 \begin{split}
 \frac1N\sum_{i\ne j}|(E_0)_{ij}|^2
 &\ll \sum_p\frac1p\left(\frac{P^2F_p}{M M_p}
                       +\frac{aP U_p}{N M_p}\right)\\
 &\ll \frac{Nz}{L^2}+\frac{a(1+Bz)}{L^2}
       +\frac{a^2Pz}{N}+\frac{aP^2 z}{RB}.
 \end{split}
$$
En el último término se usó $M_p/M\ll P/R$. Para la restitución de la señal en una sublista de $J$ columnas, (R1) da en vez de (17)
$$
 \frac1J\left|\operatorname{tr}\Pi(H-H')\right|
 \ll \frac{|\mathcal Q|}{n}\sum_p\sqrt{F_p}
 \ll \frac{\sqrt{Nz}+\sqrt{a(1+Bz)}}{L\ell^{3/2}}.
$$
Se usó $\sum_p w_p\le Pz$ y las dos cotas de cardinalidad. Las matrices en esta última traza ya están restringidas. Con $B/L^2\asymp P^2/(RB)\asymp n^{-0{,}077}$, las condiciones (A1) dan
$$
 N^{-1}\|E_0\|_F^2\ll c+C^{-1}+o(1),
 \qquad J^{-1}|\operatorname{tr}\Pi(H-H')|=o(1).
$$
Aquí $a/L^2=o(1)$ por $z\gg\ell^3/T$. La extracción a $J$ duplica como máximo el error cuadrático por columna. El término principal en la traza dividida por $J$ es al menos $(1-\theta)(9/10)s_0\eta/2$. Basta elegir $c$ pequeño y $C$ grande. El argumento con $\|V\|_F^2\le Jz$ concluye (A2) para cualquier extracción de $J$ valores distintos de una realización buena.

**Probabilidad y listas previas.** Hasta aquí todos los fallos de concentración cuestan juntos $O(n^5 e^{-a})$. En efecto, cada aplicación de (10) tiene orden $<n^2$, se usan $O(n^2)$ aplicaciones, y para el corte se integra la cota condicional y se paga el factor ocho de Markov. La probabilidad de ver menos de $J$ valores distintos en $2J$ sorteos es a lo sumo $\binom{2J}J(J/M)^J$. En ese suceso se pueden fijar $J$ índices que contienen todos los valores y exigir que los restantes caigan en ellos. Como $J/M\ll\ell^{-3}$ y $J/a\to\infty$ por $Pz\gg n^{0{,}262}\ell^3$, la suma de fallos es $\le e^{-a/2}$ para $n$ grande. Para obtener la ley uniforme, se continúa el muestreo independiente si hace falta y se toman los primeros $J$ valores diferentes en orden de aparición. La simetría da la ley deseada sin condicionar a los sucesos buenos.

En particular, si $z\le\min(c/2,1)$, se puede usar $J=\lceil L^2\rceil$ y $a=\gamma n^{0{,}077}$ para $\gamma>0$ fija suficientemente pequeña, ya que $0{,}369+2(0{,}077)=0{,}523<0{,}524$. Esto permite fijar, **antes de elegir las familias y las clases**, una colección de $O(n^{0{,}292})$ listas de ese tamaño tal que para cada elección admisible con este $z$ alguna lista cumple (A2) para todas las máscaras. En efecto, hay a lo sumo $\prod_{p\le P}(1+2p)\le\exp(O(P))$ elecciones relevantes. Con $K$ listas independientes, el coste de fallo en todas ellas para una elección es $\le\exp(-K\gamma n^{0{,}077}/2)$. Basta $K$ igual a un múltiplo suficientemente grande de $n^{0{,}369-0{,}077}$ y sumar las probabilidades. Esta colección es existencial.

**Siguiente ensayo.** Para el criterio de §8.3 de la fuente bastaría acotar el error tras quitar media dimensión en una fracción $\ge\exp(-n^{0{,}076})$ de las listas uniformes de tamaño $\lceil L^2\rceil$ para cada asignación. Se permite escoger la máscara para cada lista. Si $w\to0$ entonces $z\to0$ y (A2) con $\theta=3/4$ contradice esa fracción. Queda abierta esa estimación superior, aun con esta menor exigencia.
