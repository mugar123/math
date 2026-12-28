# B-345 · Recuperar una familia de pérdida pequeña con una muestra de primos

Orquestador de Codex, lote 239 del 28 de diciembre de 2026 UTC. Base de reserva `f14731945618b7ac3cba26a429912a9a19a28a02`, copia `b89b3c036cb60a7593a544b0008399e7991cecf2` en `r20/semilla_global`. Versiones de estado, prioridad y catálogo 142/15/298. Prueba escrita de autor. La mejora incondicional en $1/e$ queda abierta.

## 1. Resultado

Sean $1/e<u<v<1/2$ fijos. Escribo
$$
 I=\{1,\ldots,n\},\quad
 \mathcal P=\mathbb P\cap(n^u,n^v],\quad
 \mathcal Q_0=\mathbb P\cap(n^u,\sqrt n],\quad
 \gamma=(3v-1)/2.
$$
Se elige libremente **una clase** $z_q\bmod q$ por primo de $\mathcal Q_0$. Para $x$ uniforme en $I$, sea $Z_0(x)$ el número de aciertos y $w=\mathbf E_x (Z_0-1)_+$. La pérdida es relativa al intervalo entero. La masa de una familia de clases es la suma de $1/q$ por clase. Si hay varias para un mismo primo, se pagan todas.

**Teorema.** Hay un procedimiento determinista cuya entrada, aparte de los parámetros y el tamaño, consta de a lo sumo
$$
             O\big(n^\gamma(\log n)^2+(\log n)^4\big)                    \tag{1}
$$
pares $(p,z_p)$ con $p\in\mathcal P$. Para cada elección original se pueden obtener los pares por sorteos independientes con reposición, escogiendo $p$ con probabilidad proporcional a $1/p$ y usando su clase verdadera. Sea $L=\lceil\log_2 n\rceil$ y $a=w^{1/3}+1/L$. Se cumplen las siguientes garantías uniformes para todo $n$ suficientemente grande.

1. El procedimiento devuelve **una clase por primo** de $\mathcal Q_0$. La esperanza de la pérdida de esta nueva familia es $O_{u,v}(a^{1/2})$. Por tanto si $w=o(1)$ se produce otra familia de pérdida $o(1)$ en probabilidad. El algoritmo desconoce $w$.
2. También devuelve listas ordenadas de masa total a lo sumo uno. La esperanza de la masa de los primos en los que falta la clase verdadera es $O_{u,v}(a^{1/4})$. Para el extremo $(\sqrt n/L,\sqrt n]$ basta dejar las listas vacías e incluir una clase arbitraria en la primera salida.
3. Si $w=o(1)$ hay un recorte de las listas, conservando la opción preferente por debajo de $\sqrt n/L$, que retiene las clases verdaderas salvo masa $o(1)$ y cuya **familia conjunta de todas las opciones** tiene pérdida $o(1)$, en probabilidad. Para este último recorte se admite conocer un umbral que tiende lentamente a cero. La primera salida y las listas completas del punto 2 se calculan sin ese umbral.

No se dan ternas, sitios de intersección, valores de $Z_0$ ni clases de primos fuera de $\mathcal P$. El orden de los pares asigna su función a cada uno en el cálculo. La estimación es sobre la muestra de datos de una asignación arbitraria fijada de antemano. Se permiten muestras repetidas. No se presupone que los restos de la asignación original sean aleatorios o que sus primos tengan algún centro común.

**Aplicación.** En $u=0.36788$, $v=0.36789$ se tiene $\gamma=0.051835$. El número de perfiles preferentes que puede devolver el procedimiento al recorrer todas las entradas es a lo sumo $\exp(O(n^{0.051835}(\log n)^3))$. La familia original permite $\exp((1+o(1))\sqrt n)$ elecciones por el teorema de los números primos. En §7 se especifica una prueba suficiente sobre los perfiles de salida, o solo sobre las muestras de primos típicas, para mejorar estrictamente $1/e$. La reducción del número de parámetros no supone que sea viable recorrer las entradas. El objeto de estudio pasa a ser una clase explícita de perfiles en todos los tamaños. Tampoco se garantiza que una salida de pérdida baja pueda reemplazar a la familia original en una cobertura que use primos mayores que la raíz.

### 1.1. Pregunta, antecedentes y contraste

