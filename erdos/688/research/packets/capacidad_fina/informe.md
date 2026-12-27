# B-213 · Una corrección de orden $1/\log^2 n$ y una barrera para los pesos de posición

Orquestador, 26 de diciembre de 2026. Base `be8ef6be2f79e328416706142b5d128d15a812eb`, copia `59e0664344c3d129240586ed8e3007f991145342`, versiones 49/7/81. Prueba escrita de autor. Uso la definición de capacidad de la [ronda 5](../../../concentracion/ronda5/capacidad_geometrica.md), la [cota dual B-106](../perfil/alcance.md) y el [reparto B-107](../fraccional/alcance.md).

**Ensayo y posible fallo.** El segundo término de la densidad de primos depende de la longitud del paso. Integrarlo contra un peso casi óptimo fijo da una desigualdad en una dirección. Lo que hay que justificar es que al permitir que el peso cambie con $n$ la optimización tiene una derivada a la derecha, y que la discretización no la altera. No presupongo que el peso óptimo sea único, continuo o lineal por tramos.

## 1. Resultado

En $I=\{1,\ldots,n\}$ tomo los primos $n^c<p\le n$. Una asignación fraccionaria elige para cada primo una distribución $\mu_p$ sobre las clases módulo $p$. Escribo
$$
 d_i=\sum_p\mu_p(i\bmod p),\qquad
 F_n(c)=\max_{\mu}\min_{i\in I}d_i,\qquad L=\log n.
$$
El supremo de cortes admisibles con $d_i\ge1$ para todo $i$ es $\varepsilon_n^*$. El verdadero supremo $\varepsilon_n$ exige una sola clase por primo. Todos los logaritmos son naturales. Para dos constantes absolutas $C,K$ definidas en (3) se tiene, uniformemente en todo compacto de $0<c<1$,
$$
 F_n(c)=-\log c+\frac{C}{L}+\frac{K}{L^2}+o(L^{-2}).                  \tag{1}
$$
La constante $C$ es la misma que en la ronda 5. La novedad aquí es identificar el siguiente coeficiente por un mínimo sobre **todos** los perfiles óptimos de primer orden, y controlar el coste de discretización a una precisión mayor que cualquier potencia fija de $1/L$. En particular,
$$
 \boxed{\quad\varepsilon_n\le \varepsilon_n^*
  =\frac1e+\frac C{eL}+\frac{K+C^2/2}{eL^2}+o(L^{-2}).\quad}           \tag{2}
$$
Hay además una desigualdad para los huecos y las repeticiones en la escala $n/L^2$, véase (12). Esta precisión describe cuánto puede lograr la relajación. **No se obtiene una igualdad para $\varepsilon_n$**. El límite superior de primer orden para la elección entera sigue siendo $1/e$.

## 2. Pesos de posición y minimizadores

Para $w\in L^\infty[0,1]$ no negativo de integral uno, extendido por cero, fijo $0<t\le1$ y pongo
$$
 M_w(t)=\mathop{\rm ess\,sup}_{0\le x<t}\sum_{j\in\mathbb Z}w(x+jt),
 \qquad D_w(t)=M_w(t)-1/t,\qquad \ell(t)=\log(1/t).
$$
El periodo tiene integral uno, de modo que $D_w\ge0$. Para pesos continuos en $[0,1]$ el supremo esencial coincide con el máximo de la ronda 5 salvo, a lo sumo, en los recíprocos de enteros. En efecto, una progresión que toca solo un extremo se aproxima desde el interior, y si toca ambos el paso es un recíproco. Para pesos continuos en la recta soportados en $[0,1]$ la igualdad vale en todo paso.

Escribo $J_j(w)=\int_0^1\ell(t)^j D_w(t)\,dt$ con $j\ge0$ entero, usando $1$ como factor para $j=0$. Defino
$$
 C=\min_w J_0(w),\qquad
 K=\min\{J_1(w):J_0(w)=C\}.                                           \tag{3}
