# B-208 · Revisión de una opción en todas las progresiones

Codex, lectura_pasos, 26 de diciembre de 2026. Revisión independiente del [informe de una_opcion](../../packets/una_opcion/informe.md) y de su [programa](../../packets/una_opcion/verificar.py). Base de la reserva 7f2baf09637a89e0484363d1a01b17ab36e4d8d7, copia 7a8096205c5a8aa8c61812bf829ca055cd437ce6, versiones 49/7/79. La única diferencia inicial era el alta del revisor. La copia y main coincidían, sin remoto.

## 1. Reconstrucción previa a la lectura de la prueba

Fijo los cuantificadores a partir de la ficha, los enunciados y las definiciones. Una banda $(u,v]$ comprende los primos $n^u<p\le n^v$. Fijados $A=(0{,}368,0{,}390]$ y $T=(0{,}390,0{,}499]$, para **cada** elección de una clase por primo de $A$ escribo $S$ para su unión en $[1,n]$ y
$$
 u_{q,z}=\frac qn|\{x\in S:x\equiv z\bmod q\}|,\qquad
 U_1=\sum_{q\in T}\frac1q\min_z u_{q,z}.
$$
Se permiten coincidencias de varias clases altas en un punto de $S$. Cada una cuesta una incidencia, aunque ese punto también lo cubran muchas bajas. Basta probar $\inf_S U_1\ge\eta>0$ para todo $n$ grande. En efecto una cobertura con corte fijo $c<1/e$ tendría exceso sobre $n$ al menos $\eta n$, imposible si $-\log c<1+\eta$ y $n$ es grande. Por monotonía eso bajaría el límite superior de $\varepsilon_n$ a lo sumo a $c$. Siguen siendo objetivos distintos determinar el orden y decidir si $\varepsilon_n\to0$.

El informe anuncia condiciones necesarias para $U_1$ pequeño, sin demostrar esa separación. Tomo las siguientes afirmaciones refutables como objeto de revisión.

* En (3), simultáneamente para cada $q\in T$ y **cada** $z$, el coste domina, salvo una constante absoluta, el máximo sobre emparejamientos de bloques de la media de $(1+N_{ij}(z)/R^2)^{-1/2}$. Se conservan el mismo color en todos los bloques y los orígenes impuestos por las dos clases de cada pareja. El emparejamiento sí puede depender del color. La cota (5) debe ahorrar $L^{-1/3}$ frente a $(LR)^2$ para cualesquiera dos conjuntos de a lo sumo $C_0LR$ parejas, aun escogidos después de conocer las clases, sin pérdida creciente con $n$.
* Para $Q=(0{,}390,0{,}470]$, $P=(0{,}485,0{,}490]$ y $D=(0{,}490,0{,}499]$, (14) permite un perfil de clases de $D$ por $p\in P$, fijo para todos los $q\in Q$. Se exige una cota en media recíproca sobre $p$. En (17) se exige **un** perfil en $[0,Y)$ con $Y=\lfloor\sqrt n\rfloor$. Para cada $q$ se puede optimizar el color, pero hay que sostener el mismo cupo $k$ de hojas en cada uno de al menos $Y/(4q)$ índices de ese color por mitad y lograr aristas en medio producto o más. El mínimo de la suma de $1/(q(1+\max_z k_q(z)))$ debe ser $O(U_1+n^{-0{,}002}+n^{-0{,}368})$.
* (19) anuncia para cada $n$ grande un solo perfil que da muchos pares en el color cero de todos los $q$, con cupo máximo a lo sumo 27 en todos los colores. En (20) se busca un déficit para algún umbral fijo grande, uniforme en el perfil. Una suma de máximos admite un color por primo y cuenta un mismo sitio varias veces.

Empezaré intentando romper (5) con productos repetidos módulo $q$ y cocientes de altura pequeña. Revisaré después los pisos, la elección de un solo bloque, la posible concentración en un centro y las restricciones que conservan las particiones del §7. Terminaré con un dictamen por implicación y un control finito que pueda fallar. Una idea distinta para (20) quedaría fuera del dictamen.

## 2. Dictamen y método

**Favorable** a (3)–(20) con los dominios del informe. En la frase posterior a (20) tomo $K$ entero. Para $K$ real hay que usar $1/\lceil K\rceil$ en el razonamiento puntual. Por ejemplo, si $K=3/2$ el grado uno cuesta $1/2<1/K$. Como $\lceil K\rceil\le2K$ para $K\ge1$, la fórmula asintótica no cambia. Las afirmaciones de existencia de §7 distinguen dos modelos de las clases aritméticas y conservan propiedades diferentes.

El punto más frágil es la uniformidad de (5). El levantamiento de una identidad entre cuatro cocientes requiere más margen que la unicidad de cada cociente. Además, perder siquiera una potencia de $\log n$ al contar los productos impediría aplicar el resultado a un cupo que crece arbitrariamente despacio. Reconstruyo la prueba con constantes explícitas para comprobar ambos extremos. Las constantes que siguen son cotas suficientes, muy grandes. No se propone usarlas para cálculos a tamaños moderados.

### 2.1. Cocientes racionales y modulares

En (6) pongo $P_0=10^{22}$, $\tau=(80P_0)^{-3}$ y $A_0=(48\tau^{-P_0})^2$. Basta demostrar
$$
             \delta^4 MN\le A_0 D E_0 .
$$
Se pueden suprimir pesos nulos. Sin primos en el soporte, $M,N\le2$. Si el corte de valuaciones $i,j$ en $p$ tiene fracción $e_{ij}>0$ de las aristas en peso y fracciones $\alpha_i,\beta_j$ de las masas, el cociente
$\delta^4 MN/(DE_0)$ se multiplica por
$$
                \frac{p^{|i-j|}e_{ij}^4}{(\alpha_i\beta_j)^3}
$$
al restringir y quitar las potencias de $p$. La razón es que el numerador del cociente de una arista pierde exactamente $p^{(i-j)_+}$ y el denominador $p^{(j-i)_+}$, incluso con valuaciones negativas. Si el factor es al menos uno se aplica inducción con un primo menos. En el caso restante vale $e_{ij}\le t^{|i-j|}(\alpha_i\beta_j)^{3/4}$, con $t=p^{-1/4}$.