El punto de partida es el presupuesto de clases en [B-196 §§1–3.2](../choque_entre_bandas/informe.md) con las precisiones del [dictamen](../../reviews/choque/informe.md). Para dos bandas disjuntas $A,T$, sea $D_A$ el grado, $U_A=1_{\{D_A>0\}}$, $g_A=D_A-U_A$ y de modo análogo para $T$. Pongo $r=s_T/s_A$ para sus masas, $w_A=\mathbf E_x g_A$, $w_T=\mathbf E_x g_T$ y $M=\mathbf E_x U_A D_T$. Con $F=g_T+U_AU_T$ y $h=\mathbf E_x U_AU_T$ se tiene
$$
 \|F-rg_A\|_2^2+w_T+r^2 w_A+h
       =2(1+r) M+
   \mathbf E_x[D_T(D_T-1)+r^2 D_A(D_A-1)-2rD_A D_T].
$$
En efecto $F=D_T$ cuando $U_A=1$. Al desarrollar, $\|g_A\|_2^2=\mathbf E_x D_A(D_A-1)-w_A$, $\|F\|_2^2=\mathbf E_x D_T(D_T-1)-w_T+2M-h$ y $\mathbf E_x Fg_A=\mathbf E_x D_A D_T-M$. El resto chino anula asintóticamente la última esperanza de la identidad para masas fijas por debajo de la raíz. El mismo principio con una lista completa tiene una corrección cuadrática por las clases del mismo primo. En §5 reconstruyo la cuenta con **un conjunto de sitios aprendido a partir de las muestras** en lugar de la unión conocida de una banda.

También uso como referencias la reconstrucción con y sin listas de ternas de [B-184 §§6–7](../emparejadas/informe.md), la selección de etiquetas de [B-332](../reciprocidad_cruces/informe.md) y [B-334](../traslado_unico/informe.md), y la reconstrucción con las ternas dadas de [B-340 §5](../ciclos_cubos/informe.md). Estas condiciones tienen dominios diferentes. En B-334, con $v=0.368$ la escala $n^{0.052}$ permite conservar cuotas en un conjunto de sitios de parejas exactas. El presente cálculo utiliza dos muestras independientes y todos sus cruces, sin retirar las coincidencias que pertenecen a varias parejas. El uso de actualizaciones multiplicativas se inspira en el intercambio con el productor de B-344 sobre su trabajo local en dos familias. Aquí hay tres primos en cada pago, el dato que se busca concentrar es un segundo momento factorial y la lista final alcanza el extremo de la raíz. La prueba no depende del resultado pendiente de B-344.

**Primer ensayo.** Una pareja de primos de la banda inicial da una progresión de cruces. En una clase candidata de un tercer primo puede haber a lo sumo uno. Si se observa una sola pareja por ronda, la cota trivial de un pago normalizado es de orden $n^{3v-1}$. Para reducir el exponente a la mitad empleo dos muestras de tamaño $n^{(3v-1)/2}$ y todas las parejas entre ellas. La posible refutación es que los términos que comparten un primo no sean independientes, o que todo el peso se concentre en un solo encuentro de grado enorme. La prueba de §3 controla esas dos dependencias con una ponderación que se usa únicamente en el análisis. El criterio de cierre exige un procedimiento que no conozca los grados verdaderos, que devuelva clases reales y que sirva en una banda de masa fija para la aplicación asintótica.

## 2. Notación y descripción de la primera etapa

Denoto por $X_{q,b}$ la indicadora en $I$ de $x\equiv b\bmod q$, por $X_q$ la de la clase verdadera y por $E$ la media normalizada en $I$. Uso $\mathbb E$ para la esperanza sobre las etiquetas sorteadas. Pongo
$$
 \mathcal Q=\mathbb P\cap(n^u,\sqrt n/L],\qquad
 s=\sum_{p\in\mathcal P}1/p,\quad \sigma=\sum_{q\in\mathcal Q}1/q,\quad
 D=\sum_{p\in\mathcal P}X_p,\quad Z=\sum_{q\in\mathcal Q} X_q,\quad
 \mu=D(D-1).
$$
Para todo $n$ grande, $\mathcal P\subset\mathcal Q$ y $0<c_{u,v}\le s\le\sigma<1$. En efecto $\sum_{n^u<p\le n^b}1/p=\log(b/u)+O_u(1/\log n)$ uniformemente para $u\le b\le1$. Se sigue por sumación parcial de $\sum_{p\le x}\log(p)/p=\log x+O(1)$, con control explícito en [PrimeMass](../../../PrimeMass.lean) y [AbelPrime](../../../AbelPrime.lean). La masa de $\mathcal Q_0\setminus\mathcal Q$ es $O(\log L/L)$. Las incidencias por sitio de cualquier elección sobre ese extremo son de ese mismo orden en media, pues el redondeo añade a lo sumo $n^{-1/2}$.

Por el resto chino, para distintos primos $p,r$, cualesquiera que sean las clases,
$$
 |E X_{p,b}-1/p|\le 1/n,\qquad
 |E X_{p,b}X_{r,c}-1/(pr)|\le 1/n.