$$
La topología será la débil estrella con predual $L^1[0,1]$. Para un paso fijo $M_w(t)$ es un supremo de formas lineales continuas en esa topología. En efecto, basta promediar el periodo sobre los subintervalos con extremos racionales en la variable $x/t\in[0,1]$. Se obtiene el supremo esencial por diferenciación de Lebesgue. Cada forma integra $w$ contra un indicador periódico acotado y depende mediblemente de $t$. Esto prueba la medibilidad en $t$ y la semicontinuidad inferior en $w$ para el paso fijo. Por Fatou la integral contra cualquier factor medible no negativo es secuencialmente semicontinua inferior.

Sea $B=\|w\|_\infty$. Entonces $M_w(t)\ge B$, por lo que
$$
 J_0(w)\ge\int_{1/2}^1 (B-1/t)\,dt=B/2-\log 2,\qquad
 J_0(w)\ge B-1-\log B.                                                 \tag{4}
$$
En la segunda desigualdad se integra desde $1/B$ y se usa $B\ge1$. El peso constante da $D\le1$ casi en todas partes. Las bolas de $L^\infty$ son compactas y metrizables en la topología indicada por Banach-Alaoglu y separabilidad del predual, y los requisitos de signo y masa son cerrados. Por tanto el mínimo que define $C$ se alcanza. Más abajo veremos que todo minimizador tiene momentos $J_j$ finitos, lo que da igualmente la existencia y finitud de $K$.

## 3. Regularización, recorte y momentos

Para $0<h<1/2$ y $r=1-h$ pongo
$$
 w_h(x)=\frac1h\int_0^h r^{-1}w((x-y)/r)\,dy .
$$
Se conserva la masa, el soporte queda en $[0,1]$, la función extendida es continua con constante de Lipschitz $\le2B/(rh)$ y norma suprema $\le B/r$. Tenemos
$$
 \begin{split}
 D_{w_h}(rt)&\le r^{-1}D_w(t) \quad (0<t\le1),\\
 D_{w_h}(u)&\le1/h \quad (u>0),\\
 M_{w_h}(u)&\le B/r\quad (r<u\le1).
 \end{split}                                                          \tag{5}
$$
En la segunda línea se extiende la definición a pasos mayores que uno. Para la primera se periodiza la convolución y se mueve la media a la función inicial. Hay cota por el supremo esencial porque la traslación se integra con respecto a longitud. Para la segunda, se periodiza en cambio el núcleo $1_{[0,h]}/h$. Su supremo esencial es $\lceil h/u\rceil/h$. En la tercera, cada copia trasladada del perfil dilatado tiene soporte de longitud $r$ y por tanto solo entra un término en su suma de paso $u$.

Sea $a(t)$ un factor tal que $1\le a\le2$ y $|a(t)-a(u)|\le4|\log(t/u)|$. Denoto $J_a^\circ(w)=\int_0^1 a D_w$, $V_a$ su mínimo y $V_{a,\delta}$ el mínimo reteniendo solo $t\ge\delta$, donde $0<\delta<1/4$. Ambos mínimos se alcanzan por el argumento del §2 y sus minimizadores tienen $B\le 6$ por comparación con el peso constante, incluso con recorte. Para todo $w$ con $B\le6$, (5) en los tres intervalos $(0,r\delta)$, $[r\delta,r]$ y $(r,1]$ da
$$
 J_a^\circ(w_h)\le \frac{2\delta}h+
   (1+4|\log r|)\int_\delta^1 a(t)D_w(t)\,dt+2Bh/r.
$$
Tomando $h=\sqrt\delta$ en un óptimo truncado y usando $\int_\delta^1aD_w\le2$ resulta
$$
 0\le V_a - V_{a,\delta}\le 42\sqrt\delta,\qquad
 \int_0^\delta D_{w_*}(t)\,dt\le42\sqrt\delta                           \tag{6}
$$
para todo minimizador $w_*$ de $J_a^\circ$. Aquí $|\log r|\le2h$, $1/r\le2$, y la segunda desigualdad usa que quitar la cola de $w_*$ deja un coste al menos $V_{a,\delta}$. Las mismas estimaciones con $h\downarrow0$ y $\delta=h^2$ muestran que se puede restringir el ínfimo a pesos continuos en la recta. Para $a=1$ recuperamos exactamente $C$ de la ronda 5, que era el límite de los ínfimos truncados sobre pesos continuos. En efecto, el ínfimo continuo sin truncar es $C$ y los truncados continuos están entre $V_{1,\delta}$ y $C$.