* Para $p>P_0$ tengo $t<10^{-5}$. Por Cauchy, en cada diagonal $j-i=k$ la suma de $(\alpha_i\beta_j)^{3/4}$ es a lo sumo uno. Queda en la diagonal principal al menos $1-2t/(1-t)$. Por la cota $(\max\alpha\max\beta)^{1/4}\sum_i\sqrt{\alpha_i\beta_i}$, cada máximo es $\ge 1-9t$. Si no coinciden sus índices, separando el máximo de la izquierda se obtiene $\sum_i\sqrt{\alpha_i\beta_i}\le6\sqrt t$, imposible. La suma $m$ de ambas colas es $\le18t<1/64$. En las celdas con ambos índices en las colas la suma es $\le2m^{3/2}$ por la misma cuenta diagonal, ya que cada norma cuadrática de una cola elevada a $3/4$ es $\le m^{3/4}$. En las de un solo índice central es $\le4tm^{3/4}/(1-t)$. La celda central pesa $\le(1-m/2)^{3/2}$. Se sigue $m/4\le4tm^{3/4}/(1-t)$ y $m\le(20t)^4$. Borrar las aristas con ambas valuaciones fuera del centro en algún primo grande cuesta en total $\le4\cdot20^6/\sqrt{P_0}<1/4$ de la masa de aristas.
* En cada primo pequeño $\sum e_{ij}^{2/3}\le1+2/(2^{1/6}-1)<20$, de nuevo por diagonales. Borrar las celdas con $e_{ij}<\tau$ cuesta en total $\le20P_0\tau^{1/3}=1/4$. Entre las aristas que sobreviven una misma tupla de celdas pequeñas retiene al menos $\tau^{P_0}\delta MN/2$. Es un argumento de conteo, sin independencia entre primos.

Quito las valuaciones centrales grandes comunes y las de cada lado de la tupla pequeña. En cada arista restante los extremos $a/b,c/d$ en términos reducidos tienen soportes primos disjuntos. Los factores pequeños retirados no se pueden cancelar con ningún factor aún presente. Resultan $|a|d\le D$ y $b|c|\le E_0$. Multiplicar todos los vértices de cada lado por una constante conserva la inyectividad y los pesos. En los bloques diádicos $i,j$ de $|a|,b$ la masa $M_{ij}$ es $\le2^{i+j+1}$, contando ambos signos. Análogamente para $N_{kl}$. Fijando $r=i+l,s=j+k$ acoto el producto de masas de cada par de bloques por $2^{1+(r+s)/2}\sqrt{M_{ij}N_{s-j,r-i}}$. Sumar y aplicar Cauchy cuesta $2^{1+(r+s)/2}\sqrt{MN}$. Como $2^r\le D,2^s\le E_0$, las series geométricas dan un total menor que $24\sqrt{DE_0 MN}$. La fracción retenida da la cota incluso con $\delta^2$ en esta rama. Esto cierra la inducción.

En (8) sea $\delta$ la densidad inicial y normalícense los pesos a probabilidades. Eliminar vértices de grado ponderado menor que $\delta/4$ en la **medida original** cuesta a lo sumo $\delta/2$, aun haciendo las supresiones de una en una. Para la matriz restante $B$ y sus grados $d_x,e_y$, la matriz
$$
       T_{xy}=\frac{\sqrt{\alpha_x\beta_y} B_{xy}}{\sqrt{d_x e_y}}
$$
lleva el vector $(\sqrt{\beta_y e_y})_y$ en $(\sqrt{\alpha_x d_x})_x$ y la traspuesta realiza el viaje inverso. Los grados de los vértices retenidos son positivos. Por ello $\operatorname{tr}((TT^{\mathsf t})^2)\ge1$. Al desarrollar, cada rectángulo, incluidos los degenerados, pesa $\alpha_x\alpha_{x'}\beta_y\beta_{y'}/(d_xd_{x'}e_ye_{y'})$. Sustituyo $1/(d_{x'}e_{y'})$ por $16/\delta^2$. Queda la suma sobre aristas $xy$ de $\alpha_x\beta_y$ por la densidad entre las dos vecindades, cuyo máximo será $\ge\delta/16$ porque la masa de aristas es $\le\delta$.

Fijada una base $x_0,y_0$ así obtenida, las etiquetas racionales $\theta$ de las aristas son únicas si $2DE_0<q$. Para que
$\theta(x,y_0)\theta(x_0,y)=\theta(x,y)\theta(x_0,y_0)$
como racionales se usa $2(DE_0)^2<q$, al quitar los cuatro denominadores. Los nuevos vértices $\theta(x,y_0)$ y $\theta(x_0,y_0)/\theta(x_0,y)$ reducen a $x/y_0$ y $y/y_0$, así que son inyectivos por lado. El cociente vale $\theta(x,y)$. Aplicar (6) con las masas originales de las vecindades, $\ge\delta M/4$ y $\ge\delta N/4$, da
$$
      \delta^6 MN\le16^5 A_0 DE_0.
$$
Esta segunda demostración de la selección de vecindades también explica por qué las repeticiones de vértices en un rectángulo no molestan.

### 2.2. Criba, escalas y uniformidad

Para (9), sean $D=\lfloor n^{\gamma/8}\rfloor$, $G,y_m,\lambda_d$ los de §3.3 del autor. Al invertir las sumas sobre múltiplos queda $\sum_{m\mid d,d\le D}\lambda_d/d=y_m$, y en la definición directa $\lambda_1=1$, $|\lambda_d|\le d\lfloor D/d\rfloor\le D$. Retirar de la suma armónica los múltiplos de cuadrados cuesta a lo sumo la fracción $1/4+\int_2^\infty x^{-2}\,dx=3/4$. Por tanto $G\ge(\log(D+1))/4\ge(\gamma/32)\log n$. El cuadrado de $\sum_{d\mid x,d\le D}\lambda_d$ mayora la indicadora, incluso si hay términos de Möbius negativos. Como $q>D$, cada módulo $[d,e]$ es coprimo con $q$. Al promediar en la clase se paga a lo sumo $D^4$ en la cuenta por redondeos y el término principal es
$$
  \frac Yq\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}
  =\frac Yq\sum_m\varphi(m)y_m^2=\frac{Y}{qG}.
$$
Para $Y/q\ge n^\gamma$, el resto $D^4\le n^{\gamma/2}$ es a lo sumo $Y/(\gamma q\log n)$, pues $x e^{-x/2}\le2/e$ para $x\ge0$. Sirve la constante $33/\gamma$.

Uso $H_*$ para la longitud de referencia y $R_*=H_*/q$. El parámetro de un vértice de paso $m$ es $K(m)=H_*/m$. La tabla recoge los tres usos del argumento. La tercera columna da una cota inferior para $H_*/(2Kq)$ en cualquier bloque no vacío $K\le K(m)<2K$.

| $H_*$ y paso | Rango de $K(m)$ | Longitud relativa mínima |
|---|---|---|
| $qR,\ m=ph$ de §1 | $[\tfrac12 q^{0{,}23}, n^{0{,}002}q^{0{,}23}]$ | $\tfrac12 n^{0{,}279}$ |
| $n/p,\ m=h$ de §5.2 | $[n^{0{,}011},n^{0{,}025}]$ | $\tfrac12 n^{0{,}02}$ |
| $\lfloor\sqrt n\rfloor,\ m=h$ de §5.3 | $[\tfrac12 n^{0{,}001},n^{0{,}01}]$ | $\tfrac12 n^{0{,}02}$ |