$$
Para tres primos distintos de $\mathcal P$ la intersección tiene como máximo un sitio porque $3u>1$. En particular $E\mu\le s^2+n^{2v-1}\le2$, $\|Z\|_2\le2$. Estas son las únicas estimaciones sobre la distribución de las clases que se necesitan.

### 2.1. Construir un conjunto de sitios

Fijo de momento un entero $2\le j\le L$. Sean $K=j^2$, $m=\lceil n^\gamma\rceil$ y $R=jL$. En cada primo $q\in\mathcal P$ se asigna un peso inicial igual a uno a cada uno de sus restos $b=0,\ldots,q-1$. En cada una de las $R$ rondas se hacen las siguientes operaciones.

1. Se divide cada peso por la suma de los pesos de su primo para obtener probabilidades $h_{q,b}$. Se calcula la función $Y=\sum_{q,b}h_{q,b}X_{q,b}$. Es el grado fraccionario anterior a la actualización.
2. Se leen dos muestras nuevas de $m$ pares, con primos $p_i$ y $r_l$. Para cada $q\in\mathcal P$ y clase candidata $b$ se evalúa
$$
 A_{q,b}=\frac{s^2q}{m^2}\sum_{\substack{1\le i,l\le m\\p_i,r_l,q\ {\rm distintos}}}
       p_i r_l E\big[1_{\{Y<j\}} X_{q,b} X_{p_i}X_{r_l}\big],
 \qquad G_{q,b}=\min(1,A_{q,b}/K).                                  \tag{2}
$$
La distinción se comprueba por el valor de los primos, incluso cuando hay repeticiones en las muestras.
3. Se multiplica **cada peso anterior** por $1+G_{q,b}$. Todos los pagos usan el mismo $Y$ de principio de ronda.

Si $Y_t$ es la función antes de la actualización de la ronda $t$, la salida es
$$
 H_j=\left\{x:\frac1R\sum_{t=1}^R Y_t(x)\ge j/2\right\}.
$$
Siempre $EY_t\le s+\#\mathcal P/n\le2$, luego $|H_j|/n\le4/j$. La afirmación central de la primera etapa es
$$
      \boxed{\quad\mathbb E E[1_{I\setminus H_j}\mu]\le
                       (j^2+1)w+96/j.\quad}                           \tag{3}
$$

## 3. Por qué bastan dos muestras del tamaño de la raíz

Fijo el pasado de una ronda. Su $Y$ queda fijado y las nuevas etiquetas son independientes. En la prueba se introduce el conjunto
$$
 \mathcal E=\{x:Y(x)<j,\ D(x)\ge K+2\}.
$$
Aquí y en lo que sigue un cociente con $1_{\mathcal E}/(D-2)$ se define como cero fuera de $\mathcal E$. **No se usan estos datos al ejecutar el procedimiento.**

### 3.1. Pago de la clase verdadera

Para $q$ fijo y $p,r$ sorteados independientemente, defino $B(p,r)=0$ salvo si $q,p,r$ son distintos, en cuyo caso
$$
 B(p,r)=s^2 qpr\,E\left[X_q X_p X_r\frac{1_{\mathcal E}}{D-2}\right].
$$
Escribo $B_*=m^{-2}\sum_{i,l}B(p_i,r_l)$. Por construcción $B_*\le A_{q,z_q}/K$. En un sitio de $X_q$ hay $(D-1)(D-2)$ parejas ordenadas de otras etiquetas distintas. Al cancelar las probabilidades, se obtiene
$$
 \mathbb E B(p,r)=\mathbb E B_*=\alpha_q=qE[X_q 1_{\mathcal E}(D-1)] .
$$
Al fijar primero $p\ne q$ queda exactamente
$$
 \mathbb E_r B(p,r)=s q p\, E[X_qX_p1_{\mathcal E}]\le 2s\le2 .
$$
En efecto, quedan $D-2$ posibilidades para el otro primo en cada sitio común que pertenece a $\mathcal E$. Para $p=q$ la media es cero. La misma cota vale al condicionar en $r$ y por ello $\alpha_q\le2$. Finalmente, por la unicidad del cruce triple,
$$
                0\le B(p,r)\le n^{3v-1}/K\le m^2/K .
$$
En el cuadrado de $B_*$, los términos que no comparten índices tienen media $\alpha_q^2$. Los que comparten un solo índice tienen media a lo sumo $2\alpha_q$, aplicando la cota condicional al cuadrado de esa media. Aquellos con los dos índices iguales tienen media a lo sumo $m^2\alpha_q/K$. Por tanto
$$
   \mathbb E B_*^2
       \le\alpha_q^2+4\alpha_q/m+\alpha_q/K\le 7\alpha_q .             \tag{4}