Aplicando Tonelli con $z=\ell(t)$ se obtiene para todo $j\ge1$
$$
 J_j(w_*)=j\int_0^\infty z^{j-1}\int_0^{e^{-z}} D_{w_*}(t)\,dt\,dz
 \le42\cdot 2^j j!.
$$
En los primeros valores de $z$ usamos $J_0\le2$ si $e^{-z}\ge1/4$. En particular (3) está bien definido.

## 4. La perturbación por la densidad de primos

Para $0\le\tau\le1$, definimos
$$
 a_\tau(t)=\frac1{1-\min(\tau\ell(t),1/2)},\qquad V(\tau)=V_{a_\tau}.
$$
Estos factores satisfacen las dos condiciones del §3. La saturación en 2 solo evita un problema de definición en pasos extremadamente pequeños. Si $z\ge0$, entonces
$$
 \left|(1-\min(z,1/2))^{-1}-1-z\right|\le 2z^2.
$$
La cota de $J_2$ es uniforme tanto en los óptimos de $C$ como en los de $V(\tau)$. Evaluando en un minimizador de $K$ y en cualquier minimizador $w_\tau$ de $V(\tau)$ se obtiene
$$
 C+\tau J_1(w_\tau)-O(\tau^2)\le V(\tau)\le C+\tau K+O(\tau^2).
$$
Como $C\le J_0(w_\tau)\le V(\tau)$, todo límite débil estrella de una subsucesión con $\tau\downarrow0$ pertenece a los minimizadores de $C$. La semicontinuidad de $J_1$ y la compacidad dan $\liminf_{\tau\downarrow0}J_1(w_\tau)\ge K$. En consecuencia
$$
 V(\tau)=C+\tau K+o(\tau),\qquad J_1(w_\tau)\longrightarrow K.           \tag{7}
$$
Esto selecciona precisamente el menor momento entre los perfiles óptimos de $C$. No se deduce de aquí que el resto de la expansión de $V$ sea $O(\tau^2)$.

## 5. Comparación cuantitativa con todas las asignaciones discretas

Probaré que existe $b>0$ con
$$
 F_n(c)=\sum_{n^c<p\le n}\frac1p+\frac{V(1/L)}L
               +O(\exp(-b\sqrt L)).                                    \tag{8}
$$
La estimación es uniforme para $c$ en cualquier compacto fijo de $(0,1)$, también si se escoge $c$ después de conocer $n$. El dato externo es el teorema clásico de los números primos con el término de error clásico de la Vallée Poussin, $\pi(x)=\mathrm{Li}(x)+O(x\exp(-b_0\sqrt{\log x}))$, $b_0>0$. No se usa un teorema de los primos en intervalos cortos.

### 5.1. El paso a través de la malla

Por minimax finito aplicado a las distribuciones sobre posiciones frente a la envolvente convexa de perfiles, para $v_i\ge0$, $\sum_i v_i=1$,
$$
 F_n(c)=\min_v\sum_{n^c<p\le n}\max_{z\bmod p}
                    \sum_{i\equiv z\bmod p}v_i .
$$
En el máximo contra $v$ las elecciones se separan por primo y son lineales en la distribución de cada primo. Definamos $q_v(x)=nv_i$ en la celda $((i-1)/n,i/n]$ y cero fuera. Con la convención esencial del §2,
$$
 M_{q_v}(p/n)=n\max_{z\bmod p}\sum_{i\equiv z\bmod p}v_i .
$$
Todas las posiciones de una clase tienen la misma coordenada relativa dentro de la celda, y cada clase aparece en una fase de longitud positiva. Por tanto
$$
 L\left(F_n(c)-\sum_p1/p\right)
     =\min_v\frac Ln\sum_p D_{q_v}(p/n),                               \tag{9}
$$
con los primos del corte. La expresión a la derecha para $v_i=1/n$ es a lo sumo $L\pi(n)/n\le2$. Si su valor es $\le3$, en los primos $n/2<p\le n$ cada sumando es al menos $B-2$ con $B=\|q_v\|_\infty$. Todos esos primos pertenecen al corte eventualmente. Su número es $(1/2+o(1))n/L$, así que $B\le10$ para $n$ grande, uniformemente en todo ese subnivel.

