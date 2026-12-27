# B-228 · Separación de los dos cortes exactos del problema 688

**Propuesta de brecha_entera.** Prueba escrita y controles de cálculo. La revisión de esta prueba corresponde a un lector independiente.

## Punto de partida y ensayo registrado

Para $I=\{1,\ldots,n\}$ y los primos $n^c<p\le n$, se elige una clase por primo. En la relajación se elige una distribución de probabilidad en sus clases y se pide grado esperado al menos uno en cada posición. Sean $\varepsilon_n$ y $c_*=\varepsilon_n^*$ los supremos de los exponentes positivos que admiten cobertura entera y fraccionaria, con valor cero para el conjunto vacío. Escribo

$$
 L=\log n,\qquad \alpha=1/e,\qquad
 \delta=(3\alpha-1)/2,\qquad a_n=n^{-\delta}/\sqrt L.
$$

La hipótesis inicial es que existen $\kappa,\eta>0$ tales que, para **todo** $n$ suficientemente grande, en $[c_*-\kappa a_n,c_*]$ cada elección entera deja al menos $\eta n a_n$ huecos. Implicaría $\varepsilon_n^*-\varepsilon_n\ge\kappa a_n$. Es una escala menor que $L^{-A}$ para todo $A$ fijo. No decide ninguna de las dos preguntas originales.

**Ensayo inicial.** Suavizar un minimizador dual en el corte exacto mediante traslaciones truncadas, estimar el exceso ponderado en una banda inferior y pagar la incorporación de todos los primos nuevos. Hay que poder refutar el argumento si el primo excluido en el supremo, la masa en el borde, el coste de las clases que se incorporan o la cola del tercer momento absorben la ganancia. El criterio de parada es obtener una constante justificada o aislar el primer paso insuficiente. Se deja fuera el problema del defecto agregado.

## 1. Resultado

Sea $h_n(c)$ el mínimo número de posiciones sin cubrir a corte $c$, entre todas las elecciones enteras. Uso las constantes

$$
 \begin{split}
 J&=0{,}14923041,\qquad R=1{,}650015,\qquad Q=0{,}937,\\
 A&=(1-\log 2)\sqrt{\frac{3}{8\alpha}}\exp(-3\alpha J/2).
 \end{split}
$$

Para cada $\kappa\ge0$ fijo se tiene

$$
 \boxed{\quad
 \liminf_{n\to\infty}
 \frac{h_n(c_*-\kappa a_n)}{n a_n}
 \ \ge\ \frac{(A Q^{3/2}-\kappa/\alpha)_+}{R},
 \qquad
 \liminf_{n\to\infty}\frac{c_*-\varepsilon_n}{a_n}
 \ \ge\ \alpha A Q^{3/2}>0{,}09520 .\quad}                  \tag{1}
$$

En particular, en **todos** los cortes $c\ge c_*-0{,}04a_n$ y para todo $n$ suficientemente grande quedan al menos $0{,}0909 n a_n$ huecos. Con $0{,}09a_n$ aún quedan $0{,}0085 n a_n$. Los tamaños iniciales no se hacen efectivos. El factor $Q^{3/2}$ procede de un refinamiento separable en §§4–5. Si se omite, en las cotas simbólicas de (1) se cambia $Q^{3/2}$ por $1/\sqrt R$. La cota decimal para la separación pasa a $0{,}08171$.

El punto que cambia respecto a [B-213, (12)](../capacidad_fina/informe.md) es obtener una pérdida **positiva en el óptimo finito**, por la elección de una sola clase por primo. Incluso el error $O(\exp(-b\sqrt L))$ de su comparación (8) es demasiado grande para obtener (1) por sustracción. Los desarrollos asintóticos solo se necesitan aquí para acotar factores de tamaño constante. El §7 da además una separación elemental en la escala menor $n^{-1/(2e)}/\sqrt L$.

## 2. El dual en el último salto y las traslaciones

Para pesos $z_i\ge0$ en $I$, escribo $M_q(z)=\max_{a\bmod q}\sum_{i\equiv a\ (q)} z_i$ para todo entero $q\ge1$. Sean $F_n(c)$ el máximo de la mínima suma de probabilidades en las posiciones y $S_n(c)=\sum_{n^c<p\le n}1/p$. Recordemos la dualidad de la [ronda 5](../../../concentracion/ronda5/capacidad_geometrica.md) y [B-213, §5.1](../capacidad_fina/informe.md),

$$
 S_n(c)\ \le\ F_n(c)=
 \min_{v\ge0,\ \sum v_i=1}\sum_{n^c<p\le n}M_p(v)
 \ \le\ S_n(c)+\pi(n)/n .                                           \tag{2}
$$

En efecto, para cada peso de masa uno la mayor suma ponderada sobre el compacto convexo de grados fraccionarios es la suma de esos máximos, por separación de las elecciones. Domina el mínimo de cada vector de grados. Si $t>F_n(c)$, el compacto y $[t,\infty)^n$ son disjuntos. El vector del punto más próximo del primero al punto más próximo del segundo los separa estrictamente por proyección sobre la recta que los une. Esto se sigue derivando las distancias al cuadrado a lo largo de los segmentos en cada conjunto. El vector tiene coordenadas no negativas por las direcciones libres del segundo conjunto. Normalizarlo da un peso cuyo máximo es menor que $t$. El mínimo se alcanza por continuidad. Los dos extremos de (2) salen de distribuciones uniformes por primo y de pesos uniformes por posición.

El hecho $S_n(c)=-\log c+O(1/L)$ en compactos de $(0,1)$, y $\pi(n)=O(n/L)$, bastan para $c_*=\alpha+O(1/L)$ por (2) y monotonía. En §7 se recuerda una prueba elemental. Para $n$ grande, $c_*$ es interior y el conjunto factible es un segmento inicial abierto a la derecha. En efecto, $F_n$ es constante por tramos y continua por la derecha porque el corte es estricto. En particular

$$
 p_*=n^{c_*}\text{ es primo},\qquad
 F_n(c_*)<1\le F_n(c_*-).
$$

Elijo un minimizador $v$ en $c_*$, y pongo $B_n=n\max_i v_i$. Siempre que $n^c<p\le n$ se tiene $M_p(v)\ge1/p$. En $c_*$ la suma de sus excedentes sobre $1/p$ es a lo sumo $\pi(n)/n$. Para alguna constante fija $0<\theta<1$ hay $\gg n/L$ primos en $(\theta n,n]$ por las cotas de Chebyshev. Cada uno tiene $M_p(v)\ge B_n/n$, luego $B_n=O(1)$. Así

$$
 0<1-F_n(c_*)\le M_{p_*}(v)
 \le B_n(1/p_*+1/n)=o(a_n).                                         \tag{3}
$$

La desigualdad central evalúa el dual con un primo más en el **mismo** peso. En la cuenta de los huecos basta el signo $1-F_n(c_*)\ge0$. El tamaño del salto servirá en (19).

### Lema 1. Promedio truncado y contabilidad finita

Para cualquier $v\ge0$ de masa uno, con $B_n=n\max_i v_i$ y $1\le h\le n$ entero, extiendo $v$ por cero y en $I$ tomo

$$
 w_i=h^{-1}\sum_{j=0}^{h-1}v_{i-j},\qquad \tau=\sum_{i\in I}w_i.
$$

Entonces $0\le w_i\le B_n/n$, $|w_{i+1}-w_i|\le B_n/(nh)$ en el interior,
$0\le1-\tau\le B_n(h-1)/(2n)$ y para todo $q\ge1$,

$$
 M_q(w)\le M_q(v),\qquad
 \left|\sum_{i\equiv a\ (q)}w_i-\tau/q\right|\le 1/h.               \tag{4}
$$

Cada traslación en $j$ pierde a lo sumo $jB_n/n$ y manda la preimagen de una clase a un subconjunto de una clase. Para la segunda cota, a cada $i$ de origen le quedan $\ell_i=\min(h,n-i+1)$ traslaciones consecutivas, con diferencia respecto de $\ell_i/q$ menor que uno en cada clase. Se multiplica por $v_i/h$ y se suma.