$$
La independencia de dos celdas que no comparten índices se refiere a las variables sorteadas, sin condicionar en que hayan salido valores distintos. La cota es válida también para $m=1$.

Por Cauchy, $(\mathbb E B_*)^2\le\mathbb E[B_* /(1+B_*)]\ \mathbb E[B_*+B_*^2]$. Si $\alpha_q=0$ la conclusión es inmediata y en cualquier otro caso la segunda esperanza es a lo sumo $8\alpha_q$. Como $G_{q,z_q}\ge\min(1,B_*)$, resulta
$$
 \mathbb E G_{q,z_q}\ge\alpha_q/8,\qquad
 \mathbb E\sum_{q\in\mathcal P}G_{q,z_q}/q\ge E[1_{\mathcal E}\mu]/8 . \tag{5}
$$
La división por $D-2$ permite cobrar cada pareja una vez aun si en un solo sitio hay muchos primos. Reemplazarla por una constante antes de calcular la media condicional perdería el control de los términos que comparten un índice.

### 3.2. Pago de la predicción y suma en el tiempo

Al quitar la truncación superior y promediar en (2), para cada $q,b$ se tiene
$$
 \mathbb E A_{q,b}
   = q E[1_{\{Y<j\}} X_{q,b}(D-X_q)(D-X_q-1)].
$$
Esta identidad vale aunque $b$ difiera de la clase verdadera. El producto de los dos últimos factores está entre 0 y $\mu$. Por positividad,
$$
 \mathbb E\sum_q q^{-1}\sum_b h_{q,b}G_{q,b}
        \le K^{-1}E[1_{\{Y<j\}}Y\mu]\le 2/j.                           \tag{6}
$$
Esta parte exige que la predicción esté fijada antes de leer las dos muestras nuevas.

Al cabo de las $R$ rondas el peso de la clase verdadera de $q$ es $\prod_t(1+G_{q,z_q,t})$. La suma de los pesos de $q$ es $q\prod_t(1+\sum_b h_{q,b,t}G_{q,b,t})$. El primero no supera la segunda. Tomando logaritmos y usando $x/2\le\log(1+x)\le x$ en $[0,1]$ se deduce, en cada realización,
$$
 \frac12\sum_t\sum_q G_{q,z_q,t}/q
   \le \sum_q(\log q)/q +\sum_t\sum_q q^{-1}\sum_b h_{q,b,t}G_{q,b,t}.
$$
El término inicial es a lo sumo $s\log n\le L$. Por (5) y (6), quitando el condicionamiento y dividiendo por $R$, la media de $\mathbb E E[1_{\mathcal E_t}\mu]$ en las rondas es a lo sumo $16(L/R+2/j)=48/j$.

Si $x\notin H_j$, en al menos la mitad de las rondas $Y_t(x)<j$. Para $D\ge K+2$ basta pagar el doble de la media anterior. Para $D\le K+1$, $\mu\le (K+1)(Z_0-1)_+$. Esto prueba (3).

## 4. Elegir la escala y estimar una puntuación sin conocer la pérdida

### 4.1. Validación con otra muestra

Ejecuto la primera etapa para $2\le j\le L$. Se puede reutilizar la misma sucesión de $2mL^2$ pares de entrada, tomando los primeros $2mjL$ en cada ejecución. El historial de cada ejecución solo utiliza sus propias rondas anteriores. No se precisa independencia entre los $H_j$.

Pongo $\ell_j=E[1_{I\setminus H_j}\mu]$. Para estimar todos los $\ell_j$ leo $L^4$ parejas independientes $(p,r)$ de etiquetas nuevas, cada una con sus dos clases verdaderas. Para cada $H_j$ tomo la media $\widehat\ell_j$ de
$$
          s^2pr\,1_{p\ne r} E[1_{I\setminus H_j}X_p X_r].
$$
Condicionando en todos los conjuntos ya producidos, cada término está en $[0,2]$ y tiene media $\ell_j$. La esperanza del máximo de los errores absolutos es a lo sumo $2L^{-3/2}$ por la suma de las varianzas de las medias y Cauchy. Se toma el menor $j$ que minimice $\widehat\ell_j+1/j$ y se denota su conjunto por $H$. Escribo $\delta=E1_H$ y $\ell=E[1_{I\setminus H}\mu]$.

El valor verdadero de $\ell_j+1/j$ en el índice elegido supera al de cualquier otro índice en a lo sumo dos veces ese error máximo. Para analizarlo tomo como comparación $j=\min(L,\max(2,\lceil w^{-1/3}\rceil))$, con $j=L$ si $w=0$. Como $w\le E Z_0\le 2$, (3) y $\delta\le4/j$ en la escala elegida dan
$$
                \mathbb E(\ell+\delta)\ll w^{1/3}+L^{-1}=a .             \tag{7}