Sea $\delta=\exp(-b_1\sqrt L)$, $h=\sqrt\delta$, $r=1-h$. Tomaremos $b_1>0$ suficientemente pequeño. En particular $\delta n>n^c$ y $\delta>n^{-1/2}$ eventualmente. Para cualquier peso $w$ de norma suprema a lo sumo 10, $W=w_h$ de (5), y $\lambda=1$ o $r$, se tiene
$$
 \frac Ln\sum_{\delta n<p\le n}\lambda D_W(\lambda p/n)
  =\int_\delta^1 a_{1/L}(t)\lambda D_W(\lambda t)\,dt
           +O(\exp(-b_2\sqrt L))                                       \tag{10}
$$
con $b_2>0$. Para comprobar la uniformidad, se escriben los términos a maximizar como $\sum_{j=0}^{\lceil2/\delta\rceil}W((j+s)\lambda t)$, $s\in[0,1]$. El resto es cero. El máximo conserva la cota $O(1/\delta)$ y la constante de Lipschitz $O(1/(h\delta^2))$, que también valen tras restar $1/(\lambda t)$. El TNP controla el error de las distribuciones acumuladas tras multiplicar por $L/n$ en $O(L\exp(-b_0\sqrt{L/2}))$, pues $\log(n\delta)>L/2$. Integración por partes multiplica ese error como mucho por $O(1/(h\delta^2))$. Basta, por ejemplo, $0<b_1<b_0/10$. La densidad principal es $L/\log(nt)=a_{1/L}(t)$ en el intervalo indicado.

En (10) con $\lambda=r$ el cambio de variable $u=rt$ da
$$
 \int_{r\delta}^r a_{1/L}(u/r)D_W(u)\,du
       =J^\circ_{a_{1/L}}(W)+O(h\log(1/\delta)+\delta/h+h).
$$
En efecto, la zona inferior cuesta $\le2\delta/h$ y la superior $\le2Bh/r$ por (5). En la zona intermedia la variación del factor es $\le4|\log r|$ y se integra $D_W(u)\ll1/u$. Todos estos errores son exponencialmente pequeños en $\sqrt L$ después de reducir el exponente.

### 5.2. Dos sentidos

**Minoración.** En (9) tomo $v$ óptimo. Descarto los términos no negativos para $p\le\delta n$. Para los demás, (5) da $D_{q_v}(p/n)\ge rD_W(rp/n)$ con $W=(q_v)_h$. Por (10) y el cambio de variable, el mínimo en (9) es al menos $V(1/L)-O(\exp(-b_3\sqrt L))$ para algún $b_3>0$. Este paso se aplica a todos los pesos del subnivel anterior. No exige control de su variación, ni valores discretos aproximando de antemano un peso continuo.

**Mayoración.** Sea $w$ óptimo para $V(1/L)$ y $W=w_h$. Tomo los pesos discretos $v_i=W(i/n)/(nA_n)$ con $A_n=\sum_i W(i/n)/n=1+O(1/(nh))$, por la cota de Lipschitz. El máximo sobre cada clase de los valores $W(i/n)$ sumados es $\le M_W(p/n)$. De (5), el TNP, $\sum_p1/p=O(1)$ en el rango y (10) con $\lambda=1$ obtenemos
$$
 \frac Ln\sum_p D_W(p/n)
 \le J^\circ_{a_{1/L}}(W)+O(\delta/h+\exp(-b_2\sqrt L))
 \le V(1/L)+O(h+\delta/h+\exp(-b_2\sqrt L)).
$$
Para los pasos pequeños se usó $L\pi(\delta n)/(nh)=O(\delta/h)$ y en la última cota el §3. La normalización por $A_n$ añade a (9) un error $O(L/(nh))$. Esto concluye (8).

### 5.3. Extremos, supremo y perfiles casi óptimos

La suma parcial del mismo TNP da $\sum_{n^c<p\le n}1/p=-\log c+O(\exp(-b_4\sqrt L))$, uniformemente en el compacto para algún $b_4>0$. Usando (7) en (8) se obtiene (1). Por monotonía, al tomar cortes
$$
 c_\pm=\exp(-1+V(1/L)/L\pm\exp(-b_5\sqrt L))