En la primera línea $R/n^{0{,}39}\ge n^{0{,}00577}/2$, $B\gg n^{0{,}10523}$ y $K(m)^4/q\le n^{0{,}008}q^{-0{,}08}\le n^{-0{,}0232}$. En las otras dos $K(m)^4/q\le n^{-0{,}29}$ y $\le n^{-0{,}35}$. Esto justifica uniformemente el margen para el rectángulo. Al aplicar (9) con $\gamma=1/100$ en los tres casos se obtienen a lo sumo $1650R_*/(K\log n)$ pasos por residuo en el bloque. Los pasos son enteros distintos y todos sus factores primos exceden el corte de la criba. Incluso si el conjunto se escoge usando los orígenes, solo se puede reducir esa multiplicidad.

Doy masa $1/(LR_*)$ a cada vértice. En dos bloques $K,J$ agrupo por residuo y divido los pesos por los topes $b_K=1650/(LK\log n)$ y $b_J$ análogo. Un solo desplazamiento común da una razón de pasos con numerador de módulo $\le2J$ y denominador $\le2K$ tras ajustar el signo. El grafo modular puede incluir pares adicionales, lo que solo aumenta su peso. Si las masas antes de dividir eran $M_K,N_J$, al restituir los factores en (8) se obtiene
$$
     (16^5 A_0)^{1/6}(4JK b_K b_J)^{1/6}(M_K N_J)^{5/6}.
$$
Hay a lo sumo $3\log n$ escalas por lado para $n$ grande, y $\sum M_K^{5/6}\le(3\log n)^{1/6}C_0^{5/6}$. Las dos potencias $1/6$ pagan exactamente el coste residual. Queda (5) con constante $C C_0^{5/3}$, donde $C=(16^5 A_0)^{1/6}9900^{1/3}$. Contar los desplazamientos con su multiplicidad no está justificado por este argumento.

## 3. Del coste a (3)

La identidad (B) de [B-204 §5](../entera_cuarta/informe.md) se deduce parametrizando la fila como $x_e+t m_e$ con $1\le x_e\le m_e$. El primer índice es cero, también si las clases tienen representante cero y $x_e=m_e$. Como $q m_e>n$, los índices están en $[0,q)$ y cada color fija el suyo por inversión. Restringir a una mitad recorta ese intervalo. Si sobreviven dos colores comunes a dos filas, restar sus testigos en cada fila produce el mismo desplazamiento **no nulo** módulo $q$, con los multiplicadores permitidos en (1). Por ello una pareja de vértices sin conflicto tiene a lo sumo un color. No hay que identificar dos posiciones de mitades distintas.

Sea $\sigma=\min_d\lim s_{A_d}>0$ y $u_i$ la cantidad de §4 del autor. La masa de incidencias de la clase $z$ en la mitad $d$ dividida por $R$ difiere de $s_{A_d}$ en a lo sumo $|A_d|/R$. Es la suma de cuentas de paso $pq$ en un intervalo de $qR$ enteros. Eventualmente queda entre $3\sigma/4$ y 2. Aun con la última fracción de bloque sin usar,
$$
  \frac1B\sum_i u_i\le \frac n{BH}u_{q,z}\le4u_{q,z}.
$$
En particular cada $u_i>0$. En una mitad con bloque de índice $i$, separar en grupos de $L$ cuesta menos de $L$ incidencias en cada sitio de grado positivo. Hay a lo sumo $Ru_i$ de esos sitios. Cada incidencia conservada da $(L-1)/2$ parejas tras corregir el doble conteo. Una pareja no reaparece en otro sitio del color, por $q m_e>n$. Cualquier primo interviene en a lo sumo $(L-1)(R/p+1)$ parejas por la misma cuenta de paso $pq$. Así, tomando la primera mitad de $i$ y la segunda de $j$, si $L\ge2$ y $L(u_i+u_j)\le\sigma/4$, cada parte tiene entre $\sigma LR/8$ y $LR$ vértices.

Fijo $L_0=\lceil\max(2,(128C/\sigma^2)^3)\rceil$. Para $L\ge L_0$ la cota de conflictos deja al menos $\sigma^2 L^2R^2/128$ pares con arista, todos del color prescrito. Si $u=u_i+u_j\le\sigma/(8L_0)$, $L=\lfloor\sigma/(4u)\rfloor\ge\sigma/(8u)$ sirve, y para los demás $u$ basta la cota uno. Con
$$
      T_0=\max(8\sqrt{128}/\sigma^2,8L_0/\sigma)