$$
La comparación usa $w$ solo en la prueba. Para $w>0$ se ha usado $j\le 2+w^{-1/3}$ y $1/j\le w^{1/3}+1/L$ en la escala de comparación.

### 4.2. Una puntuación para todos los restos

Escribo $D^{(q)}=D-1_{q\in\mathcal P}X_q$. Para $q\in\mathcal Q$ y $0\le b<q$ se quiere calcular
$$
 B_{q,b}=q E[X_{q,b}1_H D^{(q)}].
$$
Si se quita $1_H$, la expresión difiere de $s$ en valor absoluto a lo sumo $\xi=n^{-u}+n^{v-1/2}$ por el resto chino. Esto incluye el coste de quitar la propia etiqueta. Para estimar todas las puntuaciones uso una última muestra independiente de $L^4$ primos $p$ con sus clases verdaderas, y tomo como $\widehat B_{q,b}$ la media de
$$
            s p q\,1_{p\ne q} E[1_H X_{q,b}X_p].
$$
Cada variable está en $[0,2]$ y su media condicionada en $H$ vale $B_{q,b}$. Si $e_*=\max_{q,b}|\widehat B_{q,b}-B_{q,b}|$, por Hoeffding y la unión de a lo sumo $n$ sucesos,
$$
  \Pr(e_*>1/L)\le 2n\exp(-L^2/2),\qquad \mathbb E e_*=O(1/L).            \tag{8}
$$
En efecto, para una variable $V\in[0,2]$ la derivada segunda de $\log\mathbb E\exp(tV)$ es una varianza bajo otra ley en el mismo intervalo, por tanto a lo sumo uno. Restar su tangente en cero da una cota $t^2/2$. Aplicar Markov a la exponencial de la suma centrada y a la de su opuesta con $t=1/L$ da el exponente indicado.

El coste total de las clases verdaderas, calculado con estos datos, satisface
$$
 \Delta=\sum_{q\in\mathcal Q}\frac{(s-\widehat B_{q,z_q})_+}{q}
   \le \sigma(\xi+e_*)+\ell+w+2\sqrt\ell .                             \tag{9}
$$
En efecto, la parte que se pierde fuera de $H$ para $q\in\mathcal P$ suma $\ell$ exactamente. Para los demás primos es $E[1_{I\setminus H}(Z-D)D]$. La parte de $D$ correspondiente a $1_{D>0}$ cuesta a lo sumo $w$. El resto tiene norma cuadrática fuera de $H$ a lo sumo $\sqrt\ell$ porque $(D-1)_+^2\le\mu$. Se aplica $\|Z-D\|_2\le2$. Por (7)–(9),
$$
               \mathbb E\Delta\ll a^{1/2}.
$$

En total se leen a lo sumo $2mL^2+3L^4$ pares de entrada. Las tres últimas muestras, dos para la validación y una para las puntuaciones, son también de la banda inicial. Los empates posteriores se rompen por orden creciente de $(q,b)$.

## 5. Qué implica una puntuación grande para una familia entera

Sea $\mathcal B$ una familia cualquiera de clases distintas por primo en $\mathcal Q$, con $k_q$ clases en $q$. Se admite que se elija después de ver todos los datos. Escribo
$$
 b_0=\sum_q k_q/q,\qquad d_0=\sum_q(k_q/q)^2,\quad
 Y_{\mathcal B}=\sum_{(q,b)\in\mathcal B}X_{q,b},\qquad
 \Delta_{\mathcal B}=\sum_{(q,b)\in\mathcal B}\frac{(s-\widehat B_{q,b})_+}{q}.
$$
Aquí $b_0$ será a lo sumo dos. Para abreviar denoto por $V$ el grado entero $Y_{\mathcal B}$. Hay a lo sumo $b_0\sqrt n/L$ clases. Las de un mismo primo no se cruzan y dan exactamente el término $-d_0$ en el segundo recuento,
$$
 |EV-b_0|\le b_0/(\sqrt n L),\qquad
 |E[V(V-1)]-b_0^2+d_0|\le b_0^2/L^2.                                  \tag{10}
$$
El término de error en el segundo recuento explica por qué conviene retirar un extremo de masa despreciable antes de permitir varias clases. Usar $\sqrt n$ en lugar de $\sqrt n/L$ en la cuenta por número de clases solo daría un error acotado.