$$
con $0<b_5<\min(b,b_4)$, el inferior es fraccionariamente factible y el superior no lo es para $n$ grande. Basta usar el compacto $[1/4,1/2]$. Esto da
$$
 \log\varepsilon_n^*=-1+V(1/L)/L+O(\exp(-b_5\sqrt L)).                  \tag{11}
$$
Se deduce (2) por Taylor. No se usa un máximo en el corte, que puede perder un primo al tocar una potencia exacta.

También hay una conclusión de estabilidad. Si los pesos $v^{(n)}$ alcanzan el objetivo de minimax con error $o(1/L^2)$, todo límite débil estrella de $q_{v^{(n)}}$ pertenece a $\{w:J_0(w)=C,\ J_1(w)=K\}$. En efecto, el subnivel da norma acotada. Los suavizados $W_n$ tienen los mismos límites, pues la compresión y el traslado de tamaño $\le h$ alteran las integrales contra funciones continuas en $o(1)$ y se concluye por densidad en $L^1$. Por la minoración,
$$
 C\le J_0(W_n)\le J^\circ_{a_{1/L}}(W_n)\le C+K/L+o(1/L).
$$
Por semicontinuidad, todo límite tiene $J_0=C$. Para cada $T>0$ fijo y $L>2T$, $a_{1/L}(t)\ge1+\min(\ell(t),T)/L$ incluso en la zona saturada. Restar $J_0(W_n)\ge C$, multiplicar por $L$ y aplicar de nuevo semicontinuidad da $\int\min(\ell,T)D_w\le K$ en el límite. Por convergencia monótona y la definición de $K$ queda la igualdad.

## 6. Pérdidas y huecos en la escala más pequeña

Para $\zeta$ acotado y $c=\exp(-1+C/L+\zeta/L^2)$, sea $w$ **cualquier** minimizador de (3) con $J_1(w)=K$, y $W=w_h$ con el mismo $h$ del §5. Dada cualquier distribución de clases, introduzco
$$
 R_i=(d_i-1)_+,\quad H_i=(1-d_i)_+,\qquad
 A_p=M_W(p/n)-\sum_{i=1}^n W(i/n)\mu_p(i\bmod p)\ \ge0 .
$$
La mayoración del §5.2, aplicada al peso $w$ en lugar de un óptimo de $V(1/L)$, da
$$
 \frac{L^2}n\left(\sum_i W(i/n)(R_i-H_i)+\sum_p A_p\right)
      \le K-\zeta+o(1).                                                 \tag{12}
$$
En efecto $J^\circ_{a_{1/L}}(w)=C+K/L+O(1/L^2)$ y el paréntesis es $\sum_p M_W(p/n)-nA_n$. La estimación es uniforme por las cotas comunes de norma y momentos. Por (4) y $C<0{,}14923041$ de B-106 se cumple $B<5/3$, ya que $2/3-\log(5/3)>0{,}14923041$. Por (5) se tiene $\|W\|_\infty\le 5/3+o(1)$. Luego
$$
 \sum_i H_i\ge\left(\tfrac35(\zeta-K)_+-o(1)\right)n/L^2 .
$$
Para una elección entera son huecos reales. Si hay cobertura con $\zeta=K+o(1)$, ambas sumas no negativas de (12) tienen que ser $o(n/L^2)$. No se puede omitir el peso sobre las repeticiones sin controlar dónde se sitúan.

## 7. Dos certificados para el momento logarítmico

Los extremos previos verificados en [B-107](../fraccional/alcance.md) y [B-106](../perfil/alcance.md) son
$$
 C_- =0{,}148821703710<C<C_+=0{,}14923041.
$$
B-107 da la cota inferior ya en el intervalo de pasos $[\delta_0,1]$, $\delta_0=1/1920$. Sean $w$ un óptimo de $J_0$ y $F(\delta)=\int_0^\delta D_w(t)\,dt$. Para $\delta\le\delta_0$ tenemos
$$
 F(\delta)\le\min\left(g,\frac83\sqrt\delta\right),\qquad g=C_+-C_- .   \tag{13}
$$
La primera cota sale de B-107, con la justificación para pesos medibles del §7.2. Para la segunda repetimos (5) con $h/r=\sqrt\delta$. Se obtiene $C\le J_0(w_h)\le r\delta/h+C-F(\delta)+Bh/r$, y basta $B<5/3$.