$$
se obtiene $(1+N_{ij}(z)/R^2)^{-1/2}\le T_0(u_i+u_j)$. En toda permutación cada índice paga dos veces. Resulta (3) con $c=1/(8T_0)$, primero para **cada** color y luego por minimización y suma. No se ha intercambiado el mínimo con el máximo. El criterio suficiente tras (3) daría $U_1\ge c\delta^2/\sqrt{1+C'}$ si $C'$ es el tope allí propuesto. De un emparejamiento parcial se extiende a uno total completando los índices libres.

Para una sucesión con $r_0=U_1+n^{-1}\to0$, la masa recíproca de primos con mínimo superior a $r_0^{2/3}$ es a lo sumo $r_0^{1/3}$. Fuera de ellos, la proporción de bloques con $u_i>\sigma/(8L)$ es a lo sumo $32Lr_0^{2/3}/\sigma$ para $L=\lfloor r_0^{-1/3}\rfloor$. Tiende a cero. La agrupación en cada mitad sirve frente a todas las mitades admisibles del otro lado, con una misma opción alta para ese primo.

## 4. De la primera clase a los índices de un solo intervalo

Reconstruyo la identidad de [B-196 §1](../../packets/choque_entre_bandas/informe.md) y retengo errores finitos. Sea $a=D_A(x), t=D_T(x)$, $g=(a-1)_+$, $F=(a+t-1)_+-g$, $r=s_T/s_A$. Separar $a=0$ y $a>0$ da
$$
 (F-rg)^2+F+r^2g
 =2(1+r)t1_{a>0}+t(t-1)+r^2a(a-1)-2rat .
$$
Elijo una opción de coste mínimo por cada primo de $T$, incluidos los de $D$, y uso $W=E(F+g)$, ya dividido por $n$. El resto chino da a cada pareja distinta un error en media de módulo $\le1/n$. Los términos principales de los tres últimos sumandos se anulan salvo las diagonales negativas, pues $s_T-rs_A=0$. Luego
$$
 W\le\max(1,r^{-2})
       \left(2(1+r)U_1+\frac{(|T|+r|A|)^2}{n}\right).
$$
También $U_1\le W$. Para $d=a+t,\ \lambda=s_D/(s_A+s_T)$ y $f=D_D-\lambda d$, desarrollo el cuadrado solo en $d\ge2$. Los términos distintos ya tienen ese soporte. Sus coeficientes $c_h=1_{h\in D}-\lambda$ satisfacen $\sum c_h/h=0$, por lo que reaparece una diagonal negativa y un resto acotado por $(|A|+|T|)^2/n$. La diagonal que sí queda en el desarrollo cuesta $\le E d1_{d\ge2}\le2W$. Así, por $4D_PD_Q\le d^2$ y $\lambda^2 d^2\le2(f^2+D_D^2)$,
$$
 E\frac{D_P D_Q}{1+D_D}
 \le H_0:=\frac{4W+(|A|+|T|)^2/n}{2\lambda^2}.
$$
En efecto $D_D^2/(1+D_D)\le d$ y solo interesa $d\ge2$. El recorte evita pagar la masa de los sitios de grado uno. Con las masas **finitas** en $r,\lambda$, estos coeficientes están acotados y separados de cero eventualmente. Aquí ya se obtiene $H_0\ll U_1+n^{-0{,}002}$, suficiente para (15) y para el error $\rho$ pedido.

### 4.1. La cuota y la transferencia

En la fila de $p\in P$ uso $x=b_p+p t$, $1\le b_p\le p$ y $0\le t<\lfloor n/p\rfloor$. Está incluida en el intervalo incluso para $b_p=p$. El paso a clases de $t$ se obtiene restando $b_p$ y multiplicando por $p^{-1}$ en cada módulo. El recorte pierde a lo sumo un último punto por fila, de peso no negativo. Por tanto $\sum_{p,q}\gamma_{p,q}/(pq)\le H_0$ ya que $pqJ=n$.

El mismo razonamiento local sirve para las dos longitudes, con $J=n/(pq)$ o $J=Y/q$ respectivamente. En cada mitad hay entre $J/2-2$ y $J/2+2$ índices del color. Aquí $J\ge n^{0{,}04}$ en la fila larga y $J\ge n^{0{,}03}/2$ en la corta. Sea $\gamma>0$ la suma de $(1+d_a)^{-1}$ en el color, dividida por $J$. Con $L=\lfloor1/(8\gamma)\rfloor$ hay a lo sumo $L\gamma J\le J/8$ sitios de grado $<L$ entre ambas mitades. Para $J\ge16$ quedan al menos $J/4$ por lado. Si hay $L$ hojas por sitio escogido, ninguna se repite en dos de ellos, porque $qh$ supera la longitud completa. Cada conjunto tiene entre $LJ/4$ y $LJ$ hojas. Con $L_1=\lceil\max(2,(32C)^3)\rceil$, para $L\ge L_1$ quedan aristas del color en al menos medio producto, en particular $\ge L^2J^2/32$. Si $\gamma\le1/(16L_1)$ se tiene $L\ge1/(16\gamma)$ y en otro caso basta la cota de uno. Sirve para (16) y (18) la constante $G_1=16\max(\sqrt{32},L_1)$.

La media sobre $p,q$ da (14) con cota $G_1H_0$ para las clases reales, antes de reducir por los mínimos. Si $U_1\to0$, aplicando Markov con los dos umbrales $(U_1+\rho)^{2/3}$ y $(U_1+\rho)^{1/3}$ se pierden sucesivamente masas recíprocas $O((U_1+\rho)^{1/3})$. La conclusión uniforme para las hojas elegidas en las filas restantes no permite fijar de antemano un $p$ adverso.

Sea ahora $\Omega=(Y/n)\sum_p\lfloor n/(pY)\rfloor$. Se tiene
$$
      s_P-|P|Y/n\le\Omega\le s_P,\qquad |P|Y/n\le n^{-0{,}01}.
$$
En el bloque $j$ de $p$ se resta además $jY$ a todas las clases de $t$, incluidas las de $Q$. Esto produce un perfil único en ese bloque. Al sumar sus costes recíprocos de grado con peso $Y/n$ se obtiene a lo sumo $H_0$, ya que $qJ_q=Y$ y la incidencia de $p$ se cuenta en $D_P$. Hay por tanto **un mismo bloque** con coste $\le H_0/\Omega$ para la suma completa. Aplicar (18) y optimizar da (17) con cota $G_1H_0/\Omega$. Si el máximo que cumple solo el requisito 1 alcanza $L_1$, el requisito 2 se cumple para cualquier elección correspondiente, con proporción de aristas tendente a uno si el máximo crece. Exigir muchas aristas brutas omite el requisito decisivo.

Antes de aplicar (18), el mismo bloque certifica en (20) la cota
$$
             s_Q-\frac{|Q|}{Y}-\lceil K\rceil\,\frac{H_0}{\Omega}
$$
por contar los índices de grado $<K$ de cada color elegido. El término $|Q|/Y$ es $O(n^{-0{,}03})$. Esta deducción finita vale sin suponer $U_1\to0$. El déficit uniforme positivo para algún $K$ fijo que refutaría dicha hipótesis sigue pendiente.

## 5. Intentos de refutación

### 5.1. Longitud y concentración

Usando todo $[1,n]$ en (3), si los dos testigos están en el tercio central y $q\le n^{0{,}410}$, la caja de lado $K+1$ para $K=\lfloor n^{0{,}22}/4\rfloor$ da una fibra de $im-jm'$ con al menos $n^{0{,}03}/16$ puntos. Restar uno de ellos conserva desplazamientos distintos, porque la igualdad del primer desplazamiento fuerza el primer índice y entonces también el segundo, al ser $K<q$. Los testigos se mueven a lo sumo $n/4$. Así falla la unicidad sin el recorte, tal como anticipa [B-184 §5](../../packets/emparejadas/informe.md).

Para un $p$ y hasta $\lfloor n^{0{,}3}\rfloor$ primos $q$, se pueden dedicar hojas distintas a cada índice de un color, $\lceil\log n\rceil$ por índice. Se consumen $O(n^{0{,}425}\log n)$, frente a $|D|\ge n^{0{,}49}s_D$. Esos primos pesan a lo sumo $n^{-0{,}09}$ en masa recíproca. No refutan una afirmación de masa positiva.

En (19), cada $t_q$ es un múltiplo positivo de $q$ en la segunda mitad. Son distintos por $qq'>Y$ y no son múltiplos de $h_q$ pues $qh_q>Y$. Tras la inyección quedan $\gg n^{0{,}49}$ hojas de clase cero. Para una hoja especial fija, cada par de multiplicadores no nulos, de módulo a lo sumo $n^{0{,}01}$, excluye como máximo $1+n^{0{,}499}/q$ enteros candidatos a hoja ordinaria. En total el exponente es $0{,}02+0{,}499-0{,}390=0{,}129$. Quedan $\gg n^{0{,}49}\gg n^{0{,}27}J_q^2$ aristas de color cero en cada primo, pues $J_q\le n^{0{,}11}$. En todo punto positivo acierta a lo sumo una hoja de clase cero. A lo sumo una especial lo tenía reservado. Cada otra especial debe dividir una diferencia no nula $<Y$ en módulo, con a lo sumo un divisor de $D$. Para cualesquiera 26 primos adicionales, exponer sus hojas sin reposición da probabilidad $\le(|D|-|Q|)^{-26}$. La unión sobre puntos y primos cuesta $O(n^{0{,}5-26(0{,}49-0{,}47)})=O(n^{-0{,}02})$. Así puede imponerse grado $\le 27$ fuera de cero. La segunda mitad siempre está fuera de cero y hace efectiva esa cota del cupo.

En (14) cada $p$ permite su propio centro y usa $n/(ph)\le n^{0{,}025}$. La cuenta de exclusiones sube a $O(n^{0{,}159})$, todavía despreciable. Como $J\le n^{0{,}125}$, el funcional mínimo de (14) es de hecho $O(n^{-0{,}12})$ sin hipótesis alguna sobre $U_1$. Esto no garantiza que las clases de esos ejemplos procedan de una misma elección en $[1,n]$ para diferentes $p$. El contenido para las clases reales de §§5.1–5.2 del informe se mantiene.

### 5.2. Ternas y orígenes

Si todas las clases pasan por $c$, el grado real fuera de $c$ es a lo sumo dos, porque tres primos dividirían una diferencia no nula de módulo menor que su producto. Para un color de cualquier $q$, salvo el posible bloque del centro, la diagonal $i=j$ da $N_{ii}\le R^2$. Basta la permutación identidad para $F_q\ge(1-1/B)/\sqrt2$. Por otra parte las incidencias inferiores en ese color suman $s_A+O(q|A|/n)$ en la escala de $u_{q,z}$. El punto excepcional aporta a lo sumo $q|A|/n\le n^{-0{,}111}$, y de ahí $u_{q,z}\ge s_A/2-o(1)$. Esta cuenta es uniforme incluso para colores que no pasan por el centro.

El modelo fraccional toma $\epsilon=1/\log n$. La masa total reservada más la de los estados aislados es $\epsilon^2+(1-\epsilon)(s_A+s_T)<1$. Dentro de la reserva se obtienen las marginales $\epsilon/p$ y las coincidencias $1/(ph)$ en masa absoluta. Los estados aislados completan las marginales. Repartir uniformemente los residuos inactivos, independientemente dados los estados, conserva los productos de dos marginales por diferencia. Las ternas de activas tienen masa $1/(\epsilon phr)=o(1/n)$, positiva. Con al menos una inactiva basta mayorar por $8/(phr)$. La etiqueta alta elegida contra la unión inferior cuesta a lo sumo $\epsilon$ en su escala y da $U_1=o(1)$.

Para el modelo de exactamente $n$ sitios repasé las cuatro posibles pérdidas de §7.

1. Con $\eta=1/\log n$, el piso de $N=(1-\eta)n\eta^2$ cambia su proporción en $O(1/(n\eta^2))=o(\eta)$. Las medias de coincidencia son $\ge n^{0{,}002}/2$ eventualmente. La cota exponencial del autor con $d=\eta/3$ domina $O(n^{0{,}998})$ ensayos. Los factores $(1-\eta)(1\pm\eta/3)$ dejan margen de orden $\eta$ hacia $1-2\eta$ y $1-\eta/2$. El tope de grado se obtiene con probabilidad de fallo $\le n\exp(((e-1)/3-10)/\eta)=o(1)$.
2. Una terna repetida entre dos sitios exige seis activaciones. La esperanza de pares de sitios conflictivos es $O(n^{0{,}896}\eta^{-2})$ por $\sum w_p^2\le n^{-0{,}368}\sum w_p$. Es $o(n\eta^2)$, así que Markov permite borrar $o(n\eta^2)$ sitios. Por el máximo de grado cuestan $o(n)$ parejas. Aunque el borrado altere alguna frecuencia relativa de forma grande, basta la suma de déficits. Los redondeos cuestan $O(n^{0{,}998})$, y $\eta n^{0{,}002}/2\to\infty$ evita exceder la meta en cualquier pareja.
3. En cada primo la demanda antes de completar las activas es $\le(2\eta+s_A+s_T)n/p+O(n^{0{,}499})$. Es menor que la cuota porque $n/p\ge n^{0{,}501}$ y $s_A+s_T<1/3$. Las incidencias iniciales son $O(\eta n)$ y completar parejas cuesta $o(n)$ sitios. Las aisladas y los vacíos completan el intervalo abstracto. En particular el coste **agregado** de las activas altas es $o(1)$.
4. En los sitios de dos o más activas, para el primo $r$ por colorear se prohíben a lo sumo $O(\eta^{-2}(n^{0{,}264}+1))=o(r)$ colores por vecinos. Solo $o(r)$ adicionales pueden alcanzar el tope de $\lfloor n/(4r)\rfloor$ usos porque se colorean $o(n)$ sitios y $n/r\to\infty$ uniformemente. Restan $(s_A+o(1))n$ sitios de activa inferior aislada. Dar a cada inactiva de $q$ al menos $\lfloor s_A n/(3q)\rfloor$ es posible por la cantidad de sitios y por la capacidad restante de cada color. La asignación se puede repetir en otros primos. Esto deja las activas en primer lugar salvo para masa recíproca $o(1)$ por Markov, sin garantizarlo en cada primo.

El último modelo conserva las cuotas de todas las clases, las parejas **activas** redondeadas y las ternas indivisibles con dos activas o más. No prescribe las parejas con inactivas. Al consultar una terna de tres activas que aparezca, $c$ siempre da una solución aislada en el intervalo. Como los cálculos aritméticos de $F_q$ usan esos mismos nombres, la desigualdad (3) separa las particiones de las progresiones auténticas. Para una pareja inferior, su longitud $L_e\le n^{0{,}264}+1<q$ permite reproducir las respuestas binarias a cada etiqueta alta si el origen se elige por $(e,q)$. Un acierto fija el origen por resta, y en su ausencia hay $q-L_e$ orígenes permitidos. No se recuperan así las demás clases ni la compatibilidad con el entero $x_e$.

### 5.3. Relación con el objetivo

El argumento elemental de masas usado en §§1 y 5 se sostiene con las bandas abiertas a la izquierda. La diferencia de pisos para el binomial central da $\sum_{d\le x}\Lambda(d)=O(x)$ por suma diádica. Quitar los pisos en la factorización del factorial cuesta por tanto $O(x)$ y las potencias de grado mayor cuestan $O(\sum_{j\ge2}\log(j)/(j(j-1)))$ tras dividir por $x$. Resulta $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Sumación parcial entre $n^u$ y $n^v$ da $\log(v/u)+O(1/\log n)$, y separar en $\sqrt x$ da $\pi(x)=O(x/\log x)$. Los redondeos de toda la capacidad son $o(n)$. Para $\liminf_n\min U_1\ge d>0$ se excluyen todos los cortes fijos $\exp(-1-d)<c<0{,}368$, de donde $\limsup\varepsilon_n\le \exp(-1-d)$. El antecedente no queda probado. Se mantiene la cota general $1/e$ y las dos preguntas del #688 siguen abiertas.

## 6. Notas propias de lectura_pasos, separadas del dictamen

Estas ampliaciones requieren otra revisión. Las dos primeras se refieren al método del autor. La tercera es un ensayo nuevo sobre (20).

### 6.1. Un exponente variable en (5)

En el lema racional se puede sustituir $\delta^4$ por $\delta^\kappa$ para todo $\kappa>2$ fijo, permitiendo una constante que dependa de $\kappa$. Pongo $a=1-1/\kappa>1/2$ y $t=p^{-1/\kappa}$. La cantidad que se conserva o crece en el corte es ahora $\delta^\kappa MN/(DE_0)$. El factor es $p^{|i-j|} e_{ij}^\kappa/(\alpha_i\beta_j)^{\kappa-1}$. Si nunca alcanza uno, se tiene $e_{ij}\le t^{|i-j|}(\alpha_i\beta_j)^a$.

Para $p$ suficientemente grande en función de $\kappa$, la masa diagonal es $\ge1-2t/(1-t)$ y $\le(\max\alpha\max\beta)^{a-1/2}$. Luego los máximos son $1-O_\kappa(t)$, con el mismo índice por Cauchy como en §2.1. Para las colas de masa total $m=O_\kappa(t)$ la estimación pasa a ser
$$
     1\le(1-m/2)^{2a}+\frac{4t}{1-t}m^a+2m^{2a}.
$$
Como $2a>1$, el último término es $\le m/4$ para $p$ grande. Así $m\ll_\kappa t^{1/(1-a)}=1/p$ y la fracción de aristas con ambas valuaciones en las colas es $O_\kappa(p^{-2a})$. Esta serie converge. Elijo $P_\kappa$ para que el descarte por encima de ese umbral cueste menos de $1/4$. En los primos restantes uso $b=1/(2a)<1$. Por las diagonales,
$$
       \sum e_{ij}^b\le1+\frac{2}{2^{b/\kappa}-1}=C_\kappa .
$$
Descartar $e_{ij}<\tau_\kappa$ cuesta a lo sumo $P_\kappa C_\kappa\tau_\kappa^{1-b}$, que hago $\le1/4$ con una constante positiva. La tupla, la división y los bloques racionales de §2.1 dan $\delta^2 MN\ll_\kappa DE_0$, como se necesitaba en esta rama.

Al levantar se paga de nuevo $\delta^2$ en las masas, así que $\delta^{\kappa+2}MN\ll_\kappa DE_0$. Tras la criba, para $\nu=1/(\kappa+2)$, el término de dos escalas es
$$
    \ll_\kappa (L\log n)^{-2\nu}(M_K N_J)^{1-\nu}.
$$
Cada suma de escalas devuelve a lo sumo $O_{C_0}((\log n)^\nu)$. En (5) se puede usar por tanto $L^{-2/(\kappa+2)}$, en particular $L^{-2/5}$ o $L^{-1/2+\epsilon}$ para cualquier $\epsilon>0$ fijo. El extremo $\kappa=2$ pierde tanto la concentración de las valuaciones como la convergencia empleada. El cambio no obliga a que $U_1$ sea positivo.

### 6.2. En (19) incluso se puede imponer cupo cero

Mantengo la inyección aleatoria de las hojas especiales y las posiciones $t_q$ de la segunda mitad. Para cada otra hoja elijo clase cero con probabilidad $1/100$ y en el resto de los casos una clase uniforme. Estas elecciones son independientes, condicionadas en la inyección. Con probabilidad tendente a uno hay al menos $(|D|-|Q|)/200$ hojas ordinarias de clase cero, por la varianza binomial. La exclusión de $O(n^{0{,}129})$ conflictos por primo sigue dejando $\gg n^{0{,}49}$ aristas de color cero en cada $q$.

Fijados $q,z$, sea $S$ el conjunto de sus índices **positivos** de primera mitad, $m=|S|\le J_q/2+1$. Cada hoja puede acertar a lo sumo una vez en $S$. La suma de probabilidades de acierto para las ordinarias, dada la inyección, es a lo sumo $(1/100+s_D)m$. En efecto cada $t\in S$ es múltiplo de a lo sumo una hoja y el componente uniforme contribuye a lo sumo $m/h$ por hoja. Para la especial del primo $r$, al revelar la inyección sucesivamente, la probabilidad condicional es a lo sumo $m/(|D|-|Q|)$. Cada diferencia $t-t_r$ es no nula y tiene a lo sumo un divisor de $D$.

Sea $Z$ el número total de hojas que aciertan en $S$. Por iteración del momento exponencial a parámetro uno,
$$
 E e^Z\le\exp\left((e-1)m\left(\frac1{100}+s_D+
                  \frac{|Q|}{|D|-|Q|}\right)\right).
$$
El paréntesis es menor que $1/20$ eventualmente, porque $s_D\to\log(499/490)<1/50$. Con $J_q\to\infty$ uniforme resulta $\Pr(Z\ge J_q/8)\le\exp(-J_q/20)$ para todo $n$ grande. El número de consultas es $\le n^{0{,}94}$ y $J_q\gg n^{0{,}03}$. Por unión se puede exigir $Z<J_q/8$ en todas, junto con la abundancia de hojas de clase cero. Sumando el posible sitio cero hay menos de $J_q/4$ índices ocupados en la primera mitad de cada color. Así $k_q(z)=0$ para todos los $q,z$ simultáneamente.

### 6.3. Un ensayo sobre (20) que exige equilibrio en ambos sentidos

En $[0,Y)$ con $Y=\lfloor\sqrt n\rfloor$ escojo un vector $z$ de clases de $Q$ y uno $a$ de clases de $D$. En cada sitio $t$ llamo $x=x(t)$ e $y=y(t)$ a los dos grados, respectivamente. Fijo
$$
 V=x+y,\quad \alpha=\frac{s_Q}{s_Q+s_D},\quad
 \Phi(z,a)=\frac1Y\sum_t\left(1_{V>0}+\frac{(x-\alpha V)^2}{V}\right),
 \qquad 0/0=0.
$$
Para todo perfil inferior de B-208 se cumple
$$
               \min_{z,a}\Phi(z,a)\ll U_1+n^{-0{,}002}.                \tag{R}
$$
La proporción de las dos masas recíprocas se impone con un solo par de vectores y a escala de las incidencias, incluso en los sitios de grado alto.

**Prueba.** Retomo las clases minimizantes en $[1,n]$ y escribo ahora $x=D_Q,y=D_D,V=x+y$, $b=D_P$, $d=D_{A\cup T}$. Pongo $f=x-\alpha V$, $g=b-\beta V$, $\beta=s_P/(s_Q+s_D)$. Ambos vectores de coeficientes tienen media recíproca cero. Aplicando la cuenta de §4 a cada uno,
$$
 E1_{d\ge2} f^2\le2W+(|Q|+|D|)^2/n,\qquad
 E1_{d\ge2} g^2\le\max(1,\beta)^2(2W+|T|^2/n).
$$
Solo donde $bV>0$ hay que pagar algo, y allí $d\ge2$. Se tiene $b\le d-1$ y, usando $|f|\le V$,
$$
        b f^2/V\le \beta f^2+|g||f|
              \le(\beta+1/2)f^2+g^2/2 .
$$
El coste del soporte ponderado por $b$ se acota por $W$. Así se controla la suma completa ponderada por $D_P$. El mismo reparto en bloques de §4.1 transforma **simultáneamente** todas las clases de $Q,D$ en cada bloque. Al omitir los restos no negativos y dividir por $\Omega$ queda (R).

Una forma escalar de intentar una contradicción consiste en fijar $L\ge1$ y estudiar
$$
 M_L=\max_{z,a}\frac1Y\sum_t
             \left(\frac{xy}{x+y}-L\right)_+,\qquad
 G=\frac{s_Qs_D}{s_Q+s_D}.
$$
Solo contribuyen sitios con **ambos** grados mayores que $L$. Se cumple
$$
       G-O_L(U_1+n^{-0{,}001})\le M_L\le G+O(n^{-0{,}001}).             \tag{S}
$$
En efecto, para cada par de vectores la diferencia entre $G$ y su puntuación es
$$
 \frac1Y\sum_t\left(\frac{(x-\alpha V)^2}{V}
                 +\min\left(L,\frac{xy}{V}\right)\right)
       +O\left(\frac{|Q|+|D|}{Y}\right).
$$
Basta desarrollar $(1-\alpha)^2x+\alpha^2y-xy/V=(x-\alpha V)^2/V$ y redondear las longitudes de las clases. El error es $O(n^{-0{,}001})$. La suma promediada es a lo sumo $L\Phi$ y controla $\Phi$ salvo constante. Si $xy>0$, $xy/V\ge1/2$ por integralidad. Si $V>0=xy$, el cuadrado dividido por $V$ vale al menos $\min(\alpha,1-\alpha)^2$. Luego para $L$ fijo la saturación $M_L=G+o(1)$ equivale a $\min\Phi=o(1)$.

Este ensayo implica el de (20). Si $y\ge(1-\alpha)V/2$ se tiene $x/(1+y)\le2/(1-\alpha)$ donde $V>0$. En caso contrario $x/(1+y)\le V\le4(x-\alpha V)^2/((1-\alpha)^2 V)$. Por simetría,
$$
       \frac1Y\sum_t\left(\frac{x}{1+y}+\frac{y}{1+x}\right)\ll\Phi.
$$
El primer término da (20) por el mismo recuento de sitios de grado bajo. La compatibilidad con el segundo y la exigencia de proporciones locales son restricciones adicionales para los mismos vectores. Una cota $M_L\le G-\delta$ con $\delta>0$ fijo eventual, para un solo $L$ fijo, separaría $U_1$ de cero.

### 6.4. Un límite del ensayo, sin la aritmética de las filas

Para ver qué cambia, conservo solo los tamaños de las clases elegidas y la propiedad de que dos de ellas se cortan en a lo sumo un sitio. Para cada primo $p\in Q\cup D$ tomo una fila de $\lfloor Y/p\rfloor$ o $\lceil Y/p\rceil$ sitios según un tamaño permitido, fijado por adelantado. Prescindo del paso y de la congruencia. El siguiente ejemplo usa dos copias disjuntas de un plano afín dentro de $[0,Y)$.

Sea $r$ primo entre $n^{0{,}20}$ y $n^{0{,}21}$, disponible por la estimación de masa. Cada plano $\mathbb F_r^2$ ocupa $m=r^2=o(Y)$ sitios. En un plano, para una familia con $N\asymp Y$ incidencias en total, uso rectas paralelas de una pendiente reservada para la familia. En cada recta coloco filas completas disjuntas hasta que la siguiente no quepa, y paso a la siguiente recta. Al consumir una pendiente tomo otra nueva. Una recta deja menos de $B=\lceil n^{0{,}11}\rceil$ sitios sin usar, excepto la parte final sin completar. Bastan
$$
          1+\frac{N}{r(r-B)}=O(n^{0{,}10})=o(r)
$$
pendientes. Así se pueden separar las de las dos familias. Por intersección de rectas distintas se cumple el tope de un sitio por pareja, y las filas de la misma recta son disjuntas.

El grado de cada familia en el plano tiene media $\mu=N/m\to\infty$ y máximo $\le1+\mu/(1-B/r)=(1+o(1))\mu$. Por igualdad de las desviaciones positivas y negativas en suma, $\sum|d-\mu|=o(N)$. Para todo umbral fijo, solo $o(m)$ sitios del plano quedan por debajo de él y reciben $o(Y)$ incidencias de la otra familia.

* En **un** solo plano para ambas bandas, las dos medias están en las proporciones prescritas salvo los redondeos. Por tanto $\sum |x-\alpha V|=o(Y)$, lo que basta para $\Phi=o(1)$ ya que $(x-\alpha V)^2/V\le|x-\alpha V|$. El soporte cuesta $m=o(Y)$.
* En **dos** planos coloco en el primero un cuarto de la masa de $Q$ y tres cuartos de la de $D$, y en el segundo el resto. Basta cortar la lista de primos de cada banda al rebasar la masa indicada, con error $o(1)$ por el peso máximo. Los dos cocientes recíprocos promediados tienden a cero, pues para todo $K$ fijo en cada plano los sitios de grado menor que $K$ reciben $o(Y)$ incidencias del otro lado y en el resto se divide por al menos $K$. Así pasa la prueba de (20) para todo $K$ fijo en ambos sentidos y el soporte sigue siendo $o(Y)$. Sin embargo, en el primer plano
$$
        Y^{-1}\sum(x-\alpha V)=-\frac{s_Qs_D}{2(s_Q+s_D)}+o(1).
$$
Por Cauchy, $\sum (x-\alpha V)^2/V\ge(\sum(x-\alpha V))^2/\sum V\gg Y$ en ese plano. El criterio conjunto falla para estos grados.

Son ejemplos para perfiles dados en un modelo de conjuntos. El primer ejemplo muestra que incluso (R) deja pasar concentraciones si se olvida la aritmética. El segundo distingue las demandas sobre el mismo perfil. Ninguno proporciona clases reales ni una comparación estricta entre óptimos aritméticos.

## 7. Fuentes, comprobaciones y relevo

Leí las instrucciones de entrada, estado, procedimiento y obstáculo, las siete fuentes de la ficha B-208, el [informe completo](../../packets/una_opcion/informe.md), el verificador y el recibo de una_opcion. Revisé los dos programas de B-196 y B-204 citados por el autor. Consulté para contraste los desplazamientos de B-184 §5, la cuenta previa de [B-192 §§2–3.1](../../packets/estrellas_criticas/informe.md) y el [alcance de B-207](../frontera_entera/alcance.md). La consulta del resto del catálogo, el diario, los intentos y los antecedentes fue selectiva. Los resultados analíticos de B-146 y B-152 no se usan como premisas. Los métodos de Green y Walker para las valuaciones y de Selberg para la criba se acreditan como en la fuente. Solo reviso las versiones demostradas en el paquete. No he consultado artículos externos ni realizado una verificación en Lean.

La clave de la reserva es 505b49ff8ee96eb9d3ab66caeb93f4c9fb13cca2f3191727b6a253122016bf87. Las siete huellas de la ficha en la base y en la copia coinciden con las líneas 373–379 del informe de autor. Cotejé los quince SHA-256 de su §8 sobre la versión a la que corresponden. Los documentos de estado del autor están en 5ce0f876c7896c849edd2844d4fbeaa2cf71b6bd, versiones 47/7/76. El recibo citado está en 25d13fe2ca8e1f23a1fe5a6f9b210549a0ca688a. Al reproducirlo en 8a281856affaf7f0ab3c3ec86180e87000244d81 cambió únicamente el tiempo de ejecución de 1,07 a 0,819 segundos. La huella del relevo corresponde a esa segunda ejecución. En la consulta de main local 59e0664344c3d129240586ed8e3007f991145342, versiones 49/7/81, no habían variado la ficha, la reserva de revisor, el relevo de productor ni ninguna de sus siete fuentes y tres evidencias. La copia permanece en 49/7/79.

~~~text
cd6506644deed6fabd1932679d3d7db2b9fa9c477a6a4f0bc696bc30ccc741d7  docs/STATE.md
af7b143b5ac82c1414e9426f3be6ce00a7d7fa42c0f9f886b5b2ff31755ea8b0  docs/research/priority-state.json
896e291c3d65af45d84cea26b0ac9506319e83f2e4f1e25fca778df82baa4035  research/packets/una_opcion/informe.md
e807717c56cb266e746336a3656bb20e37ac7a789114aae7600d0071c459659c  research/packets/una_opcion/verificar.py
6a20569eb17726ed482473938d3fc5058328ce582895c1f3c09567b05bb64441  research/packets/una_opcion/gate0_receipt.json
c217d6e64e6e4114e755888e3410e5be53891bda6939ffac340aeb3216ce9c58  research/reviews/una_opcion/control.py
b70ffdb8cc52a084ed54996a925195a0e49cf71d56dead2436543188ec17b895  Encabezado y §1 de esta lectura, hasta el primer salto de línea tras el último párrafo
~~~

Con Python 3.12.14 ejecuté desde la raíz de la copia estos comandos para cada uno de los cuatro programas.

~~~sh
for f in research/packets/choque_entre_bandas/verificar.py research/reviews/entera_cuarta/control.py research/packets/una_opcion/verificar.py research/reviews/una_opcion/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
~~~

Cada programa dio códigos 0 y 10 en los modos normal y de falsación, sin salida de error. Al optimizar se mantuvieron los códigos y las salidas byte por byte. Las huellas ordinarias de B-196 y B-204 coinciden con las del §8 del autor de B-208. Los 237 bytes ordinarios de B-208 dieron SHA-256 a41ee980f719744c8457c68f69b37b64e21f812f78f40a43e038a1b0c506a80d. Sus 51 bytes de falsación dieron 455f6f58f1b53da133f196db6f382b49917d4df4174970be1787a6be55acd33c.

El verificador del productor comprueba correctamente las identidades y los ejemplos finitos que anuncia. El caso de módulo 17 muestra por qué la unicidad individual no basta para levantar el rectángulo. La poda usa las probabilidades originales. Las pruebas de bloques y de hojas son miniaturas. La asignación discreta controla todas las cuotas y las ternas que contienen al menos dos activas en su caso de prueba. Su comparación final de 28 y 29 se refiere a la etiqueta marcada del centro, sin minimizar entre todas las clases. El programa no demuestra la estimación asintótica ni la separación del primer coste.

La salida de mi [control independiente](control.py) y la de su mutación fueron las siguientes.

~~~text
CONTROL_OK productos (10, 24, [2, 0]) bloques (15027, 6, 11109, 1, 71, 48) mínimos (899, [('35/286', '12/143'), ('1/8', '5/44')]) cupos (100000, 1609, 24, 96, 6049, 6052) traslados (120, 15) rejillas (4816, 7396)
VIOLATION: cupo por sitio 7949 sitios 1 exigidos 4 cupo declarado 1
~~~

* Las diez razones con alturas $2,3$ son distintas en ambos módulos. Entre sus 24 productos racionales hay dos pares que se confunden módulo 37 y ninguno módulo 73. Por ejemplo $4\equiv-1/9\bmod37$. El margen para productos requiere $q>72$ en esta prueba.
* Para $n=10^{10}$ uso las bandas reales y calculo todos los pisos de potencias por comparaciones enteras. En $q=50741$, $z=0$, salen $R=15027$, seis bloques, 11109 sitios inferiores de ese color contando el resto, una pareja de pasos en conflicto con ambos testigos y 71 aristas procedentes de grupos de tres. De las 720 permutaciones hay 48 con todas las entradas elegidas nulas. Dan uno en (2), a diferencia de la diagonal.
* En $Y=44$, $Q=\{11,13\}$, $D=\{29,31\}$, agoto las 899 selecciones de clases. En (17) se obtiene $35/286$ con una sola selección frente a $12/143$ si se minimiza por separado para cada primo. En la suma anterior a (18), con la misma ponderación, los respectivos valores son $1/8$ y $5/44$. Esta prueba usa módulos de ejemplo.
* Para la falsación vuelvo a $n=10^{10}$, $Y=100000$, las 1609 hojas de $D$ y los primeros 24 primos de $Q$. Reservo cuatro hojas por primo para un sitio en la segunda mitad. En color cero hay entre 6049 y 6052 aristas por primo. Solo se ocupa el sitio cero en la primera mitad, insuficiente para el cupo positivo en color alguno. La mutación suma las hojas disponibles por mitad sin exigir índices distintos. Declara posible el cupo uno para 7949 pese a disponer de un único sitio de los cuatro exigidos. Esta miniatura no implica el resultado eventual de §6.2.
* En $n=1998$ controlo los traslados de 120 bloques en 15 elecciones inferiores, con resto estricto en las 15. Contrasto las desigualdades con errores finitos de §4 y §§6.3–6.4, incluida la identidad de la puntuación con el redondeo de longitudes. En los planos de orden 43 se conservan las longitudes de 4816 filas y el tope de un sitio por pareja. La suma de $(x-y)^2/(x+y)$ pasa de cero a 7396.

Ejecuté también los controles siguientes.

~~~sh
d=research/reviews/una_opcion
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$d/control.py"
git diff --check
git diff --no-index --check /dev/null "$d/control.py"
git diff --no-index --check /dev/null "$d/informe.md"
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

La inspección estática pasó sin errores ni avisos. Las comparaciones directas de ficheros nuevos devolvieron 1 por diferencia sin diagnósticos de espacios. El control local dio «1972 archivos, 370 módulos, 198 lemas y objetivos, 70 investigaciones y 5 reservas. Control local OK.». Sin verificación global ni cambios de catálogo.

**Relevo.** Recomiendo aceptar la prueba escrita del autor con la precisión de §2. Los §§6.1–6.4 quedan separados para otra revisión. El primer ensayo que propongo es buscar un déficit fijo en (S) para $L=1$, conservando el paso y origen de cada fila al contar los sitios donde ambas bandas tienen grado mayor que uno. Las rectas de §6.4 impiden deducirlo solo de las longitudes y la unicidad de cruces. La primera clase sigue abierta.