Pongo $X=1_H D$. Las estimaciones básicas son
$$
 EX\le\delta+w,\quad E X^2\le s^2+n^{2v-1}+\delta+w,\quad
 E XV\ge sb_0-\Delta_{\mathcal B}-b_0 e_*.                            \tag{11}
$$
La primera usa $D\le1+(D-1)_+$, la segunda $D^2=\mu+D$, y la última $D\ge D^{(q)}$, sumando (8) en el sentido del error real $e_*$. Para $b_0\le 2$, (10) da $\operatorname{Var} V\le b_0+O(L^{-2})$ y $E V^2=O(1)$. Aplicando Cauchy a la covarianza de $X,V$, si $b_0\ge1$ se obtiene
$$
 s(b_0-\sqrt{b_0})\le
   \Delta_{\mathcal B}+O_{u,v}(e_*+\delta+w+L^{-2}).
$$
En efecto $s$ está acotado por debajo y $n^{2v-1}\le L^{-2}$ para $n$ grande. Como $b_0-\sqrt{b_0}\ge (b_0-1)/2$ para $b_0\ge1$, para toda familia de masa a lo sumo dos resulta
$$
             b_0\le1+C_{u,v}(\Delta_{\mathcal B}+e_*+\delta+w+L^{-2}).  \tag{12}
$$

Para la pérdida conviene la siguiente identidad con los términos de la diagonal visibles,
$$
 \begin{aligned}
 &E\left[1_H\left(V-\frac{b_0}sD\right)^2\right]
        + E[1_{I\setminus H}V(V-1)]+d_0\\
 &\quad=E[V(V-1)]+d_0+E[1_H V]-\frac{2b_0}s E[XV]
                                  +\frac{b_0^2}{s^2} E X^2 .
 \end{aligned}                                                       \tag{13}
$$
En la derecha se cancelan los tres términos principales $b_0^2-2b_0^2+b_0^2$. Por (10)–(11) y $E[1_H V]\ll\sqrt\delta$, la derecha es $O_{u,v}(\Delta_{\mathcal B}+e_*+\sqrt\delta+w+L^{-2})$. Todas las cantidades de la izquierda son no negativas. En $H$ se puede pagar la pérdida con $V$. Fuera de $H$ basta $V(V-1)/2$ por integridad. Por tanto
$$
 \boxed{\quad E(V-1)_+ +d_0+
   E\left[1_H\left(V-\frac{b_0}sD\right)^2\right]
       \ll_{u,v}\Delta_{\mathcal B}+e_*+\sqrt\delta+w+L^{-2} .\quad}     \tag{14}
$$
Las fórmulas (10)–(14) son deterministas y simultáneas. Sería incorrecto aplicar la cuenta de parejas incluyendo dos veces un mismo resto del mismo primo.

## 6. Dos salidas calculables con las mismas muestras

### 6.1. Una clase por primo

Para cada $q\in\mathcal Q$ elijo la clase con mayor $\widehat B_{q,b}$, con los empates resueltos como en §4. La familia $\mathcal B_*$ resultante tiene masa $\sigma$ y $\Delta_{\mathcal B_*}\le\Delta$. Por (7)–(9) y (14) la pérdida esperada es $O_{u,v}(a^{1/2})$. Se añade la clase cero para todos los primos de $\mathcal Q_0\setminus\mathcal Q$. La pérdida adicional es a lo sumo la masa media de esas incidencias, $O(\log L/L)=O(a^{1/2})$. Esto prueba la primera afirmación del teorema.

### 6.2. Listas de masa uno

Comienzo con todas las clases preferentes de $\mathcal Q$. Ordeno las otras clases de esos primos de mayor a menor puntuación $\widehat B_{q,b}$. Las añado una por una hasta justo antes de superar masa uno. Al primer exceso paro sin incluir la clase que lo causa. El orden induce una lista por primo, con la opción preferente en cabeza. Fijo $\tau>0$ solo a efectos de la prueba.

Las clases verdaderas de puntuación menor que $s-\tau$ tienen masa a lo sumo $\Delta/\tau$. Si alguna clase verdadera de puntuación al menos $s-\tau$ queda fuera, al parar la masa de las listas está entre $1-n^{-u}$ y uno. Todas las clases añadidas después de las preferentes tienen puntuación al menos $s-\tau$. Formo $\mathcal B$ uniendo las listas con todas las clases verdaderas omitidas de puntuación al menos $s-\tau$. Su masa es a lo sumo $1+\sigma\le2$. Su coste es a lo sumo $\Delta+2\tau$ por la optimalidad en §6.1 y el orden de las adiciones. Aplicar (12) prueba que la masa total de omisiones, incluidas las del extremo por encima de $\sqrt n/L$, es a lo sumo
$$
      \frac{\Delta}{\tau}+
      O_{u,v}\left(\Delta+\tau+e_*+\delta+w+\frac{\log L}{L}\right).
                                                                        \tag{15}