### 7.1. El signo de las perturbaciones

Se emplean dos funciones constantes por celdas $b_+,b_-$ en $[\delta_0,1]$, ambas no negativas. En casi todo ese intervalo verificamos
$$
 b_+(t)\le 1+\ell(t)/11,\qquad
 b_-(t)\le 1-\ell(t)/14.
$$
En cada caso certificamos que para cualquier peso $w$ normalizado
$$
 \int_{\delta_0}^1 b_\pm(t)D_w(t)\,dt\ \ge\ m_\pm .                     \tag{14}
$$
Entonces
$$
 11(m_+-C_+)\ \le K\le\
 14(C_+-m_-)+g(2+2\log((8/3)/g)-14).                                  \tag{15}
$$
Para la cota inferior se integra contra un minimizador en (3) y se omiten los pasos pequeños, de coste no negativo. Para la superior, en el integral de $(1-\ell/14)D_w$ el tramo entre $e^{-14}$ y $\delta_0$ también es no negativo. La parte negativa, tras multiplicar por 14 y cambiar de signo, está acotada por
$$
 \int_{14}^{\infty}F(e^{-z})\,dz
 \le\int_{14}^{\infty}\min(g,(8/3)e^{-z/2})\,dz
 =g(2+2\log((8/3)/g)-14).
$$
El punto de cambio es mayor que 14. Es importante conservar esta parte de la cola.

### 7.2. Comprobación por recorridos

Las dos tablas, [aumento](aumento.json.xz) y [descenso](descenso.json.xz), usan $N=3840$, $W_0=10^{14}$, $S=10^{26}$, celdas temporales $[i/N,(i+1)/N)$ para $2\le i<N$ y las $N$ celdas espaciales del mismo ancho. En cada fichero se codifican $N$, el primer índice 2, la lista de recorridos, una reserva para medidas de un punto, los presupuestos $B_i$ y los importes $U_i$ para fases uniformes, completados por cero hasta el final. El factor $b$ en la celda es $B_i/W_0$. El procedimiento añade a los [recorridos de B-107](../fraccional/informe.md) la opción de traslaciones uniformes independientes en cada celda. La masa temporal empleada para esa opción tiene densidad $U_i/W_0$. Al integrar en toda la celda se deposita en cada punto una densidad constante
$$
 \frac{U_i}{W_0}\log((i+1)/i).
$$
Esto se cancela exactamente con la parte correspondiente de la integral de $b(t)/t$.