Regreso al minimizador en $c_*$. Sea $D_{\rm tot}$ el grado de una elección entera a corte $c\le c_*$, $G$ sus huecos y $D$ el grado de cualquier subfamilia. De (4) resulta

$$
 \frac{B_n}{n}|G|\ \ge\ \sum_{i\in G}w_i
 \ \ge\ \sum_i w_i(D(i)-1)_+
       -(1-\tau)+(1-F_n(c_*))
       -\sum_{n^c<p\le p_*}\left(\frac{\tau}{p}+\frac1h\right).      \tag{5}
$$

En efecto, $\sum w_iD_{\rm tot}(i)=\tau-\sum_G w_i+\sum w_i(D_{\rm tot}(i)-1)_+$ y se mayoran las clases antiguas por $M_p(v)$ y las nuevas por (4). La identidad de huecos usa que el grado es entero. Si $c=c_*$, la última suma está vacía.

**Extremos que importan.** Con $v$ de masa uno en $n$, $\tau=1/h$. De ahí la necesidad de controlar $B_n$. Para $n=3$, $h=q=2$, $v=(0,1,1)/2$, el peso truncado es $(0,1,2)/4$ y $M_2(w)=M_2(v)=1/2$. Al dividir por $\tau$ se obtiene $2/3$ en esa clase y al trasladar cíclicamente se llega a $3/4$. Ninguna de esas sustituciones conserva la primera cota de (4).

## 3. Marcas con un peso en la posición

Para los lemas 2 y 3 tomo $\alpha\le u\le0{,}37$, incluso variable con $n$, $P=n^u$, $b>1$ fijo,
$S=(P,bP]\cap\mathbb P$, $s=|S|$, $K=\lceil n/P^2\rceil$, $B=\sqrt{sK}$.
Con una clase arbitraria por primo, escribo $a_p$ para su residuo, $I_p$ para su indicador y $d_S=\sum_{p\in S} I_p$.
Para cada par no ordenado $e=\{p,q\}$ de $S$ sea $M_e=pq$ y $1\le z_e\le M_e$ el representante de la clase común. Su fila consta de $y=z_e+tM_e\in I$, con $0\le t<K$. Marco el tercer primo $r\in S\setminus e$ en ese $y$ si $I_r(y)=1$ y $d_S(y)\le H=2\sqrt s$. La posición y el índice de una marca están determinados por $(e,r)$ dado que $P^3>n$.

En lo que sigue un peso espacial $f$ puede depender de todos los datos. Se supone, para $C$ fijo,

$$
 0\le f_i\le C,\qquad
 |f_{i+1}-f_i|\le C/h,\qquad h=\lfloor n^{0{,}9}\rfloor,\qquad
 d=\frac1n\sum f_i,\qquad q_f^2=\frac1n\sum f_i^2.                  \tag{6}
$$

### Lema 2. Marcas por celdas de producto

Para cualquier familia $\mathcal E$ de pares distintos de $S$ y pesos $0\le\omega_r\le1$,

$$
 \sum_{e\in\mathcal E}\sum_{r\ {\rm marcado\ en}\ e}\omega_r f_{y(e,r)}
 \ \le\ |\mathcal E|\,q_f\sqrt{\frac83 K\sum_{r\in S}\omega_r^2}
       +o(s^2 B).                                                   \tag{7}
$$

El error es uniforme para $b,C$ fijos. Solo se usa cuando $|\mathcal E|\asymp s^2$. La aplicación directa de [B-218, (8)](../incidencias_altas/informe.md) daría aquí $C$ en lugar de $q_f$.

**Recorte previo y entrada de determinante.** El recorte de [B-218, (1)](../incidencias_altas/informe.md) satisface

$$
 \sum_{d_S>H}d_S\le2s,\qquad \sum_{d_S>H}d_S^2\le2s^2.              \tag{8}
$$

En efecto, si hay $J_0$ sitios de este tipo y la suma de grados allí vale $V$, dos sitios distintos comparten a lo sumo dos primos. Contando pares de sitios en cada clase, $V^2/s\le V+2J_0^2\le V+V^2/(2s)$, y se usa $d_S\le s$. La cola cúbica de esos sitios no se utiliza.

Preciso las entradas de [B-218, §§2–4 y apéndice](../incidencias_altas/informe.md) para comprobar el cambio de escala. En una familia de $N\ge n^{1-u+\eta}$ filas distintas, $\eta>0$ fijo, los puntos $(M_e:z_e:1)$ son distintos por factorización única y tienen altura $\le n$. Una marca da $z_e+tM_e\equiv a_r\bmod r$, con $t<K<P<r$. No hay ambigüedad entre los índices enteros y los residuos. Con $0<\epsilon<\min(1/100,\eta/2)$, las entradas son las siguientes.

* Para un grupo de $J_0$ puntos con determinante de evaluación $\Delta\ne0$ de grado $T$ en el plano o en una componente de grado fijo $d_0$, sean $v_{r,t}$ los recuentos en el grupo tras la poda del §3 de B-218. Por su (3), con $D_0=T+1$ en el plano o $D_0=d_0$ en la componente,

$$
 \sum_{r,t}\left(\frac{v_{r,t}^2}{2D_0}-v_{r,t}\right)\log r
 \ \le\ \sum_{r\in S}{\rm ord}_r(\Delta)\log r .                    \tag{9}
$$

Para una pendiente fija se filtran las formas por potencias de $Y+tX-a_r Z$ módulo $r$. Cada nivel pierde a lo sumo $D_0$ dimensiones. En la curva, la poda asegura que la recta es coprima con la reducción de la ecuación. En cada menor de $v$ filas de ese grupo se ganan al menos $\sum_{j<v}\lfloor j/D_0\rfloor$ factores $r$. Laplace por grupos permite sumar las ganancias sin imponer una base común a las pendientes.

* Si quedan $N_i>n^{0{,}39}$ filas, con $T_i=\lfloor\sqrt{N_i}n^{-\epsilon}\rfloor$ se agrupan todas salvo $N_{i+1}\ll T_i^2 n^\epsilon$ de ellas. Se extraen bases del plano de tamaño $\binom{T_i+2}2$ hasta que falte rango. El resto está en una curva de grado $\le T_i$. Para los factores irreducibles sobre $\mathbb C$ de grado suficientemente grande, [B-218, (6) y apéndice](../incidencias_altas/informe.md) usa $O_\epsilon(d_0^2 n^\epsilon)$ puntos por factor y $\sum d_0^2\le T_i^2$. Para factores de grado acotado, más de $d_0 T_i$ puntos fuerzan ecuación primitiva entera de altura polinómica por menores y Bézout. Se extraen bases del cociente, dejando a lo sumo $d_0 T_i$ puntos por factor. Su tamaño de base es $d_0 T_i+O_{d_0}(1)$.
* La poda en cada grupo cuesta $O_{\epsilon,b}(K)$ marcas por fila. En componentes de grado al menos dos, el doble resultante del §3 de B-218 deja solo $O_\epsilon(1)$ primos excepcionales de $S$ por componente. Para una recta no vertical $Y=cZ+aX$, excluidos los divisores de los denominadores, la coincidencia con la recta modular exige $y\equiv c\bmod r$ en el sitio marcado. Si $y\ne c$ cuesta $O_\epsilon(1)$ por término al dividir el numerador de $y-c$. Hay a lo sumo un término de igualdad, de coste $\le H=o(K)$. Para una recta vertical la reducción primitiva no tiene el factor prohibido. Aquí basta el coste por fila **sin** reincorporar el término de igualdad.