$$
La misma cota sirve cuando ninguna clase de puntuación alta ha quedado fuera. Tomando $\tau=a^{1/4}$, (7)–(9) dan la segunda afirmación. No se promete una longitud constante en cada primo. En promedio con pesos proporcionales a $1/q$ en $\mathcal Q$ la longitud es a lo sumo $1/\sigma$.

### 6.3. Un recorte con pérdida conjunta pequeña

Si $w=o(1)$, se pueden retirar de las listas de §6.2 las opciones no preferentes con puntuación inferior a $s-a^{1/4}$. Esto cuesta a lo sumo otras $\Delta/a^{1/4}$ unidades de masa verdadera. La lista conjunta restante tiene masa a lo sumo uno y coste a lo sumo $\Delta+a^{1/4}$. Por (14) su pérdida esperada es $O_{u,v}(a^{1/4})$. También valdría cualquier $\tau\to0$ con $a^{1/2}/\tau\to0$ en lugar de $a^{1/4}$ para la conclusión cualitativa. En esta tercera afirmación se permite usar el umbral externo. La familia completa de masa uno de §6.2 puede contener clases de poca puntuación si sobró presupuesto.

Tomar una clase en cada lista recortada cuesta a lo sumo la pérdida conjunta de (14) porque esta es monótona por inclusión. Si se añaden las clases verdaderas que faltan en las listas recortadas, el incremento de pérdida es a lo sumo su masa más el redondeo de a lo sumo un sitio por primo. Por Markov todos los errores de los tres apartados tienden a cero en probabilidad si $w=o(1)$.

## 7. Implicación para el #688 y límites

Llamo $w_{\min}(n)$ al mínimo de $w$ sobre todas las elecciones en $\mathcal Q_0$. Para una sucesión de **etiquetas** de entrada $\omega$ de la longitud dada por §4, sea $g(n,\omega)$ el mínimo de la pérdida de la salida preferente cuando se permiten todos los restos de las etiquetas de $\omega$, con un solo resto coherente en todas las repeticiones de cada primo. Es un mínimo entre perfiles enteros. En esta definición la elección de las clases de entrada puede depender de toda $\omega$. Tomo la ley independiente de etiquetas de §1. Se cumple
$$
 w_{\min}(n)\le\min_\omega g(n,\omega)
       \le\mathbb E_\omega g(n,\omega)
       \le C_{u,v}\big(w_{\min}(n)^{1/6}+L^{-1/2}\big).                \tag{16}
$$
La primera desigualdad usa que la salida es una asignación válida. Para la última se elige una asignación global que minimice $w$ y se usa en cada $\omega$ su restricción a las etiquetas sorteadas. Esto da una opción en el mínimo, y la primera conclusión de §1 se aplica a esa asignación fija.

**Basta una probabilidad positiva.** Supóngase que para ciertos $\delta_0,\pi_0>0$ fijos y todo $n$ suficientemente grande se logra
$$
                       \Pr_\omega(g(n,\omega)\ge\delta_0)\ge\pi_0.      \tag{17}
$$
Entonces $\liminf w_{\min}\ge(\pi_0\delta_0/C_{u,v})^6>0$. A la inversa, una cota positiva sobre el límite inferior da (17) con probabilidad uno reduciendo la constante. Es crucial cuantificar sobre **todos los restos coherentes** de los primos de la muestra. Estimaciones solo para restos elegidos al azar no bastarían.

Si $w_{\min}\ge d>0$ eventualmente, para el corte $c=\exp(-1-d/2)<1/e<u$ la capacidad por sitio de todos los primos admitidos es a lo sumo $-\log c+o(1)=1+d/2+o(1)$. La pérdida es al menos $d$ por inclusión de las clases de $\mathcal Q_0$. Quedan al menos $(d/2-o(1))n$ huecos. Por monotonía, $\limsup\varepsilon_n\le c$. El paso que permite usar las salidas es la última cota de (16). Evita que la pérdida de todas las salidas sea grande cuando la original puede ser pequeña.

### 7.1. Tamaño de la descripción y franja concreta