Cada recorrido $(k,d,a,b',z)$ toma una densidad temporal $z/W_0$ en $[k/N,(k+d)/N]$. Escribo $t=(k+ds)/N$, $0\le s\le1$. Se elige la progresión con posiciones
$$
 (a+jk+(b'+jd)s)/N,\qquad j\ge0,\quad\text{mientras estén en }[0,1],
$$
o con probabilidad $1/2$ la reflejada respecto a $1/2$. Los requisitos $0\le a\le k$, $0\le a+b'\le k+d$ dejan el primer punto entre 0 y $t$, y los pasos son positivos. Si $x=a+jk\ge N$, entonces $j\ge1$ y $x+b'+jd\ge j(k+d)$, que **por sí solo** podría ser menor que $N$. El control de los recorridos solo acredita los términos con $x<N$, aunque otro término entre después. Es legítimo truncar una progresión no negativa. Para cada término contabilizado se exige $v=b'+jd\ne0$, se toma $y=\min(N,x+v)$ y se comprueba $0\le y\le N$. Por el cambio de variable, la densidad depositada en cada celda de índice entre $\min(x,y)$ inclusive y $\max(x,y)$ exclusive es
$$
 \frac{zd}{2W_0|v|}.
$$
Se suma otro tanto en las celdas reflejadas, incluso si se solapan. El programa redondea cada depósito hacia abajo a múltiplos de $1/S$. La reserva $s_i$ para $0\le i<N/2$ exige $\sum s_i$ no mayor que el saldo de los presupuestos después de las fases uniformes y los recorridos. Esa cantidad de masa dividida por $NW_0$ se extrae de los saldos temporales y deposita un punto uniforme en la pareja de celdas $i,N-1-i$, dando densidad $s_i/(2W_0)$ en cada una. Se puede ignorar cualquier sobrante por no negatividad de $M_w$.

Todo el razonamiento es válido para pesos medibles. Casi todos los puntos espaciales son puntos de Lebesgue de $w$ extendida por cero. Como los recorridos contabilizados tienen pendientes no nulas, para casi todo paso se evalúan solo en esos puntos. También ocurre con las fases uniformes y con los depósitos simples, por su distribución espacial absolutamente continua. Una suma de valores de $w$ en puntos de Lebesgue de una progresión finita está acotada por $M_w(t)$, pues se promedian traslaciones arbitrariamente pequeñas de ese conjunto, contenidas en redes completas en la recta. Esto justifica igualmente el uso del certificado B-107 en (13), que solo necesita los términos que cuenta su programa.

Por tanto si $B_*$ es el mínimo de la densidad certificada de recorridos y reserva, la masa uno de $w$ da en (14) el valor
$$
 m=B_*-\sum_{i=2}^{N-1}\frac{B_i-U_i}{W_0}\log((i+1)/i),
$$
o cualquier minorante. El [verificador](verificar.py) usa racionales, con logaritmos encajados mediante $2\operatorname{atanh}((v-1)/(v+1))$ para $v\in[1,2]$ tras separar potencias de dos. Las 24 fracciones positivas iniciales se redondean hacia abajo en escala $10^{20}$. La cola en esa escala es menor que uno y se añaden 25 unidades para la cota superior. Los presupuestos se comparan con el extremo desfavorable de cada celda. Una alteración en el primer presupuesto tiene que ser rechazada.

### 7.3. Resultado del control

Se comprueban 19.836 recorridos y 130.499 segmentos en la tabla de aumento y 20.247 recorridos y 124.709 segmentos en la de descenso. En (14) sirven
$$
 m_+=0{,}156935076817,\qquad m_-=0{,}140340899297 .
$$
En (15) la contribución adicional de la cola es menor que $0{,}002275140$. Las comparaciones racionales dan
$$
 \boxed{0{,}0847513<K<0{,}1267283,\qquad
 0{,}0352521<\frac{K+C^2/2}{e}<0{,}0507171.}                            \tag{16}
$$
La segunda pareja de números acota el coeficiente de $1/L^2$ en (2). El factor $C^2/2$ aparece al desarrollar la exponencial, por lo que las dos parejas de números no son intercambiables.

La búsqueda de [generar.py](../../../concentracion/ronda25/busqueda/generar.py) utiliza, para proponer recorridos, los de B-107 y su [búsqueda de columnas](../fraccional/precio.cpp). La optimización numérica **no certifica** el valor del problema lineal ni es premisa de (14). El solucionador comunicó estado `Unknown`. Solo se usan las tablas factibles comprobadas en aritmética exacta después de truncar pesos y distribuir la reserva. Para reproducir la comprobación basta `python3 verificar.py` en este directorio. La búsqueda opcional usa SciPy 1.17.0, NumPy 2.3.5 y un compilador C++17. Se invocó con argumentos `11 5 aumento.json.xz 3` y `-14 8 descenso.json.xz 3`, en un directorio de salida sin tablas previas. En el primer caso el generador recorta la perturbación positiva en $\ell=5$, lo que conserva la desigualdad exigida.

## 8. Límites y siguiente paso

La derivada de $V$ a la derecha basta para identificar la tercera contribución en (2). No se ha intercambiado una derivada con un mínimo sin prueba, ni se ha deducido la unicidad de los perfiles. Las tablas dan cotas para $K$, no un algoritmo para calcular todos sus decimales. Como $C$ no se conoce de forma exacta por cifras, el término en $1/L^2$ debe restarse usando el mismo $C$, sin sustituirlo por un extremo decimal de su intervalo y pretender conservar una igualdad.

Para una mejora que afecte al enunciado entero queda por demostrar que los perfiles que casi saturan (12) tienen un coste adicional al exigir que la distribución de cada primo sea puntual. Una primera prueba concreta es preguntar si los primos altos pueden realizar simultáneamente las fases de coste $o(n/L^2)$ contra los perfiles seleccionados por (7) y cubrir los sitios libres de los primos inferiores. La nueva escala no resuelve esa pregunta.