El antecedente de (9) es el determinante de incidencias parciales de [Xu, proposición 4.1, pp. 7–8](https://arxiv.org/pdf/2612.26206v1#page=7). La separación de las pendientes y la poda que se usan aquí son las de B-218. Para el recuento en curvas basta su apéndice, que demuestra la versión con pérdida $n^\epsilon$ de la cota de [Binyamini, Cluckers y Novikov, teorema 1, p. 2](https://arxiv.org/pdf/2302.04209v2#page=2).

En particular la prueba de [B-218, (7)](../incidencias_altas/informe.md) da para el vector $V$ de marcas supervivientes por $(r,t)$, dividido por $N$, con $\bar m$ la media de marcas **antes** de podar pero tras (8),

$$
 \|V\|_2\le\sqrt{4/u}+o(1)+O\!\left(\sqrt{\bar m\,n^\epsilon/\sqrt N}\right).
$$

En efecto, partiendo de $N_0=N$ y repitiendo sobre el resto se puede usar su (4) en cada grupo. El aporte en norma de la etapa $i$ es a lo sumo
$(N_i/N)(\sqrt{4/u}+o(1))+(5N_i\sum_{\rm etapa}m_e/(N^2T_i))^{1/2}$,
donde $m_e$ cuenta las marcas previas a la poda. Se suman por Cauchy con $\sum N_i/N=1+o(1)$ y $\sum N_i/(NT_i)\ll n^\epsilon/\sqrt N$. Las últimas $\le n^{0{,}39}$ filas con todas sus marcas aportan a lo sumo $n^{0{,}39}\sqrt s/N=o(1)$. Así $\bar m\le B\|V\|_2+O_{\epsilon,b}(K)$ da $\bar m=O_{\eta,b}(B)$ porque $K=o(B)$ y $Bn^\epsilon/\sqrt N=o(1)$. El término con $\bar m$ es $o(1)$ y **solo la primera etapa** aporta al término constante de la norma. Este razonamiento es independiente de la distribución de productos.

**Ajuste de esa primera etapa.** Fijo

$$
 \lambda=0{,}102,\qquad \eta=0{,}001,\qquad
 0{,}1<\lambda,\qquad \lambda+\eta<3\alpha-1 .
$$

Divido $[P^2,b^2P^2]$ en celdas de anchura $P^2 n^{-\lambda}$, con la última eventualmente más corta. Reparto las filas de $\mathcal E$ por $M_e$. Considero primero una celda con
$N\ge n^{2u-\lambda}/L^4$. Se tiene $N\ge n^{1-u+\eta}$ para $n$ grande, y en su primera etapa
$T=T_0<P$, $\rho=\log_n T\ge u-\lambda/2-\epsilon-o(1)$.

Para una base del plano de esa etapa, pongo $m$ igual a la parte entera del extremo izquierdo de la celda. En el determinante de todos los monomios $X^iY^j$, $i+j\le T$, cambio $X$ por $X-m$. Es un cambio triangular entero de diagonal uno, por tanto la valoración (9) del **determinante original** sigue disponible. Tampoco se mueve el índice del sitio marcado. Ahora $0\le M_e-m\le P^2 n^{-\lambda}+1$ y $1\le z_e\le b^2P^2$. Pasando además a factoriales descendentes se extrae de $\Delta$ el divisor $\prod_{i+j\le T}i!j!$, coprimo con los $r\in S$ porque $T<P$. Como $\sum i=\sum j=T J_0/3$ y $\log(i!)\ge i\log T-O(T)$ uniformemente, queda

$$
 \log_n\frac{|\Delta|}{\prod_{i+j\le T}i!j!}
 \ \le\ (4u-\lambda-2\rho)\frac{T J_0}{3}+o(T J_0).
$$

Aquí el factor $J_0!$ de la expansión cuesta $o(TJ_0)$ en base $n$. Al sustituir en (9), usando $\log_n r=u+O_b(1/L)$, $2D_0/J_0=(4+o(1))/T$ y $\bar m_{J_0}=J_0^{-1}\sum_{r,t}v_{r,t}$,

$$
 \sum_{r,t}(v_{r,t}/J_0)^2
 \le \frac{8(2u-\lambda/2-\rho)}{3u}+o(1)+5\bar m_{J_0}/T
 \le \frac83(1+\epsilon/u)+o(1)+5\bar m_{J_0}/T.                   \tag{10}
$$

La mejora $\lambda/2$ en la altura media compensa la reducción de grado. En componentes de grado acotado uso directamente [B-218, (5)](../incidencias_altas/informe.md) **sin trasladar**. El coeficiente $(2u-\rho)/u\le1+(\lambda/2+\epsilon)/u+o(1)$ es menor que $8/3$. La aplicación solo requiere la base del cociente de monomios no divisibles por el principal, que también permite extraer los factoriales. En consecuencia la misma suma por etapas da

$$
 \|V\|_2\le\sqrt{\tfrac83(1+\epsilon/u)}+o(1)                       \tag{11}
$$

en todas estas celdas, uniformemente para $\epsilon$ fijo. No se usa la versión de [B-218, (8)](../incidencias_altas/informe.md) para $N$ tan pequeño.

**Reintroducción del sitio.** Pongo $F_t=f_{1+tm}$ si $1+tm\le n$ y $F_t=0$ en otro caso. Para una marca de la celda, $1+tm\le y$ y

$$
 |y-(1+tm)|\ll_b P^2+K(P^2n^{-\lambda}+1)=o(h).
$$

Por (6), sustituir $f_y$ por $F_t$ cuesta $o(1)$ por marca. Como $m\ge P^2-1$ y $m\ll_b P^2=o(h)$, comparar los bloques de $m$ posiciones con su primer término da

$$
 \sum_{0\le t<K}F_t^2\le \frac nm q_f^2+O_C(n/h+1)
                         \le K(q_f^2+o(1)).
$$

En el bloque final incompleto se paga como mucho $C^2$. Cauchy contra la tabla $\omega_r F_t$ en (11) da para la **media** de las filas de esta celda la cota $q_f\sqrt{(8/3)K\sum\omega_r^2}$ con el factor adicional $\sqrt{1+\epsilon/u}$ y error $o(B)$. La poda cuesta $O_{\epsilon,b,C}(K)=o(B)$ por fila. El coste medio de sustituir los pesos es $o(1)\bar m=o(B)$.

Las $O_b(n^\lambda)$ celdas pequeñas contienen juntas $O_b(n^{2u}/L^4)=o(s^2)$ filas. Si hace falta, se amplía esa unión con filas distintas de $S$ hasta $\lceil n^{2u}/L^3\rceil$. Este número es $n^{2u+o(1)}$ y menor que $\binom s2$ para $n$ grande. El recuento previo $\bar m=O(B)$ basta para que su contribución sea $o(s^2B)$. Sumando y haciendo primero $n\to\infty$ y luego $\epsilon\downarrow0$ se obtiene (7).

## 4. Del equilibrio de los grados al exceso ponderado

### Lema 3. Límite ponderado

Bajo (6), sea $\mathcal P=(P,n^v]\cap\mathbb P$, una clase por primo, $D=\sum_{p\in\mathcal P} I_p$ y $W_f=\sum f_i(D(i)-1)_+$. Escribo $W_1$ para el exceso sin peso. Se tiene

$$
 \boxed{\quad W_f\ge
 \left(\frac{d^2}{q_f}\sqrt{\frac{3}{8u}}\log\frac vu-o(1)\right)
 \frac{n^{(3-3u)/2}}{\sqrt L}.\quad}                               \tag{12}
$$

Sirve $v=0{,}43$ sin ninguna condición adicional. Sirve $v=1/2$ en toda sucesión con $W_1=o(n)$. El cociente se toma como cero cuando $q_f=0$. En particular, si $C=1$, $d^2/q_f\ge d^{3/2}$. La misma cota para una banda sigue valiendo al añadir clases, por monotonía. En la variante hasta la raíz basta verificar $W_1=o(n)$ en la banda indicada.

**Prueba.** Basta trabajar con $d$ separado de cero y $W_f\le n^{0{,}97}$. En efecto $d\le q_f$ por Cauchy, así que los casos con $d\to0$ se siguen de $W_f\ge0$. La potencia objetivo es menor que $0{,}97$ en todo el compacto de $u$. El argumento por subsucesiones da uniformidad para $v=0{,}43$. En $v=1/2$ el error puede depender de la cota impuesta a $W_1/n$ que tiende a cero.

Sea $\Omega=\{D\ge2\}$, $\mathcal P_0=(P,n^{0{,}43}]\cap\mathbb P$, $D_0=\sum_{\mathcal P_0}I_p$. Denoto sus masas recíprocas por $m=\sum_{\mathcal P}1/p=\log(v/u)+o(1)$ y $m_0=\sum_{\mathcal P_0}1/p=\log(0{,}43/u)+o(1)$, separadas de cero. Para todo módulo $l\ge1$ y toda clase se tiene

$$
 \frac1n\sum_{i\equiv a\ (l)} f_i=\frac d l+O_C(1/h).
$$

En bloques completos de longitud $l$ la diferencia del término seleccionado con la media es a lo sumo $Cl/h$. El último bloque cuesta $O(C)$ antes de dividir por $n$. Así, por el resto chino para pares distintos y $\sum_\Omega f_iD(i)\le 2W_f$,

$$
 \begin{split}
 \sum_\Omega f_iD_0(i)^2
    &= d n m_0^2+O_C(n/P+n|\mathcal P_0|^2/h+W_f)
     =d n m_0^2+o(n),\\
 \sum_\Omega f_i\left(\sum_{\mathcal P_0} c_p I_p(i)\right)^2
    &\le 2W_f\max|c_p|^2+
             O_C\left(\frac n h\left(\sum|c_p|\right)^2\right)
       \quad\text{si }\sum_{\mathcal P_0}c_p/p=0.                  \tag{13}
 \end{split}
$$

Cada producto $I_p I_q$ con $p\ne q$ está soportado en $\Omega$. Su parte principal en la segunda línea es $-dn\sum c_p^2/p^2\le0$. Los términos diagonales se pagan solo dentro de $\Omega$.

Con $0<\xi<b-1$ fijo, tomo $S_0=(P,(1+\xi)P]\cap\mathbb P$, $s_0=|S_0|$ y

$$
 X=\sum_{p\in S_0} I_p,\quad a=\sum_{p\in S_0}1/p,\qquad
 Y=\sum_{r\in S}\omega_r I_r,\quad \omega_r=P/r,\quad
 g=\sum_{r\in S}\omega_r/r.
$$

Para $n$ grande, $S_0\subset S\subset\mathcal P_0$. El teorema de los números primos y suma parcial en estas bandas fijas dan, uniformemente en $u$,

$$
 s_0\sim\frac{\xi P}{uL},\qquad a\sim\frac{\log(1+\xi)}{uL},\qquad
 g\sim\frac{1-1/b}{uL},\qquad \sum_r\omega_r^2=Pg.                   \tag{14}
$$

En el primer paso aplico (13) a $X-(a/m_0)D_0$ y $Y-(g/m_0)D_0$. Los coeficientes están acotados, tienen suma recíproca nula y la norma uno es $O(n^{0{,}43})$. Las dos sumas de cuadrados ponderadas son $o(n/L^2)$, pues $2\cdot0{,}43<0{,}9$.

Para llegar a la raíz uso la observación del orquestador. Se aplica el argumento centrado de (13) a la banda completa **sin peso**, donde el resto de una clase es $\le1$ antes de normalizar. Para $D-(m/m_0)D_0$ se obtiene

$$
 \sum_\Omega (D-(m/m_0)D_0)^2\ll W_1+|\mathcal P|^2=o(n).
$$

Aquí $|\mathcal P|=O(\sqrt n/L)$, y en $v=0{,}43$ la diferencia es idénticamente nula. Multiplicando por $f_i\le C$ y usando $a,g=O(1/L)$, la desigualdad triangular en norma cuadrática da en los dos casos

$$
 \sum_\Omega f_iD^2=dnm^2+o(n),\qquad
 \sum_\Omega f_i\big[(X-(a/m)D)^2+(Y-(g/m)D)^2\big]=o(n/L^2).       \tag{15}
$$

No se ha aplicado el error ponderado $1/h$ simultáneamente a todos los pares hasta la raíz, que costaría demasiado.

Se puede retener $\Omega'\subseteq\Omega$ con $\sum_{\Omega'}f_iD^2=dnm^2+o(n)$, $D\ge L^3$, $d_S\le H$, $X=(1+o(1))aD/m$ e $Y=(1+o(1))gD/m$ uniformemente allí. En efecto, los $D<L^3$ cuestan $\le2L^3W_f$. Se descartan los desacuerdos relativos mayores que una tolerancia que tienda a cero suficientemente despacio en (15), usando $a,g\asymp1/L$. Después, $X\le d_S$ y (8) acotan la pérdida por $d_S>H$ en $O_{b,C,\xi}(L^2s^2)=o(n)$. En el resto $X,Y\to\infty$ uniformemente y $\sum_{\Omega'}f_iD\le (1+o(1))W_f$.

En cada sitio retenido, los dos primeros primos ordenados se toman entre los $X$ y el tercero entre los de $S$ con su peso $\omega_r$. Excluir los dos primeros de la tercera elección cuesta a lo sumo dos. Aplicando Cauchy a $\sum_{\Omega'} f_iD^2$,

$$
 \begin{split}
 2\sum_{e\subset S_0,\ |e|=2}\sum_{r\ {\rm marcado\ en}\ e}\omega_r f_{y(e,r)}
 &\ \ge\ \sum_{\Omega'} f_i X(X-1)(Y-2)\\
 &\ \ge\ (1-o(1))\frac{a^2g}{m^3}
        \frac{(\sum_{\Omega'} f_i D^2)^2}{\sum_{\Omega'} f_iD}\\
 &\ \ge\ (1-o(1))\frac{d^2m a^2g n^2}{W_f}.
 \end{split}                                                       \tag{16}
$$

El factor dos es el de los dos órdenes del par. La izquierda es a lo sumo $(\sqrt{8/3}+o(1))q_f s_0^2\sqrt{KPg}$ por (7), pues $q_f\ge d$ está separado de cero y $Pg\asymp_b s$. Usando $K\sim n/P^2$ y (14),

$$
 W_f\ \ge\ (1-o(1))\frac{d^2}{q_f}
 m\left(\frac{\log(1+\xi)}{\xi}\right)^2
 \sqrt{\frac{3(1-1/b)}{8u}}\frac{n^{3/2}}{P^{3/2}\sqrt L}.
$$

Se toma el límite inferior en $n$, luego $\xi\downarrow0$, al final $b\to\infty$. Esto prueba (12). Si se quiere evitar la mejora del lema 2, basta multiplicar el recuento [B-218, (8)](../incidencias_altas/informe.md) por $C$ en (16). Se obtiene (12) con $d^2/C$.

**Forma con un momento de orden $2/3$.** En (12) el factor $d^2/q_f$ se puede sustituir por

$$
 \left(\frac1n\sum_i f_i^{2/3}\right)^{3/2}.                        \tag{12a}
$$

Es al menos $d^2/q_f$ por Hölder aplicado a $f=(f^{2/3})^{3/4}(f^2)^{1/4}$. Para justificar el cambio mantengo $W_f$ como objetivo. Fijo $\zeta>0$ y pongo
$$
 b_i=\frac{f_i}{(f_i+\zeta)^{2/3}},\qquad
 l_i=\sqrt{f_i b_i}=\frac{f_i}{(f_i+\zeta)^{1/3}} .
$$
Ambos satisfacen (6) con una constante que puede depender de $\zeta$, por derivación en $[0,C]$. Bajo las mismas reducciones iniciales, sus medias están separadas de cero para $\zeta$ fijo, y $W_l\le \zeta^{-1/3}W_f$. Se aplica (13)–(15) con $l$ en vez de $f$ y se forma $\Omega'$ con ese peso. Se conserva $\sum_{\Omega'} l_i D^2=d_l n m^2+o(n)$, donde $d_l$ es la media de $l$. En (16) se cuentan las marcas con peso $b_i$ y se usa

$$
 \left(\sum_{\Omega'} l_iD^2\right)^2
 \le \left(\sum_{\Omega'} f_iD\right)\left(\sum_{\Omega'} b_iD^3\right),
 \qquad
 \sum_{\Omega'} f_iD\le (1+o(1))W_f .
$$

La última desigualdad solo usa $D\ge L^3$ en lo retenido. Por el lema 2 con $b_i$, el factor final es $d_l^2/q_b$. Cuando $\zeta\downarrow0$, $l_i$ y $b_i^2$ convergen uniformemente para $f_i\in[0,C]$ a $f_i^{2/3}$, por ejemplo separando $f_i\le\sqrt\zeta$ del resto. Su media límite está separada de cero si $d$ lo está. Tomar $\zeta\downarrow0$ después del límite inferior en $n$ da (12a). Si $d\to0$, (12a) tiende a cero por concavidad.

**Aplicación a todo peso suavizado de masa uno.** Si $v_i\ge0$, $\sum v_i=1$ y $n\|v\|_\infty\le C$ fijo, el promedio truncado del lema 1 con $h$ de (6) da $f_i=nw_i$ admisible, $d=\tau=1-o(1)$ y $q_f\le\sqrt C$. Luego $\sum w_i(D(i)-1)_+$ está acotada inferiormente por (12) dividido por $n$ con factor $1/\sqrt C$. También vale al normalizar $w$ por $\tau$ para esta cota inferior. El argumento de capacidad (5) sigue usando el peso sin normalizar.

## 5. Cuánto pueden concentrarse los pesos duales

### 5.1. Perfil explícito y constantes

Para (1) uso el teorema clásico de los números primos con resto
$\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)$, consecuencia del teorema con resto clásico de la Vallée Poussin. Da por suma parcial $S_n(c)=-\log c+O(L^{-2})$ en compactos de $(0,1)$, también para cortes variables. Para los dos usos de intervalos cortos en §§5.2 y 6 empleo [Guth y Maynard, arXiv:2405.20552v2, corolario 1.3, pp. 2–3](https://arxiv.org/pdf/2405.20552v2#page=2). Cotejé su enunciado para **todo** intervalo con $x^{17/30+\epsilon}\le y\le x^{0{,}99}$, $\epsilon>0$ fijo,

$$
 \pi(x+y)-\pi(x)=\frac{y}{\log x}
      +O_\epsilon(y\exp(-(\log x)^{1/4})).                          \tag{17}
$$

La forma asintótica basta. Si se prefieren extremos enteros se usa $\lfloor x+y\rfloor-\lfloor x\rfloor$ con la misma holgura en los exponentes.

La única cifra importada para el óptimo fraccionario es el certificado superior de [B-106, §§2–5](../perfil/informe.md), [alcance](../perfil/alcance.md), también usado en [B-213](../capacidad_fina/alcance.md). Se trata de un perfil continuo no negativo lineal por tramos $U$ de integral uno en $[0,1]$ y $M_U(t)$ la mayor suma de $U$ en una progresión de paso $t$ en ese intervalo. Su coste $\int_0^1(M_U(t)-1/t)\,dt$ es menor que $J$. En el barrido de B-106, un término de la progresión máxima puede ser nudo por linealidad a trozos. El certificado integra el máximo de las rectas hasta paso $1/1550$ y en §4 incluye la cola por la variación de pendiente y el valor en el borde. Repetí el barrido racional.

En particular, en nuestro corte exacto,

$$
 0\le L(F_n(c_*)-S_n(c_*))\le J+o(1).                              \tag{18}
$$

En efecto, se inserta en (2) el peso $U(i/n)/\sum U(j/n)$. El denominador vale $n+O(1)$ y las clases tienen numerador a lo sumo $M_U(p/n)$. El exceso $M_U(t)-1/t$ es acotado por la variación de la extensión por cero al comparar cada celda de longitud $t$ con su media. Es continuo salvo a lo sumo en recíprocos de enteros. En $[\rho,1]$ fijo se aplica el teorema de los números primos para la medida $(L/n)\sum_p\delta_{p/n}$. La parte $p<\rho n$ cuesta $O_U(\rho)$ en límite superior. Después se hace $\rho\downarrow0$. Esto da (18) sin pasar el peso óptimo discreto a un modelo continuo.

Las ecuaciones (3) y (18) dan
$-\log c_*\ge1-J/L+o(1/L)$. Tomando $u=\max(c_*,\alpha)$,

$$
 \alpha\le u\le\alpha+\frac{\alpha J+o(1)}{L},\qquad
 \frac{n^{(1-3u)/2}}{\sqrt L}
 \ge \big(\exp(-3\alpha J/2)-o(1)\big)a_n .                        \tag{19}
$$

También, para $\theta=30303/50000$, sumando $M_p(v)\ge B_n/n$ para los primos en $(\theta n,n]$ y usando (18),

$$
 B_n\le \frac{J+\log(1/\theta)}{1-\theta}+o(1)<R
             \qquad(n\text{ grande}).                              \tag{20}
$$

Aquí $L\sum_{\theta n<p\le n}1/p=\log(1/\theta)+o(1)$ y la cardinalidad es $(1-\theta+o(1))n/L$. En adelante $h$ es el de (6), $w$ el del lema 1 y $f=nw$. Por (20) satisface (6) con $C=R$, $d=\tau=1-O(n^{-0{,}1})$ y $q_f^2\le R\tau$. Esta última cota y (12) bastan para la versión de (1) con $1/\sqrt R$ en lugar de $Q^{3/2}$.

### 5.2. Refinamiento por diferencias entre dos conjuntos de nivel

Probaré que, para **todo** minimizador discreto suavizado como antes,

$$
 \liminf_{n\to\infty}\frac1n\sum_i f_i^{2/3}\ge Q,\qquad Q=0{,}937.  \tag{21}
$$

Aquí conviene normalizar $z=w/\tau$ pagando el cambio. Sean $U_i=nz_i$ y $M=\max_i U_i$, con $1\le M\le R+o(1)<2$ y $|U_{i+1}-U_i|\ll1/h$. Por (4), (18) y $M_p(v)\ge1/p$,

$$
 L\sum_{n/4<p\le n}(M_p(z)-1/p)
 \le \frac1\tau\left(J+o(1)+(1-\tau)L\sum_{n/4<p\le n}1/p\right)
 \le J+o(1).
$$

Para $1\le j<n$ sea $T_j$ el mayor de $M$ y las sumas $U_i+U_{i+j}$, $1\le i\le n-j$. Pongo $T_n=M$ y $G_j=(T_j-n/j)_+$. Se cumple $G_j=0$ para $j\le n/4$, y $G_p\le nM_p(z)-n/p$ para todo primo $p\le n$. Además $|T_{j+1}-T_j|\ll1/h$ para $j\le n-2$. Una pareja de paso $j$ puede aumentar el paso en uno moviendo uno de sus extremos sin salir de $I$, y una de paso $j+1$ puede reducirlo. Esta afirmación se aplica a la pareja que maximiza en cada dirección.

Por (17), con $\epsilon=1/10$, se tiene

$$
 \frac1n\sum_{j=1}^n G_j
   =\frac L n\sum_{n/4<p\le n}G_p+o(1)\le J+o(1).                   \tag{22}
$$

En efecto, en bloques de longitud $\lfloor n^{0{,}8}\rfloor$ dentro de $(n/4,n)$, la oscilación de $G_j$ es $O(n^{-0{,}1})$ y cada bloque completo tiene $(1+o(1))\lfloor n^{0{,}8}\rfloor/L$ primos uniformemente. Un bloque parcial y el extremo $n$ cuestan $O(L n^{-0{,}2})$ por la cuenta trivial y la acotación de $G_j$.

**Dos niveles.** Para $0\le x<1$ escribo $a(x)=n^{-1}|\{i:U_i>Mx\}|$. Para $r>0$ defino
$$
 e_n(r)=\frac1n|\{1\le j\le n:n/j\le r<T_j\}|.
$$
La media de $G_j$ es $\int_0^{2M} e_n(r)\,dr$. Para $1\le r<M$ hay al menos $n(1-1/r)$ pasos en ese recuento. Por (22),

$$
 \int_M^{2M}e_n(r)\,dr\le J-M+1+\log M+o(1).                      \tag{22a}
$$

Sean $0\le x,y<1$ con $1\le x+y<2$. Los dos conjuntos de nivel son no vacíos. Su conjunto de diferencias tiene tamaño al menos $n(a(x)+a(y))-1$, tomando las diferencias del menor del primero con todo el segundo y de todo el primero con el menor del segundo. Estas dos listas solo se solapan en la diferencia de los dos mínimos. Omitir el cero y tomar valores absolutos deja al menos $n(a(x)+a(y))/2-1$ pasos positivos. Cada uno cumple $T_j>M(x+y)$ y a lo sumo $n/(M(x+y))$ incumplen $n/j\le M(x+y)$. Por tanto

$$
 a(x)+a(y)\le\frac{2}{M(x+y)}+2 e_n(M(x+y))+\frac2n.              \tag{22b}
$$

**Suma de los niveles.** Tomo $\sigma=1/3$ y
$w_0(x)=\sigma^{-1/3}-(2/3)x^{-1/3}$ en $[\sigma,1]$. Es positiva y creciente. Para $0\le t\le1$,

$$
 t^{2/3}\ge \sigma^{-1/3}t-\int_\sigma^1 w_0(x)\mathbf1_{x<t}\,dx ,
$$

con igualdad desde $\sigma$. Sustituyendo $t=U_i/M$ y usando que $U_i$ tiene media uno, con $Q_n=n^{-1}\sum U_i^{2/3}$ resulta

$$
 M^{1/3}Q_n\ge \sigma^{-1/3}-M\int_\sigma^1 w_0(x)a(x)\,dx .
$$

Se parte el intervalo en dos mitades de longitud $\sigma$. Para $\sigma\le x<2\sigma$ sumo
$w_0(x)(a(x)+a(x+\sigma))$ y
$(w_0(x+\sigma)-w_0(x))a(x+\sigma)$.
Aplico (22b) a los niveles $x,x+\sigma$ y después al par de niveles iguales $x+\sigma,x+\sigma$. Sale

$$
 \begin{split}
 M^{1/3}Q_n&\ge C_0-\int_M^{2M}\Phi(r/M)e_n(r)\,dr-O(1/n),\\
 C_0&=\sigma^{-1/3}-\int_\sigma^{2\sigma}
 \left(\frac{2w_0(x)}{2x+\sigma}+
       \frac{w_0(x+\sigma)-w_0(x)}{2x+2\sigma}\right)dx .
 \end{split}                                                       \tag{22c}
$$

El coeficiente $\Phi(t)$ suma $w_0((t-\sigma)/2)$ para $1\le t\le5/3$ y
$\frac12(w_0(t/2)-w_0(t/2-\sigma))$ para $4/3\le t\le2$. Cada sumando se toma cero fuera de su intervalo. Son los dos cambios de variable $r=M(2x+\sigma)$ y $r=M(2x+2\sigma)$. En la parte común $\Phi$ es creciente. En efecto $w_0'(v)=(2/9)v^{-4/3}$ y $((t-\sigma)/(t-2\sigma))^{4/3}\le(3/2)^{4/3}<2$ allí. Así la derivada del primer sumando ya domina la parte negativa de la del segundo. Fuera del solapamiento, el primer sumando crece en su intervalo y el segundo decrece en el suyo. En consecuencia

$$
 0\le \Phi(t)\le w_0(2/3)+\tfrac12(w_0(5/6)-w_0(1/2))<3/4,\qquad
 C_0>1{,}114.
$$

Para la segunda comparación, el [control racional](verificar.py) usa 4.096 subintervalos iguales $[l,r]$. En el integrando se mayoran los numeradores por $2w_0(r)$ y $w_0(l+\sigma)-w_0(l)$ respectivamente por monotonía y concavidad. Se minoran los denominadores en $l$ y se usan encierros por cubos enteros para las raíces.

De (22a) y (22c) se deduce

$$
 M^{1/3}Q_n\ge 1{,}114-\tfrac34(J-M+1+\log M)-o(1).
$$

Para $1\le M\le2$ el miembro derecho sin el error supera $0{,}937 M^{1/3}$. En efecto, se sustituyen $\log M$ y $M^{1/3}$ por sus tangentes superiores en $M_0=1{,}474$. La diferencia favorable se vuelve afín y supera $0{,}0002$ en ambos extremos, como comprueba el control. Por último $f_i=\tau U_i$ y $\tau\to1$, lo que demuestra (21). Este refinamiento solo necesitó las mejores sumas de **dos** posiciones por paso y la norma máxima.

## 6. Demostración de la separación

Fijado $\kappa\ge0$, tomo $c=c_*-\kappa a_n$. Si $\kappa>0$, escribo
$x=n^c=p_*\exp(-\kappa L a_n)$, $y=p_*-x\sim\kappa L a_n p_*$. Entonces

$$
 \frac{\log y}{\log x}\longrightarrow
 \frac{\alpha-\delta}{\alpha}=\frac{e-1}{2}\in(0{,}85,0{,}87).
$$

Se aplica (17) con $\epsilon=1/10$. Como $p_*/h=o(1)$ y $x\sim p_*$, el último coste de (5) es

$$
 \sum_{x<p\le p_*}\left(\frac{\tau}{p}+\frac1h\right)
 =\left(\frac{\kappa}{\alpha}+o(1)\right)a_n.                       \tag{23}
$$

Para $\kappa=0$ vale con coste cero. Está contado el salto en $p_*$ cuando corresponde. Su coste individual y $1-\tau=O(n^{-0{,}1})$ son $o(a_n)$.

Considérese una sucesión de elecciones enteras. Para la primera cota de (1) basta tomar subsucesiones con $|G|=O(na_n)$, pues si el límite inferior del cociente es finito se puede tomar una subsucesión que converja a él. Entonces la suma **sin peso** de excesos de todas las clases es

$$
 \sum(D_{\rm tot}-1)_+
 =\sum D_{\rm tot}-n+|G|
 \le n(S_n(c)-1)+\pi(n)+|G|=o(n).
$$

Así se satisface la hipótesis del lema 3 hasta la raíz, para $P=n^u$, $u=\max(c_*,\alpha)$, pues $\alpha\le u\le0{,}37$ eventualmente y todos los primos de esa banda están disponibles. Con $f=nw$, (12) en su forma (12a), (19) y (21) dan

$$
 \sum w_i(D(i)-1)_+
   \ge (A Q^{3/2}-o(1))a_n .
$$

Sustituir en (5) y usar (20), (23) y $|G|\ge0$ prueba la cota de huecos, también para el mínimo. Para todo $0\le\kappa<\alpha A Q^{3/2}$ queda al menos un hueco en $c_*-\kappa a_n$ para todo $n$ suficientemente grande. Lo mismo vale en todo corte superior, ya que una elección con menos primos se puede completar arbitrariamente con los faltantes, sin crear nuevos huecos. Por la definición de supremo se deduce $\varepsilon_n\le c_*-\kappa a_n$. Al tomar $\kappa\uparrow\alpha A Q^{3/2}$ resulta (1).

## 7. Dos reservas con menos dependencias

### 7.1. La cuenta de los primos añadidos por criba elemental

Para un intervalo de $Y$ enteros consecutivos, $Y\to\infty$, todos mayores que $\sqrt Y$, su número $N$ de primos cumple

$$
 N\le (2+o(1))Y/\log Y .                                            \tag{24}
$$

Incluyo una prueba para evitar depender de (17) en esta variante. Sea $z=\lfloor\sqrt Y/\log Y\rfloor$. Para las fracciones reducidas $a/d\bmod1$ con $d\le z$, incluida $0/1$, considero la matriz con filas $(\exp(2\pi i j a/d))_j$, donde $j$ recorre el intervalo. En el producto de la matriz por su adjunta la diagonal vale $Y$ y una entrada fuera de la diagonal está acotada en módulo por el inverso de la distancia circular entre las dos fracciones, por suma geométrica. La separación es $\ge z^{-2}$. Ordenando los vecinos a cada lado hasta distancia $1/2$, el $k$-ésimo está a distancia al menos $kz^{-2}$. La suma absoluta de cada fila es $Y+O(z^2\log(2z))$ y acota la norma del producto, por ejemplo tomando una coordenada máxima de un autovector.

Escribo $S(t)=\sum_p\exp(2\pi i p t)$ con los $N$ primos del intervalo. Como son mayores que $z$, multiplicar por cada uno permuta las clases reducidas. La suma de $\exp(2\pi i a/d)$ en ellas es $\mu(d)$ por inclusión y exclusión. De aquí, por Cauchy para cada denominador y la cota matricial aplicada al indicador de los primos,

$$
 N^2\sum_{d\le z}\frac{\mu(d)^2}{\varphi(d)}
 \le \sum_{d\le z}\sum_{a\bmod d,\ (a,d)=1}|S(a/d)|^2
 \le (Y+O(z^2\log(2z)))N .
$$

La suma de la izquierda sin $N^2$ domina $\sum_{j\le z}1/j$, pues para $d$ libre de cuadrados la suma de $1/j$ sobre todos los enteros de radical $d$ es $\prod_{p\mid d}1/(p-1)=1/\varphi(d)$. Basta $\log z\sim(\log Y)/2$ para (24).

Con $Y=p_*-\lfloor n^c\rfloor$ en §6 y $\kappa>0$ fijo, la condición sobre el inicio es inmediata, $\log Y\sim(\alpha-\delta)L$. Así, sin (17) ni §5.2, se puede sustituir en la cota simbólica de huecos de (1) $Q^{3/2}$ por $1/\sqrt R$ y $\kappa/\alpha$ por $2\kappa/(\alpha-\delta)$, con separación en límite inferior

$$
 \frac{(\alpha-\delta)A}{2\sqrt R}>0{,}03510 .
$$

Esta reserva sigue usando B-106 y el lema 2. Incluso sin el ajuste de celdas, la aplicación directa de B-218 en (16) da aquí $(\alpha-\delta)A/(2R)>0$. Para prescindir también de B-106, en (18) basta $J=1$ por (2) y el teorema de los números primos. Entonces (20) con $\theta=1/2$ permite $R=4$ y la última cota simbólica sigue siendo positiva al recalcular $A$ con $J=1$.

### 7.2. Versión elemental sin determinantes ni perfiles certificados

Defino $b_n=n^{-\alpha/2}/\sqrt L$. Existen $\kappa_0,\eta_0>0$ tales que

$$
 h_n(c_*-\kappa_0 b_n)\ge\eta_0 n b_n,\qquad
 c_*-\varepsilon_n\ge\kappa_0 b_n
 \qquad(n\text{ suficientemente grande}).                          \tag{25}
$$

Solo se requieren (2)–(5), (8), (24) y los hechos elementales de primos que detallo ahora. Con $\vartheta(x)=\sum_{p\le x}\log p$, $\psi(x)=\sum_{p^k\le x}\log p$ para $k\ge1$, el producto de los primos de $(m,2m]$ divide $\binom{2m}{m}\le4^m$. Sumando en potencias de dos da $\vartheta(x)\ll x$. Por otra parte $\log\binom{2m}m\ge m\log4-\log(2m+1)$ y es a lo sumo $\psi(2m)$, porque la diferencia de partes enteras para cada $p^k$ es cero o uno. Los $k\ge2$ cuestan $O(\sqrt x\log x)$, luego $\vartheta(x)\asymp x$ y $\pi(x)\asymp x/\log x$ separando en $\sqrt x$. En particular existe $b>1$ fijo suficientemente grande con $\pi(bx)-\pi(x)\asymp x/\log x$.

En $\log(\lfloor x\rfloor!)=\sum_{p^k\le x}\lfloor x/p^k\rfloor\log p$ quitar los suelos cuesta $O(\psi(x))=O(x)$. Las potencias con $k\ge2$ también cuestan $O(x)$ por convergencia de $\sum_{j\ge2}(\log j)/(j(j-1))$. Comparando el factorial con la integral de $\log t$ se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por suma parcial entre $n^c$ y $n$ resulta $S_n(c)=-\log c+O(1/L)$ uniformemente en compactos de $(0,1)$, como se usó en §2.

En el lema 1 tomo ahora $h=\lfloor n^{0{,}8}\rfloor$. Se mantiene $B_n=O(1)$ y $1-\tau=O(n^{-0{,}2})=o(b_n)$. Sea $P=n^{\max(c_*,\alpha)}\asymp n^\alpha$ por §2, y sea $S=(P,bP]\cap\mathbb P$ con el $b$ recién elegido. Su tamaño es $s\asymp P/L$ y su masa recíproca $\asymp1/L$. Tomo además $\mathcal T=(n^{0{,}38},n^{0{,}39}]\cap\mathbb P$ de masa recíproca $\log(39/38)+o(1)$, disjunta de $S$ para $n$ grande, y escribo $D'$ para su grado. Por (4) para clases simples y para pares distintos,

$$
 \sum w_i d_S D'\gg1/L,\qquad \sum w_i(D')^2=O(1).
$$

Los errores son $O(n^{0{,}78}/h)=o(1/L)$ pues ambas bandas están por debajo de $n^{0{,}39}$. Se cumple $P^3>n$, de modo que (8) y Cauchy acotan la contribución al cruce de $d_S>2\sqrt s$ en $O(s/\sqrt n)=o(1/L)$. Donde $1\le d_S\le2\sqrt s$, todo $D'$ cuenta como exceso. Luego

$$
 \sum w_i(d_S+D'-1)_+\gg \frac1{L\sqrt s}\gg b_n .
$$

La constante es independiente de las clases y del descenso de corte. Para $c=c_*-\kappa b_n$, $\kappa>0$ fijo, (24) con $Y=p_*-\lfloor n^c\rfloor\sim\kappa p_* L b_n$ y $\log Y\sim(\alpha/2)L$ da un coste en (5) de a lo sumo $(4\kappa/\alpha+o(1))b_n$. Tomar $\kappa_0$ fijo suficientemente pequeño deja margen positivo. Por (5) y monotonía se deduce (25).

## 8. Comprobaciones y relevo

### 8.1. Dos ensayos con los saltos exactos

Para $n=6$ el peso $(2,3,4,4,3,2)/18$ es óptimo a ambos lados de $p_*=2$. En orden de residuos desde cero tomo $(2,2,5)/9$ en el primo 3 y $(0,1,0,1,1)/3$ en el primo 5. Dan grado mínimo $5/9$ y el dual da el mismo valor. Al añadir 2 con distribución uniforme se obtiene $19/18$, otra vez con igualdad dual. La diferencia es $1/2$. La comprobación de (5) recorre las 30 elecciones de residuos, con y sin el 2, en las seis longitudes de promedio.

Para $n=23$ los primos desde 3 hasta 23 no alcanzan suma recíproca uno. Sí admiten cobertura fraccionaria. Distribuyo $(3/10,7/20,7/20)$ sobre los residuos de 3 desde cero. Para el primo 23 pongo $36/460$ en los residuos de los siete múltiplos de 3 en $I$ y $13/460$ en los restantes. Los otros primos se reparten uniformemente. El grado en todo sitio es $74394429/74364290>1$. Al quitar 3, ni la suma de techos alcanza 23. Para la elección entera, el control empieza con la unión vacía y agrega todas las clases de cada primo. Solo omite una unión si aun sumando todos los techos restantes no alcanzaría la cardinalidad ensayada. Conserva una sola copia de cada unión. Verifica cada máximo y rechaza el entero siguiente.

| Primos admitidos | Máxima unión entera | Mínimo de huecos |
|---|---:|---:|
| $1<p\le23$ | 23 | 0 |
| $2<p\le23$ | 21 | 2 |
| $3<p\le23$ | 17 | 6 |

Por tanto $\varepsilon_{23}=\log2/\log23$ y $\varepsilon^*_{23}=\log3/\log23$. Este ejemplo comprueba la dirección del salto. Ninguna de las cotas asintóticas presupone tal separación en todos los tamaños pequeños.

### 8.2. Controles reproducibles

En Python 3.12.14 ejecuté desde la raíz de la copia estas órdenes para `NOMBRE` igual a `brecha_entera`, `incidencias_altas` y `perfil`.

```sh
python3 -B research/packets/NOMBRE/verificar.py
python3 -B research/packets/NOMBRE/verificar.py --self-test
python3 -B -O research/packets/NOMBRE/verificar.py
python3 -B -O research/packets/NOMBRE/verificar.py --self-test
```

Los seis positivos dieron código 0 y `CONTROL_OK`. Los seis alterados dieron código 10 y `VIOLATION:`, con las mismas salidas con o sin optimización. El control de B-218 recorrió 3.231 perfiles y 5.547 marcas. La alteración dio `valoración por pendiente 11 2 3 9`. El de B-106 recorrió 239.380 intervalos y certificó $J(w)<0{,}14923041$. La alteración dio `valor directo 0 199930 2`. Los decimales ilustrativos de ese programa se excluyen del argumento.

La [comprobación propia](verificar.py), SHA-256 `59cfa15c4f98b46691d5ece41b63fa7427238cb8f4f4ef542617035084c70dc0`, tardó 1,61 s y 1,54 s en los recorridos positivos medidos. Salidas de los dos modos, positiva y alterada respectivamente,

```text
CONTROL_OK pesos 5992 saltos 360 n23 ('74394429/74364290', '0/2/6') niveles (1004, 5856) filas (189, 1, 317, 1596, 1465, 23) criba [(28, 1960), (85, 20018), (199, 135760), (316, 367528)] brechas (1114117, '9520/100000', '8171/100000', '3510/100000')
VIOLATION: capacidad de clase 3 2 2 3 2
```

* Los 5.992 promedios usan todos los pesos no nulos en $\{0,1,2\}^n$ con $2\le n\le6$ y todas las longitudes $1\le h\le n$. Se cotejan sumas por traslaciones y por prefijos, clases hasta módulo $2n+2$, masa y borde. La mutación es la traslación cíclica de §2. La masa de clase en numerador pasa de la cota 2 al valor 3.
* Hay 1.004 perfiles y 5.856 elecciones de dos niveles en el control de las diferencias, incluidos ceros y máximos múltiples. Se comprueba la integral por capas con puntos de corte racionales y la desigualdad de Cauchy de (12a) con una familia de pesos enteros.
* En $n=9000$, $P=29$, $h=3620$, se usan catorce elecciones para los primos de $(29,89]$, con $S$ hasta 59 y $S_0$ hasta 53. Se contrasta el recuento directo por sitio con el de filas, incluida la exclusión de los dos primeros primos en la tercera elección. Se verifican (8), las desigualdades centradas con el resto de clase del promedio, la sustitución del peso por índice y Cauchy en las celdas. Resultan 189 marcas, un sitio por encima de $H$ y suma 317 de las energías sin normalizar de las celdas. Las celdas del ensayo tienen anchura $P^2$ para disponer de bases pequeñas. Se comparan 1.596 determinantes en las bases original, trasladada y binomial, 1.465 no nulos, con 23 factores primos exigidos por los grupos de pendiente. Esto contrasta las identidades de la prueba, sin exigir en el ejemplo los umbrales de tamaños asintóticos.
* Las cuatro parejas de la criba son cardinal y suma de cuadrados sobre frecuencias reducidas, calculada por inclusión y exclusión sobre las diferencias. Se contrastan las dos cotas matriciales y la comparación con la suma armónica.
* El primer número tras `brechas` da $C_0\ge1{,}114117$ por el procedimiento de §5.2. Las raíces cúbicas se encierran entre racionales consecutivos de paso $10^{-10}$. Se redondea el integrando superior al alza a paso $10^{-12}$. Para $\log x$ en $[1,2]$ se usan 20 términos de $2\operatorname{atanh}((x-1)/(x+1))$ y la cola geométrica. Para $e$ se suma hasta $1/20!$ y se acota la cola por $22/(21\cdot21!)$. En $A^2$ se minora $\exp(-3\alpha J)$ por el truncamiento alternado de grado 17 en el extremo desfavorable. Las comparaciones de brechas y huecos se hacen al cuadrado con cantidades positivas.

También ejecuté

```sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/brecha_entera --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
git diff --check
git diff --no-index --check /dev/null research/packets/brecha_entera/informe.md
git diff --no-index --check /dev/null research/packets/brecha_entera/verificar.py
```

La compuerta estática pasó con cero errores y avisos, sin evaluar recibo ni manifiesto de constantes. El control local dio 2.184 archivos y `Control local OK`. El control de blancos pasó, incluidos los dos ficheros nuevos comparados con el vacío, con código 1 propio de la diferencia y sin diagnósticos.

### 8.3. Fuentes, límites y primer paso siguiente

Autoría de `brecha_entera` para la ficha B-228, rama local `r20/brecha_entera`. Base `324bddf5b75dc939181143e22213102005d0a04e`, copia `6bba1c0fece5fdf36f6f8093c96d4c1c8b3a6dfd`, versiones 64/9/103. El paso sin peso a la raíz en §4 procede del orquestador. Las comparaciones con §7 de B-218 corresponden a su versión exacta revisada en esta ronda. En el cotejo con `main` local `006906d82f3f134e50573d6918a661fc3ec13985`, versiones 68/9/106, no cambiaron la ficha ni sus seis fuentes ni las entradas adicionales de la tabla. El cambio de estado incluye la aceptación de B-218. No hay servidor Git configurado.

| Fuente leída | SHA-256 |
|---|---|
| `concentracion/ronda5/capacidad_geometrica.md` | `d52607dbbde2920162a1e951c3285c85f56e03eb25381d1ad4d03b23e7dd6861` |
| `concentracion/ronda6/momentobanda.md` | `82723ef8b0938c1e9426e892e8b19b31ea0f5aad88f8bd6c4ccc077940d69ac0` |
| `concentracion/ronda6/crucesOptimo.md` | `7682bf58720f7b4407b5abee18fe82329bc85227e0141ea97e0f163f8047e0ab` |
| `research/packets/incidencias_altas/informe.md` | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| `research/packets/capacidad_fina/alcance.md` | `d773f7855556f4ce053651cbfbfda943694c85c3d39619cca3185d61044a50ff` |
| `research/packets/capacidad_fina/informe.md` | `ec4e3906bfddf4dd6fddddfc31d9f8d4ab00f58a95d0ce8c891ab1becfd691bc` |
| `research/packets/incidencias_altas/verificar.py` | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` |
| `research/packets/perfil/alcance.md` | `5b910866927c7f9abb0c10b1349fa3c0c2173843aff4c1d6d0238642e5674af2` |
| `research/packets/perfil/informe.md` | `96d95b2be87923e95e72d2526984f12881b9174a18a6bca80abc20c9cca26421` |
| `research/packets/perfil/verificar.py` | `9336a9702470f23c9cf41b84e53b0b4b9026b874e1a4ab2c5f5d4539e28c8878` |

Las notas de ronda 6 y el desarrollo de segundo orden de B-213 son antecedentes. En la prueba se usan el determinante de B-218 y el certificado superior de B-106 con los alcances indicados. Las consultas de los artículos externos se limitaron a los enunciados y pasos citados. No rehice las pruebas de los teoremas de primos. Los ensayos finitos no acreditan el paso asintótico. No hay cambios ni comprobación en Lean en esta entrega.

La separación se refiere a los dos supremos del mismo tamaño. No da una mejora estricta en el límite $1/e$ ni una tasa efectiva para el umbral inicial. El primer paso pendiente es la revisión independiente de (10), el límite por celdas en (11), el cambio de pesos (12a) y la integración de (22b). Para mejorar la potencia, un ensayo posterior concreto sería imponer en las coincidencias de dos filas en sitios distintos de [B-218, (16a)](../incidencias_altas/informe.md) la misma celda de producto que en §3 y buscar ahorro respecto a la estimación de (11). La reducción de altura en (10) por sí sola se consume al reducir el número de filas y deja esa cuestión abierta.