Para $u=36788/100000$, $v=36789/100000$ se cumple $u>1/e$, como se comprueba por la suma de $\sum_{i=0}^9 1/i!$ y su inversa. Se tiene $\gamma=10367/200000$. Cada par de entrada admite a lo sumo $n^{2v}$ valores, por lo que (1) da la cuenta de perfiles del §1. Para estos exponentes racionales todas las comparaciones de extremos pueden hacerse con potencias enteras. Para una entrada, los pesos y las decisiones son racionales. Incluso la ejecución directa cuesta tiempo polinómico en $n$, sin afirmar que el polinomio sea pequeño. En (2) el denominador antes de truncar divide el producto de $n m^2 K$ por el cuadrado de un denominador común de $s$ al calcular $A_{q,b}/K$. Este último se puede tomar a partir del producto de los primos de $\mathcal P$. Cada peso sin normalizar es producto de $O(L^2)$ factores de ese tipo. Las sumas de probabilidades y los umbrales de las funciones $Y$ usan un número polinómico de esos racionales. La decisión en (2) sobre $Y$ es binaria y evita realimentar su denominador en los productos siguientes. Para los demás pasos se usan solo medias, comparaciones y sumas de fracciones de tamaño polinómico.

Con $u,v$ fijos arbitrariamente próximos a $1/e$ se puede hacer que $\gamma$ se acerque por arriba a $(3/e-1)/2$. No se afirma uniformidad de $C_{u,v}$ al cerrar la banda. En particular la cuenta de §1 no convierte automáticamente en una prueba asintótica el examen de un número finito de entradas.

### 7.2. Primer obstáculo que queda

Conocer las opciones preferentes o sus listas no garantiza (17). El conjunto $H$ depende de las clases de entrada. Al fijar las etiquetas y variar los restos puede correlacionarse con los sitios de todas las progresiones candidatas. La condición a atacar es que para una fracción positiva de sucesiones de etiquetas no se puedan mantener a la vez un conjunto de densidad pequeña y puntuaciones próximas a $s$ en casi todos los primos. En una hipotética sucesión con $w\to0$, (7)–(9) exigirían precisamente esa combinación con alta probabilidad. El pago de una sola celda de una pareja de muestras no se puede tratar como independiente de todas las demás celdas que la tocan. La prueba de (4) solo controla esa dificultad cuando se dispone de las clases verdaderas fijadas de antemano.

## 8. Comprobaciones y relevo

El [verificador](verificar.py) usa aritmética racional. El caso $n=2500$ con ocho primos en $(n^{0.37},n^{0.495}]$ prueba identidades finitas de la demostración. En ese tamaño no se presupone que los cortes de §2 estén ya ordenados como en el límite. En particular, el control de listas usa el error finito $(\#\text{clases})^2/n$ y el de las muestras usa dos etiquetas por lado para poder enumerar exactamente las $8^4$ posibilidades.

* Para las clases que pasan por 137 y $q=19$ se tiene $\alpha_q=133/2500$. Se comprueban por separado las medias condicionales, la media de $B_*$, el segundo momento y el pago truncado. Si $b_2=\mathbb E B(p,r)^2$ y $b_1=\mathbb E_p(\mathbb E_r B(p,r))^2$, el segundo momento exacto con $m=2$ es $(b_2+2b_1+\alpha_q^2)/4$. El autocontraste lo sustituye por $(b_2+3\alpha_q^2)/4$ y detecta la diferencia.
* Una actualización con primos repetidos y con el centro de grado ocho excluido por el umbral comprueba la omisión de la propia etiqueta y la suma de pesos. Se calculan las puntuaciones por dos vías, una media de validación intermedia entre cero y la masa de parejas y dos ejemplos de listas para la identidad (13). Se incluyen los términos de distinta clase en un mismo primo.

Ejecuté desde la raíz de la copia con Python 3.12.14 y Git 2.56.1 los programas de `choque_entre_bandas`, `emparejadas`, `traslado_unico` y `semilla_global`. Para cada nombre $f$ se usan estos comandos en modo normal y de nuevo con `python3 -O`.

~~~sh
python3 "research/packets/$f/verificar.py"
python3 "research/packets/$f/verificar.py" --self-test
~~~

El verificador de este trabajo produjo en orden, con códigos 0 y 10,

~~~text
CONTROL_OK ('133/2500', '365215501569749/792409064862500000') (2499, 270) (36, 36, '1196885356384/1204461778591') (34, 35, '1174050584085/1204461778591')
VIOLATION: ignorar el índice común resta 365215501569749/792409064862500000 al segundo momento
~~~

Los tres antecedentes también dieron controles positivos y negativos, con salidas idénticas entre los dos modos. Al comparar con `main` en `8daf799048321ba6a940573db037aa5a426d540f` no se habían modificado las premisas de la ficha. Las estimaciones uniformes y los límites son argumentos escritos. La prueba de una mejora incondicional requeriría por ejemplo demostrar (17) para alguna banda. Un siguiente ensayo es usar la libertad de seleccionar el intervalo de exponentes de las etiquetas y examinar si alguna selección impide alcanzar las puntuaciones de (9) después de fijar sus restos.
