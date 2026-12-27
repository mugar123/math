# B-279 · Altura suave y concentración en un intervalo

Orquestador, producción de la ficha `operador_suave`, lote 144, 27 de diciembre de 2026 UTC. Base de reserva `527a0fee171842bbc87077a5f4324d1f93d0fd4c`, copia `74bde72fa0bc487a77a1fa42613e7a486b6c45a9`, versiones 97/13/186. Prueba escrita de autor.

**Pregunta.** ¿Se puede bajar de $1/e$ al exigir solo que, para todas las entradas acotadas por uno, los cuadrados de las salidas sean uniformemente integrables? Es un criterio de [B-270](../multiplicador_primos/alcance.md). Lo ensayo con todos los denominadores y un perfil continuo en la escala logarítmica. El primer paso que puede fallar es transferir al intervalo la aproximación por convoluciones de norma uno en grupos finitos. La prueba de tensión usa denominadores que se ven de modo distinto al muestrear el símbolo. La meta es un margen constante o localizar con una construcción el primer paso que no se justifica.

## 1. Qué bastaría para el #688

Fijo
$$
 1/e<u<v<b<c<d<\alpha/2<1/2,\qquad
 A=\{n^u<p\le n^v\},\quad C=\{n^c<p\le n^d\},
$$
donde $p$ recorre los primos. Escribo $s_U=\sum_{p\in U}1/p$, $a_n=\min(s_A,s_C)$ y $a_*=\min(\log(v/u),\log(d/c))=\lim a_n>0$ por Mertens. Sean $I=[1,n]\cap\mathbb Z$, $N=\lfloor n^\alpha\rfloor$, $J=[N,n+1-N]\cap\mathbb Z$. En las normas con subíndice $2,B$ se divide la suma de cuadrados en $B$ por $n$ antes de sacar la raíz, también si $B\ne I$. Uso $e(x)=\exp(2\pi i x)$.

Sea $W:[0,\infty)\to[-1,1]$ continua, uno en $[u,v]$ y cero en $[b,\infty)$. Defino en el círculo $\mathbb T=\mathbb R/\mathbb Z$
$$
 F_N(t)=\frac{1}{N^2}\left|\sum_{j=0}^{N-1}e(jt)\right|^2,\qquad
 m(\xi)=\sum_{1\le q\le n^b}W\left(\frac{\log q}{\log n}\right)
   \sum_{\substack{0\le h<q\\(h,q)=1}} F_N(\xi-h/q).                       \tag{1}
$$
Se incluye $0/1$. El operador $T$ en $\mathbb Z$ multiplica por $m$ en Fourier con la convención $\widehat f(\xi)=\sum_x f(x)e(-x\xi)$. Su núcleo está soportado en $|x|<N$ por la cuenta de diferencias. Para $0<h<1$ pongo
$$
 U_n(h)=\sup\{\|Tf\|_{2,E}: |f|\le1,\;\operatorname{supp}f\subseteq I,\;
                                 E\subseteq J,\; |E|\le hn\}.            \tag{2}
$$

**Criterio.** Si para algún $h>0$ fijo se tiene $\limsup_n U_n(h)<a_*$, entonces existe $\delta>0$ fijo tal que $\limsup_n\varepsilon_n\le \exp(-1-\delta)$. Basta en particular que $\lim_{h\downarrow0}\limsup_n U_n(h)=0$.

**Demostración.** Las fracciones reducidas de (1) están separadas al menos $n^{-2b}$ en el círculo. Tras apartar la más próxima, la $j$-ésima restante dista al menos $j n^{-2b}/2$. Por la suma geométrica, $F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$. Por ello $\|m\|_\infty\le1+O(n^{4b}/N^2)$. En una fracción no nula $l/p$ con $p\in A$ el valor es $1+O(n^{4b}/N^2)$. Para $p\in C$ la fracción más próxima del listado dista al menos $n^{-b-d}$ y el valor es $O(n^{2(b+d)}/N^2+n^{4b}/N^2)=o(1)$.

Elijo una clase $z_p$ por primo y pongo $X_p(x)=1_{\{x\equiv z_p\bmod p\}}$, $D_U=\sum_{p\in U}X_p$, $D=D_A+D_C$, $H=\{x\in I:D(x)\ge2\}$, $w=n^{-1}\sum_I (D-1)_+$. Supongamos que en una subsucesión $w\to0$. Se tiene $|H|\le nw$ y $n^{-1}\sum_H D\le2w$. Para $U,V\in\{A,C\}$, al contar exactamente las parejas de primos distintos módulo su producto,
$$
 \frac1n\sum_H D_U D_V=s_U s_V+O(w+n^{-u}+n^{2d-1}).                    \tag{3}
$$
Los términos de primos distintos están todos en $H$, cada redondeo cuesta a lo sumo $1/n$ y $\sum_{A\cup C}1/p^2\ll n^{-u}$. Para $U=V$ la diagonal en $H$ se controla por $2w$. Se obtiene en particular que para
$$
 f_0=a_n(D_A/s_A-D_C/s_C),\qquad f=f_0\,1_{I\setminus H}
$$
se cumple $|f|\le1$ y $\|f-f_0\|_{2,I}=o(1)$ por cancelación de los tres términos principales de (3).

En $J$ solo se usan valores de $f_0$ en $I$. Aplicando el símbolo a las ondas de las clases, la componente constante de $f_0$ se cancela y resulta
$$
              \|Tf-a_n(D_A/s_A-1)\|_{2,J}=o(1).                         \tag{4}
$$
En detalle, por Plancherel en $\mathbb Z$ el recorte cuesta $o(1)$ aplicando $T$ a $(f-f_0)1_I$. Los coeficientes no constantes de $X_p$ son $e(-l z_p/p)/p$ para $1\le l<p$. Su suma de cuadrados en todas las familias es $O(1)$. Al multiplicar por los errores en los centros queda $o(1)$ en suma de cuadrados, también con los pesos $a_n/s_U$. Para fracciones distintas de las dos familias juntas hay separación $\ge n^{-2d}$. En su matriz de Gram promediada en $I$, cada fila suma fuera de la diagonal $O(n^{2d-1}\log n)$ en módulo por la misma suma geométrica ordenada por distancia. La desigualdad $2|xy|\le |x|^2+|y|^2$ controla así el error en norma cuadrática, también en $J$.

La contribución de $I\setminus J$ a $n^{-1}\sum D_A^2$ es $O(N/n+n^{2d-1})=o(1)$ contando parejas y diagonales en los dos intervalos del borde. Por (3) y la cota para $\sum_H D$ se obtiene
$$
          \|Tf\|_{2,H\cap J}=a_*+o(1),\qquad |H\cap J|=o(n).             \tag{5}
$$
Esto contradice la hipótesis del criterio. Por tanto el mínimo posible de $w$ tiene límite inferior positivo. Elijo $\delta>0$ estrictamente menor que ese límite inferior. Para un corte $\exp(-1-\delta)$ ambas franjas están disponibles. La suma de todas las incidencias dividida por $n$ es a lo sumo $1+\delta+o(1)$, por Mertens y $\pi(n)=o(n)$. El exceso no disminuye al añadir clases, de modo que no se cubre. Aumentar el corte solo quita opciones y esto prueba la conclusión.

Por ejemplo, con $(u,v,b,c,d,\alpha)=(0{,}368,0{,}370,0{,}372,0{,}38,0{,}39,0{,}998)$ se tiene $a_*=\log(185/184)$. El criterio exige una cota sobre **todas** las entradas y todos los conjuntos de (2), o al menos sobre los testigos aritméticos concretos de (5). No lo prueban los resultados restringidos que siguen.

## 2. Aproximación simultánea en todos los grupos finitos

Para una fracción en el círculo escribo $\operatorname{den}$ para su denominador reducido positivo, con $\operatorname{den}(0)=1$. Sea $Q\ge1$ entero cualquiera. En el grupo $\mathbb Z/Q$ tomo la transformada de Fourier **sin** normalizar para las medidas, de modo que la transformada de una probabilidad vale uno en el origen. Para cada $t\ge0$ existe una probabilidad $\nu_{Q,t}$ tal que
$$
      \widehat \nu_{Q,t}(l)=\operatorname{den}(l/Q)^{-t}.                 \tag{6}
$$
En efecto, para $Q=p^a$ sea $P_i$ la uniforme sobre los múltiplos de $p^i$ en el grupo. La transformada vale uno si el denominador divide $p^i$ y cero en otro caso. Con $\beta=p^{-t}$ la probabilidad
$$
       \sum_{i=0}^{a-1}(\beta^i-\beta^{i+1})P_i+\beta^aP_a
$$
tiene exactamente el símbolo prescrito. Para $Q$ general se toma el producto por el teorema chino de los restos, ya que el orden del carácter es el producto de los órdenes de sus componentes. En el grupo trivial se toma su única probabilidad. En particular, si $Q\mid L$ la proyección a $\mathbb Z/Q$ de $\nu_{L,t}$ coincide con $\nu_{Q,t}$, por (6) y la unicidad de la transformada.

La propiedad que usaremos es más precisa que una cota para la norma total del núcleo. Para toda fracción $\lambda$, la función de $l\bmod Q$
$$
    \operatorname{den}(\lambda+l/Q)^{-t}
$$
es la transformada de una medida compleja $\mu_{\lambda,Q,t}$ con
$$
                  |\mu_{\lambda,Q,t}(y)|\le \nu_{Q,t}(y) \quad
                                     \text{para cada } y\bmod Q.         \tag{7}
$$
En efecto, en $L=\operatorname{mcm}(Q,\operatorname{den}(\lambda))$ se multiplica $\nu_{L,t}(x)$ por $e(-\lambda x)$ antes de proyectarla a $Q$. Al tomar valores absolutos queda como mayorante la proyección sin fase. Es crucial que la misma probabilidad sirve para todas las $\lambda$ simultáneamente.

Fijado $\epsilon>0$, aproximamos con error uniforme $\le\epsilon$ la función $x\mapsto W(-\log x)$ en $[0,1]$, extendida por cero en el origen, por un polinomio real $P(x)=\sum_{j=0}^k a_j x^j$. Por ejemplo se pueden usar los polinomios de Bernstein, por continuidad uniforme y la cota de la varianza binomial. Sean
$$
       C_\epsilon=\sum_{j=0}^k |a_j|,\qquad
       \rho_Q=\sum_{j=0}^k |a_j|\nu_{Q,j/\log n}.
$$
Aquí y en lo que sigue la dependencia de las constantes en el perfil fijo queda implícita. El multiplicador de la tabla
$$
         W\left(\frac{\log\operatorname{den}(\lambda+l/Q)}{\log n}\right)
                                                                            \tag{8}
$$
difiere en norma $2\to2$ a lo sumo en $\epsilon$ del que se obtiene sustituyendo $W$ por $P(\operatorname{den}(\lambda+l/Q)^{-1/\log n})$. El núcleo de este último está dominado punto a punto por $\rho_Q$, de masa $C_\epsilon$, por (7). En particular, con medida uniforme en el grupo, sus salidas sobre un conjunto de proporción $h$, para entradas de módulo $\le1$, tienen norma dos $\le C_\epsilon\sqrt h$. Para (8) se obtiene $\epsilon+C_\epsilon\sqrt h$, uniformemente en $n,Q,\lambda$. La tabla (8) evalúa denominadores exactos. El siguiente paso estudia el símbolo real de (1) en vez de identificar las dos tablas.

## 3. Dominar simultáneamente todas las portadoras de un período corto

Sea $Q\ge1$ un entero y $\xi\in\mathbb T$. Para las fracciones del listado de (1), identifico las que difieren en un múltiplo de $1/Q$. En el círculo de longitud $1/Q$, dos puntos distintos del listado proyectado distan al menos $1/(Q n^{2b})$. Se ve al poner sobre el común denominador $Q q q'$ la diferencia entre dos fracciones y un múltiplo de $1/Q$. Elijo una fracción $\lambda$ de la clase proyectada más cercana a $\xi$, ajustándola en un múltiplo de $1/Q$ para que $\delta=\xi-\lambda$ tenga módulo mínimo. En caso de empate uso el orden de los numeradores y denominadores, con un orden fijo de los ajustes. Así se puede hacer de forma medible en $\xi$.

Para **todos** los $l\bmod Q$ se cumple
$$
 m(\xi+l/Q)=F_N(\delta)
        W\left(\frac{\log\operatorname{den}(\lambda+l/Q)}{\log n}\right)
                    + O\left(\frac{Q^2 n^{4b}}{N^2}\right).             \tag{9}
$$
Si $\lambda+l/Q$ pertenece al listado, esa es su contribución exacta. Si falta, su denominador reducido excede de $n^b$ y el término es cero. Un centro de la clase elegida distinto de ese punto queda a distancia al menos $1/(2Q)$ de $\xi+l/Q$, pues $|\delta|\le 1/(2Q)$. Cualquier centro de otra clase queda al menos a $1/(2Q n^{2b})$, ya que elegimos una clase más próxima. Aparte del primero de los términos restantes por distancia se usa la separación $n^{-2b}$ en el círculo completo, igual que en §1. Esto prueba (9), incluso cuando la clase más cercana está lejos.

En particular, en la fibra de frecuencias $\xi+l/Q$, con $0\le \xi<1/Q$, hay un aproximante $m^\natural$ con
$$
  \|m-m^\natural\|_\infty\le\epsilon+O((Qn^{2b}/N)^2),\qquad
  \left|\frac1Q\sum_{l\bmod Q}m^\natural(\xi+l/Q)e(ly/Q)\right|
                                      \le \rho_Q(y).                    \tag{10}
$$
Para ello se sustituye la tabla de (9) por su aproximante de §2, conservando el factor $F_N(\delta)\in[0,1]$. Aunque $\lambda$ depende de $\xi$, el lado derecho de (10) no depende de ella. El aproximante puede depender de $Q$. No se afirma que su núcleo en $\mathbb Z$ tenga masa total de variación acotada.

## 4. Entradas arbitrarias y objetivos periódicos

Para $f$ de soporte finito en $\mathbb Z$ defino el vector de energías por residuo
$$
       V_f(y)=\left(\sum_{z\in\mathbb Z}|f(y+Qz)|^2\right)^{1/2},
                                  \quad 0\le y<Q.
$$
Para $T^\natural$ dado por el símbolo de (10) afirmo
$$
            V_{T^\natural f}(y)\le(\rho_Q*V_f)(y).                      \tag{11}
$$
No se supone periodicidad de $f$. Para $0\le\theta<1$ escribo
$$
        f_\theta(y)=\sum_{z\in\mathbb Z} f(y+Qz)e(-\theta(y/Q+z)).
$$
Su transformada sin normalizar en $y$ vale $\widehat f((\theta+l)/Q)$. La norma $L^2(d\theta)$ de $f_\theta(y)$ es $V_f(y)$ por Parseval. Estas identidades se extienden a $\ell^2(\mathbb Z)$ por densidad, tomando las series en norma dos. La acción en cada vector $f_\theta$ es una convolución en $y$ con el núcleo de (10) para $\xi=\theta/Q$. La desigualdad triangular primero en cada fibra y después en $L^2(d\theta)$ da (11).

**Consecuencia local.** Para cualquier intervalo de enteros $I'$ de longitud $M$, $|f|\le 1_{I'}$, y cualquier $B\subseteq\mathbb Z/Q$, vale
$$
 \left(\frac1M\sum_{x\in\mathbb Z:\, x\bmod Q\in B}|Tf(x)|^2\right)^{1/2}
 \le\epsilon+O((Qn^{2b}/N)^2)+
               C_\epsilon\sqrt{\frac{|B|}{Q}\left(1+\frac Q M\right)}. \tag{12}
$$
En efecto $V_f\le\sqrt{M/Q+1}$, y el error del símbolo se aplica en norma dos sobre toda la recta.

**Consecuencia con elección local del módulo.** Fijo $\eta<\alpha-2b$, $\eta\ge0$. Parto $I$ en intervalos consecutivos $I_i$ de longitudes $M_i\ge N$. En cada uno se puede tomar un módulo y una colección de residuos distintos, incluso después de ver $f$. Si
$$
 Q_i\le n^\eta,\quad
 E\cap I_i\subseteq\{x:x\bmod Q_i\in B_i\},\qquad
                   h=\frac1n\sum_i M_i\,|B_i|/Q_i,
$$
entonces, para toda $|f|\le1_I$,
$$
    \|Tf\|_{2,E\cap I}
         \le \sqrt3\,[\epsilon+O(n^{2(\eta+2b-\alpha)})]
                 + C_\epsilon\sqrt{(3+n^\eta/N)h}.                     \tag{13}
$$
En $I_i$ se puede recortar la entrada al intervalo ampliado en $N$ por ambos lados sin alterar la salida. Esta propiedad solo se exige a $T$. Para la entrada recortada se aplica (12) con $M=M_i+2N\le3M_i$. Al sumar los cuadrados se separan los dos términos por la desigualdad triangular euclídea. Como $\sum M_i=n$, se obtiene (13). En particular el control tiende uniformemente a cero cuando $n\to\infty$ y $h\to0$, dejando $\epsilon$ fijo hasta el final. También se permiten un número fijo de tales recubrimientos parciales en cada intervalo con suma ponderada de proporciones que tiende a cero, por suma de cuadrados.

**Entrada periódica modulada y objetivo arbitrario.** Si $f(x)=1_I(x)e(\xi x)g(x\bmod Q)$ con $|g|\le1$, en $J$ se aplica exactamente la tabla $m(\xi+l/Q)$ a $g$ y se conserva la modulación. Por (10) y el recuento por residuos,
$$
       \|Tf\|_{2,E}\le C_\epsilon\sqrt{|E|/n}+
             \sqrt{1+Q/n}\,[\epsilon+O((Q n^{2b}/N)^2)],\quad E\subseteq J.
                                                                         \tag{14}
$$
Con $\xi=0$ el error $O((Q n^{2b}/N)^2)$ se puede reemplazar por $O((Q n^b/N)^2+(n^{2b}/N)^2)$, pues una fracción distinta de $l/Q$ dista al menos $1/(Q n^b)$ y el resto de la cola se trata como antes. Se permite entonces $Q\le n^\eta$ con $\eta<\alpha-b$. El argumento también cubre una modulación que sea múltiplo de $1/Q$. Esta variante sin portadora externa y la aproximación por polinomios han surgido también, independientemente, en el estudio paralelo B-278.

## 5. Umbral exacto de (10) entre potencias separadas

Esta sección explica por qué no basta aumentar el período en ese argumento. En particular, el problema persiste admitiendo cualquier aproximante de error fijo pequeño en vez de la forma polinómica del §2. Supongo ahora que $b$ es el supremo del soporte de $W$ y mantengo $2b<\alpha$. Sean $Q=Q(n)$ enteros positivos con $Q\ge n^\eta$ para alguna $\eta>\alpha-2b$. Para un símbolo medible acotado $M$ en el círculo defino
$$
   \mathcal L_Q(M)=\sum_{y\bmod Q}
       \mathop{\rm ess\,sup}_{0\le\theta<1}
           \left|\frac1Q\sum_{l\bmod Q}
                       M((\theta+l)/Q)e(ly/Q)\right| .                 \tag{15}
$$
Es la masa mínima de un mayorante común como en (10). Las medidas pueden ser completamente distintas de las de §2. El orden de suma y supremo forma parte de la hipótesis.

**Teorema.** Sean $t>0$ con $t<b$, $2t+\eta>\alpha$ y $W(t)\ne0$, y $0\le\epsilon<|W(t)|/2$. Entonces todo $M$ con $\|M-m\|_\infty\le\epsilon$ cumple
$$
   \mathcal L_Q(M)\ \gg_{W,t,\epsilon}\
          n^{-o(1)}\,\frac{n^t}{\sqrt{1+N/Q}}.                         \tag{16}
$$
El lado derecho crece como mínimo según una potencia positiva. Para cada $\eta>\alpha-2b$ se puede elegir tal $t$ y después tal $\epsilon>0$. En cambio, si $Q\le n^{\eta'}$ con $\eta'<\alpha-2b$, para cada $\epsilon>0$ se obtiene error $\le\epsilon$ y masa acotada independientemente de $n$ por (10), empezando allí con tolerancia $\epsilon/2$. No se decide aquí el régimen de transición $Q=n^{\alpha-2b+o(1)}$.

Para el ejemplo final de §1 se cubre en (10) cualquier potencia de exponente menor que $0{,}254$. Si $Q$ es **cualquier primo de la propia banda $A$**, se puede tomar $t=0{,}369$ en (16), con $W(t)=1$ y exponente inferior $0{,}054$ salvo $o(1)$. Entonces ningún error fijo menor que $1/2$ permite masa acotada. Si $0\le W\le1$, la constante $1/2$ sola alcanza error $1/2+o(1)$ y masa $1/2$. En este caso el error límite es exacto.

### 5.1. El contraste y la cota de todos sus coeficientes

Pongo $P=n^t$ y elijo un entero $B=\lceil L N\rceil$ con $L\ge1$ fijo que se fijará según la brecha en (16). Sea
$$
     \Psi(\xi)=\frac{B}{R}
      \sum_{\substack{P<q\le 2P\\q\ {\rm primo}}}
                    \sum_{a=1}^{q-1} F_B(\xi-a/q),
     \qquad R=\sum_{\substack{P<q\le 2P\\q\ {\rm primo}}}(q-1).
                                                                         \tag{17}
$$
Usar solo primos aquí simplifica la estimación de las sumas interiores. Por el teorema de los números primos $R\asymp_t P^2/\log n$. Se tiene $\Psi\ge0$, $\int\Psi=1$ y su serie de Fourier es finita. Los coeficientes de índice $k$ se escriben
$$
 c_k=\frac{(1-|k|/B)_+}{R}
                  \sum_{\substack{P<q\le2P\\q\ {\rm primo}}}
                              (q\,1_{q\mid k}-1).
$$
En particular $c_0=1$, y para $0<|k|<B$ solo $O_{t,L}(1)$ primos del listado pueden dividir a $k$. Se sigue
$$
                   |c_k|\ll_{t,L}\frac{\log n}{P}\quad(k\ne0).          \tag{18}
$$
En realidad no se necesita un factor $n^{o(1)}$ mayor que ese logaritmo en (16).

En las fibras escribo $\Psi_\theta(l)=\Psi((\theta+l)/Q)$, $\bar\Psi_\theta=Q^{-1}\sum_l\Psi_\theta(l)$, y uso el mismo convenio para otros símbolos. Para cada $y\bmod Q$,
$$
  \int_0^1\left|\frac1Q\sum_l(\Psi_\theta(l)-1)e(-ly/Q)\right|^2d\theta
     =\sum_{\substack{k\ne0\\ k\equiv y\bmod Q}}|c_k|^2
     \ll_{t,L}\left(1+\frac N Q\right)\frac{(\log n)^2}{P^2}.            \tag{19}
$$
La igualdad se obtiene abriendo la serie. Solo se conservan los índices congruentes con $y$ y las frecuencias de la variable $\theta$ tienen diferencias enteras distintas de cero para dos índices distintos de la misma clase. No se condiciona en un conjunto excepcional de $\theta$. Escribo $\Delta=(1+N/Q)^{1/2}(\log n)/P=o(1)$.

### 5.2. El símbolo reconoce las fracciones y un mayorante común no puede hacerlo

La relación de las dos anchuras se calcula exactamente. Para $B\ge N$,
$$
 \int_\mathbb T F_N(\xi)\,B F_B(\xi)\,d\xi
    =\frac1N\sum_{|k|<N}(1-|k|/N)(1-|k|/B)
    =1-\frac{N^2-1}{3NB}.                                                \tag{20}
$$
Los centros de (17) pertenecen a los de (1) para $n$ grande, pues $t<b$. En un entorno de radio $n^{-2b}/3$ de cada uno, el resto del símbolo (1) es $O(n^{4b}/N^2)$ por separación. Fuera de ese entorno la integral de la correspondiente traslación de $B F_B$ es $O(n^{2b}/B)$ por la cota geométrica. Allí se usa el máximo de (1). Como $\log q/\log n=t+o(1)$ uniformemente, de (20) resulta
$$
                  \int_\mathbb T m\Psi
                       = W(t)(1-1/(3L))+o(1).                           \tag{21}
$$
Por otra parte $\int|m|\le O(n^{2b}/N)$ porque hay $O(n^{2b})$ centros. De (19) con $y=0$ y $\|\bar m_\theta\|_\infty\le1+o(1)$ se sigue
$$
 \left|\int_0^1 \bar m_\theta\bar\Psi_\theta\,d\theta\right|
                     \le O(n^{2b}/N)+O_{t,L}(\Delta)=o(1).
$$
Así, el funcional
$$
       \mathcal D(M)=\int_0^1\frac1Q\sum_l M_\theta(l)
                       (\Psi_\theta(l)-\bar\Psi_\theta)\,d\theta
$$
cumple $|\mathcal D(m)|=|W(t)|(1-1/(3L))+o(1)$. Al reemplazar $m$ por $M$ se pierde a lo sumo $2\epsilon$ por positividad de $\Psi$ y su integral uno. Tomo $L$ fijo suficientemente grande para que permanezca una cantidad positiva separada de cero.

En el otro sentido, desarrollo la transformada finita en $l$ en ese funcional. El coeficiente cero de la segunda entrada se anula y los demás son los de $\Psi_\theta-1$. Para cada uno su norma integrada en $\theta$ es $O_{t,L}(\Delta)$ por (19) y Cauchy. Al mayorar el primer factor por el supremo esencial en cada índice,
$$
                  |\mathcal D(M)|\ll_{t,L}\Delta\,\mathcal L_Q(M).
$$
Esto prueba (16), de hecho con $1/\log n$ en lugar de $n^{-o(1)}$. Las dos estimaciones se aplican al mismo $M$ aunque se elija usando el módulo y toda la tabla de (1).

### 5.3. Alcance de la obstrucción

Para un multiplicador de símbolo $M$, (11) con una medida mayorante no negativa $\rho$ implica $\mathcal L_Q(M)\le \sum_y\rho(y)$. En efecto, se aplica esa desigualdad a una entrada soportada en la sola clase cero módulo $Q$. En la variable $\theta$ su transformada en esa clase es arbitraria en $L^2$, por densidad de los polinomios trigonométricos. La norma del operador de multiplicación por el coeficiente $y$ en (15) está entonces acotada por $\rho(y)$. Esto equivale a la cota del supremo esencial. El argumento de §4 prueba la otra dirección.

Por tanto no es posible extender (10)–(11) a esos períodos largos ni usando otra elección de la fracción ni cambiando totalmente el aproximante. En cambio, (12) para entradas acotadas en un intervalo se dedujo de una mayoración para **toda** entrada en $\ell^2$. No se ha probado la recíproca. En particular, (16) no es un contraejemplo a (2).

## 6. Una sola clase y una entrada que puede depender de ella

Hay una obstrucción que sí se manifiesta para entradas acotadas en el intervalo. En un resto $y$ de un primo $Q$ escribo $E_{Q,y}=\{x\in J:x\equiv y\bmod Q\}$. Pongo
$$
          A_Q=\sup_{|f|\le1_I,\ y\bmod Q}
                               \sqrt Q\,\|Tf\|_{2,E_{Q,y}}.             \tag{22}
$$
La normalización mide la raíz de la energía media por sitio de la clase. Las entradas pueden ser complejas.

**Teorema.** Sean $b=\sup\operatorname{supp}(W)$ y $S=n^\sigma$, con $\sigma$ en un intervalo compacto contenido en
$$
    \max\{b/2,\alpha-2b\}<\sigma<
                         \min\{\alpha-b,2(\alpha-2b)\}.
$$
Para todo primo $S<Q\le2S$,
$$
                       A_Q\ll n^{(\sigma+2b-\alpha)/2}.                \tag{23}
$$
Para cada $\epsilon>0$ fijo, salvo $o(S/\log n)$ primos en ese intervalo,
$$
                       A_Q\ge n^{(\sigma+2b-\alpha)/2-\epsilon}.       \tag{24}
$$
La cantidad excepcional es uniforme en $\sigma$. La cota inferior admite imponer **cualquier** resto $y$ y que $f$ se anule en ese resto. También admite entradas reales. La elección de $f$ depende de $Q$. Para los parámetros del §1 esto da la potencia precisa, salvo $\epsilon$, en cada bloque de la franja de $A$. Por ejemplo para $\sigma=0{,}368$ el exponente es $0{,}057$. Esta afirmación no da una energía absoluta de orden uno sobre un solo resto, ya que el factor $\sqrt Q$ figura en (22).

### 6.1. El máximo de la energía en una clase

Para $0\le\theta<1$ escribo
$$
 M_\theta(l)=m((\theta+l)/Q),\qquad
 K_\theta(y)=\frac1Q\sum_{l\bmod Q} M_\theta(l)e(ly/Q).
$$
Separo las contribuciones de (1) con $Q\nmid q$ y $Q\mid q$, mediante superíndices $0$ y $1$ respectivamente. Para las primeras, las fracciones proyectadas por multiplicación por $Q$ en el círculo son las fracciones reducidas de esos mismos denominadores en otro orden. Para cada centro $a/q$, al sumar en $l$ las distancias relevantes se miden en el círculo de longitud $Q$ entre $\theta$ y las $Q$ réplicas de $Qa/q\bmod1$ a paso uno, antes de dividir la distancia por $Q$. En conjunto todos esos puntos están separados por $n^{-2b}$ al menos. Por tanto
$$
 \sum_{l\bmod Q}|M_\theta^0(l)|
   \ll 1+Qn^{2b}/N,\qquad
 \sum_{l\bmod Q}|M_\theta^0(l)|^2
   \ll 1+Qn^{2b}/N.                                                     \tag{25}
$$
Para la primera cota se suman los mínimos de uno y $(Qn^{2b}/(jN))^2$ por distancias ordenadas, separando el primer punto. Para la segunda se usa además el máximo de §1, que sigue valiendo para cualquier sublista.

Los otros denominadores son $q=Qh$ con $h<Q$ por $2\sigma>b$. En el caso de que no los haya se omite esta parte. Para cada $r=a/h\in[0,1)$ reducido, los correspondientes centros de denominador $Qh$ son $(r+i)/Q$, $0\le i<Q$, con un solo índice omitido, aquel para el cual $Q\mid a+hi$. Esto incluye $h=1$. Al sumar sobre **todos** los $i$, el resultado en la fibra de $\theta$ es independiente de $l$. Su módulo antes del peso es
$$
             H_r=\sum_{i\bmod Q} F_N((\theta-r+i)/Q).
$$
En la contribución del índice que se resta, cada coeficiente de la transformada finita con divisor $Q$ tiene módulo a lo sumo $H_r/Q$. La lista de todos los $r$ tiene separación al menos $Q^2/n^{2b}$ en el círculo. De nuevo por las distancias de las réplicas,
$$
 \sum_r H_r\ll 1+\frac{n^{2b}}{QN}\ll1,\quad
          |K^1_\theta(y)|\ll 1_{y=0}+1/Q.                              \tag{26}
$$
La contribución de $K^1$ a (22) es $O(1)$ por el argumento de (11), con $V_f\le\sqrt{n/Q+1}$.

Para $K^0$ uso Cauchy en cada fibra de §4. La suma de cuadrados de los coeficientes del núcleo es $Q^{-1}\sum_l |M^0_\theta(l)|^2$ por Parseval. La integral en $\theta$ de $\sum_y |f_\theta(y)|^2$ es $\sum_x |f(x)|^2\le n$. Se obtiene para cada resto de salida
$$
       \sum_{x\equiv y\ (Q)}|T^0 f(x)|^2\ll n(1+Qn^{2b}/N)/Q .
$$
Como $Qn^{2b}/N$ crece según una potencia positiva, resulta (23).

### 6.2. Muchas fracciones en una fibra

Fijo $t<b$ tan próximo a $b$ como se desee con $W(t)\ne0$ y $2t+\sigma>\alpha$, uniformemente en el compacto. Sea $P=n^t$. Entre las fracciones $r=a/q$, $1\le a<q$ con $P<q\le 2P$ primo, hay un conjunto $\mathcal R$ en un mismo intervalo de longitud $\le S/(N\log n)$ con
$$
              k=|\mathcal R|\asymp \frac{P^2 S}{N(\log n)^2}.            \tag{27}
$$
Basta partir $[0,1)$ en $\lceil N\log n/S\rceil$ intervalos iguales, usar el teorema de los números primos como en (17) y conservar los elementos necesarios de una celda de masa al menos media. Sus denominadores son todos diferentes porque la longitud es $o(1/P)$ por $\sigma+b<\alpha$. Sea $\theta$ el centro de esa celda.

Excluyo los $Q$ que sean denominadores de $\mathcal R$. Son a lo sumo $k=o(S/\log n)$ por $2t<\alpha$. Para los demás defino $l_r\bmod Q$ por
$$
             a+l_r q\equiv0\bmod Q .
$$
La fracción $(r+l_r)/Q$ es reducida de denominador $q$ en el círculo, pues $Q$ es coprimo con $q$ y $a$ es no nulo módulo $q$. La distancia a $(\theta+l_r)/Q$ es $\le 1/(N\log n)$. Los $l_r$ son distintos por la separación $\ge 1/(4P^2)$ de esas fracciones y $2t<\alpha$. El término propio del símbolo tiene factor $F_N=1+o(1)$ por la suma geométrica, y la cola en esa posición es $O(n^{4b}/N^2)$. Uniformemente se tiene
$$
                    M^0_\theta(l_r)=W(t)+o(1).                         \tag{28}
$$

Sea $P_Q(y)=\sum_{r\in\mathcal R}e(l_r y/Q)$, con las normas en $\mathbb Z/Q$ tomadas respecto de la uniforme. Para casi todos los $Q$ del bloque se cumple
$$
                          \|P_Q\|_4^4\le 3k^2.                          \tag{29}
$$
En efecto, la cuarta potencia cuenta las cuádruplas ordenadas con $l_{r_1}+l_{r_2}=l_{r_3}+l_{r_4}\bmod Q$. Hay a lo sumo $2k^2$ con los mismos elementos, contados con multiplicidad, a ambos lados. En cualquier otra cuádrupla $r_1+r_2-r_3-r_4$ es un racional no nulo. Se agrupan los índices repetidos y se multiplica por el producto de los denominadores distintos. Módulo el primo de cualquier término con multiplicidad neta no nula queda un único sumando no nulo porque el multiplicador tiene módulo uno o dos. El entero obtenido es de tamaño $O(P^4)$, de modo que solo $O(1)$ primos del bloque pueden dividirlo. Toda relación de los $l_r$ exige esa divisibilidad. La suma de los recuentos no triviales en todo el bloque es $O(k^4)$. Por Markov hay $O(k^2)$ excepciones adicionales. Es $o(S/\log n)$ porque $\sigma+4t-2\alpha<0$. Todos estos cálculos son uniformes para los $\sigma$ prescritos.

### 6.3. De la cuarta potencia a la amplificación de una clase

Pongo $U(y)=Q K^0_\theta(y)$, todavía con norma de probabilidad en el grupo. Por (25) se tiene $\|U\|_2\ll (S n^{2b}/N)^{1/2}$. Las ecuaciones (28)–(29) dan, para los primos conservados,
$$
 \begin{split}
   (|W(t)|-o(1))k
       &\le |\mathbb E_y U(y)\overline{P_Q(y)}|\\
       &\le \|U\|_{4/3}\|P_Q\|_4
        \ll \|U\|_1^{1/2}\|U\|_2^{1/2}\sqrt{k}.
 \end{split}
$$
Se usó interpolación de las normas uno y dos, o Hölder. De aquí y (26),
$$
     \sum_y|K_\theta(y)|
          \ge \sum_y|K_\theta^0(y)|-O(1)
          = \|U\|_1-O(1)
          \gg_{W,t} \frac{n^{(\sigma+2b-\alpha)/2-2(b-t)}}{(\log n)^2} .
                                                                        \tag{30}
$$
En la última cota elegimos $t$ suficientemente próximo a $b$ para que el exponente sea positivo. El valor $t$ puede fijarse con $2(b-t)<\epsilon/2$.

Tomo $f(x)=1_I e(\theta x/Q)g(x\bmod Q)$. En $J$, el valor de salida en cada punto del resto $y$, salvo modulación de módulo uno, es $\sum_zK_\theta(z)g(y-z)$. Para $z\ne0$ se toma como $g(y-z)$ la fase conjugada de $K_\theta(z)$, con valor cero si el coeficiente se anula. Pongo $g(y)=0$. Solo se pierde $|K_\theta(0)|\le 1+o(1)$ por §1. El número de sitios del resto en $J$ es $(1+o(1))n/Q$ porque $N=o(n)$ y $Q=o(n)$. Esto demuestra (24), incluido el requisito de entrada nula en esa clase. Separar las partes real e imaginaria cuesta como máximo un factor dos en norma por linealidad y la desigualdad triangular. Se absorbe en el margen de $\epsilon$.

En particular fracasa la posible estimación $\|Tf\|_{2,E_{Q,y}}\le C/\sqrt Q$ uniforme para cada entrada por separado con $C$ independiente de $n$ y de $Q$. Lo probado es que para casi todos los $Q$ **existe** una mala entrada. El orden contrario es el que afecta a las clases del #688.

## 7. El orden de elección que aún podría dar una mejora

He aquí una forma de utilizar (22) que (24) no excluye. Se toma una tercera franja de primos $R$ de exponentes en $(r_0,r_1]$ con $1/e<r_0<r_1<1/2$, disjunta de $A,C$. Sean $s_R=\sum_{p\in R}1/p$ y $s_R^*=\log(r_1/r_0)$. Para una entrada $f$ y un primo $p\in R$ pongo
$$
          L_p(f)=\sqrt p\max_{y\bmod p}\|Tf\|_{2,E_{p,y}} .
$$
**Condición suficiente.** Bastaría que hubiese constantes $K<\infty$ y $\lambda>0$ tales que para todo $n$ grande, toda $|f|\le1_I$ admitiese primos de masa recíproca al menos $\lambda$ en $R$ con $L_p(f)\le K$. Se puede exigir solo a las entradas específicas de §1 o, más generalmente, solo a las que se anulan en una clase por primo de $R$. En esta última variante basta medir en los restos de anulación elegidos, uno por primo. Se exige uniformidad sobre esas elecciones.

**Demostración.** En cualquier sucesión con pérdida por sitio $w\to0$ para la unión $A\cup C\cup R$, tomo $H$ ahora para las tres franjas y la misma $f_0,f$ de §1 con ese $H$. La prueba de (3)–(5) sigue siendo válida con el extremo superior máximo de las tres franjas en el error de redondeo. La entrada es nula en toda la clase elegida de cada $p\in R$ dentro de $I$, pues en los simples de $R$ se anula $f_0$ y en los múltiples se hizo el recorte.

Sea $S'\subseteq R$ de masa $s_{S'}\ge h>0$ fija como cota inferior. La versión de (3) para $A,S'$ da uniformemente
$$
        \|D_A/s_A-D_{S'}/s_{S'}\|_{2,H}=o_h(1).
$$
Luego fuera de la unión de las clases de $S'$ apenas hay energía de $D_A/s_A$ en $H$. La constante de (4) en $H$ cuesta $O(\sqrt w)$. Por consiguiente
$$
     \left\|Tf\right\|_{2,H\cap \bigcup_{p\in S'}E_{p,z_p}}=a_*+o_h(1).
                                                                         \tag{31}
$$
Para $K>0$ fijo, si una masa $\lambda>0$ de primos tuviera raíz media en el resto elegido a lo sumo $K$, tomaría $0<h<\lambda/2$ con $2hK^2<a_*^2$. De esa masa se puede extraer un subconjunto $S'$ de masa entre $h$ y $2h$ por suma sucesiva, ya que cada salto es $o(1)$. Entonces el cuadrado de (31) costaría a lo sumo $2hK^2$ por suma sobre los restos, contradicción. La argumentación de §1 convierte la imposibilidad de tal sucesión en una mejora estricta. Más precisamente, bajo la hipótesis de pérdida decreciente se tendría **con la misma entrada** $f=f_n$, para todo $K$ fijo,
$$
     \sum_{\substack{p\in R:\\ \sqrt p\,\|Tf\|_{2,E_{p,z_p}}\le K}}
                                 \frac1p=o_K(1).                         \tag{32}
$$
Por ejemplo se puede elegir $R$ entre exponentes $0{,}373$ y $0{,}378$ en el ensayo de §1. El §6 permite una mala entrada distinta para casi cada primo allí, incluso con un resto nulo. Sumando las excepciones sobre bloques diádicos se obtiene masa recíproca excepcional $o(1)$ por uniformidad de la cota, pues cada bloque cuesta $o(1/\log n)$ y hay $O(\log n)$ bloques. No se puede mover el supremo en la entrada al interior de la selección de los primos para demostrar el criterio.

**Advertencia.** En (28) el mismo paquete de fracciones de denominador primo se convierte en frecuencias de la fila mediante $l_r\equiv-a/q\bmod Q$. La prueba elige la fase de la entrada después de esta conversión para un primo. En las entradas de (4) los coeficientes de cada denominador tienen una sola fase lineal y se fijan en el intervalo original para todos los $Q$. Una prueba que diese $L_p(f)\le K$ para una proporción fija debería controlar esa reutilización. Como primera reducción, por (25)–(26) se puede estudiar la suma de las energías en las fibras correspondientes a muchos $Q$ para una misma entrada, sin pagar el máximo por separado en cada $Q$. La cota buscada para una masa fija no se sigue de (25). La pérdida $w$ puede decrecer arbitrariamente despacio.

## 8. También puede fallar la estimación con una entrada común

El criterio de §7 para entradas acotadas arbitrarias resultó demasiado exigente. Se puede hacer que **todas** las filas de $R$ muestren una energía media divergente con una misma entrada, incluso nula en todas ellas. Lo que falla ahora es el paso de (31) a la suma de las energías individuales sin controlar la multiplicidad. Doy la construcción para
$$
      v<b<r_0<r_1<1/2,\qquad
      W(t)=
       \begin{cases}
           1&0\le t\le v,\\
           (b-t)/(b-v)&v<t<b,\\
           0&t\ge b .
       \end{cases}                                                       \tag{33}
$$
Se mantienen las demás condiciones de §1. Elijo $x_0=\lfloor n/2\rfloor$ y en todo $R$ la clase de $x_0$. Con $D=n^b$ el núcleo de (1) es
$$
  K(h)=\frac{(N-|h|)_+}{N^2}\,\mathcal R_D(h),\qquad
  \mathcal R_D(h)=
  \sum_{\substack{d\le D\\d\mid h}}d\sum_{l\le D/d}\mu(l)
                 W\left(\frac{\log(dl)}{\log n}\right).                 \tag{34}
$$
Aquí $\mu$ es la función de Möbius. Se obtiene la fórmula insertando $1_{(a,q)=1}=\sum_{l\mid(a,q)}\mu(l)$ y sumando las raíces de la unidad.

Formo $\gg D/\log n$ parejas disjuntas de primos $p,p'$ con
$$
                 D/2<p\le 3D/4,\qquad D<p'\le 2D
$$
por el teorema de los números primos. Todas son ajenas a $R$ para $n$ grande. Pongo $B=\lfloor N/(5D)\rfloor$. Para cada pareja tomo todos los $1\le j\le B$ con $p\nmid j$ y $Q\nmid j$ para todo $Q\in R$. Son $\gg B$ uniformemente, ya que las exclusiones cuestan a lo sumo $B(1/p+s_R)$ y $\lim s_R<\log(e/2)<1$.

Los divisores $\le D$ de $pj$ son los de $j$ en ese rango y además $p$, puesto que $2p>D$. Los de $p'j$ son solo los de $j$. Por tanto
$$
          \mathcal R_D(pj)-\mathcal R_D(p'j)
                       =pW(\log p/\log n)\gg D/\log n.                  \tag{35}
$$
Aquí se utilizó $p\le 3D/4$ y que $p>n^v$ para $n$ grande. No se estimó la cancelación en las sumas con Möbius.

Para cada pareja y cada $j$ conservado, sumo a $f(x_0-pj)$ el valor $N/[4(N-pj)]$ y a $f(x_0-p'j)$ el valor $-N/[4(N-p'j)]$, partiendo de cero. Todos los retardos $h$ usados satisfacen $0<h\le2N/5$. El soporte está en $I$ para $n$ grande y no toca las clases elegidas de $R$. Un retardo admite a lo sumo dos de los primos usados por ser $(D/2)^3>N$ eventualmente, y cada primo fija $j$. Cada sumando cuesta a lo sumo $5/12$, por lo que $|f|\le1$. Las colisiones entre parejas no cambian la cuenta por linealidad. Se obtiene por (34)–(35)
$$
       Tf(x_0)=\frac1{4N}\sum_{p,p'}\sum_{j\ {\rm conservado}}
                      (\mathcal R_D(pj)-\mathcal R_D(p'j))
                   \gg \frac{D}{(\log n)^2}.
$$
Así, simultáneamente para **todo** $Q\in R$,
$$
     \sqrt Q\,\|Tf\|_{2,E_{Q,x_0}}
            \gg \frac{n^{(r_0+2b-1)/2}}{(\log n)^2}\longrightarrow\infty .
                                                                         \tag{36}
$$
El exponente es positivo por $r_0,b>1/e$. La entrada puede estar contenida en un solo intervalo de longitud $N$, de modo que $\|Tf\|_{2,I}\ll\sqrt{N/n}=o(1)$ por Plancherel. Añadir a la entrada cualquier función acotada por uno lejos de $[x_0-N,x_0+N]$ y nula en las mismas clases conserva la cota inferior, pues no cambia el valor en $x_0$. Es posible así darle norma dos separada de cero.

El ejemplo no refuta (31), en la que se mide la **unión** y se exige pérdida sublineal. En la asignación del ejemplo un sitio distinto de $x_0$ pertenece a lo sumo a dos de las filas de $R$, pues la diferencia no nula con $x_0$ no admite tres primos tan grandes. Por el recuento en parejas, $w_R\to(s_R^*)^2/2>0$. En efecto la contribución de $x_0$ al segundo momento de $D_R$ es a lo sumo $|R|^2/n=o(1)$ y fuera de ese sitio se tiene $(D_R-1)_+=\binom{D_R}2$. La potencia (36) nace de cobrar la energía de $x_0$ una vez en cada fila.

## 9. Un recorte que sí se puede imponer

Supongo $v<3/8$. Sea
$$
        G_n=\frac{n^{(3v-1)/2}}{(\log n)^{5/2}} .
$$
Hay una constante $C_0$ que solo depende de la franja de $A$ tal que, para cada $L\ge1$ fijo y $n$ suficientemente grande en función de $L$,
$$
              \frac1n\sum_{\{x\in I:D_A(x)>L G_n\}}D_A(x)^2
                            \le C_0/L.                                  \tag{37}
$$
Se admite también $1\le L\le\log n$ uniformemente. Se perfecciona la suma de las franjas de [B-266, §3](../operador_filas/informe.md) para conservar el factor logarítmico de [B-253](../copias_filas/alcance.md).

**Prueba.** Parto $A$ en $(P_i,2P_i]$ con $P_i=2^{-i-1}n^v$, $i\ge0$, intersecando con $A$ y terminando en el último intervalo necesario. Así $P_i\ge n^u/2$. Escribo $d_i$ para el grado de ese bloque y $K_i=\lceil n/P_i^2\rceil$. Por el resultado finito de B-253 (1) y la cota de Chebyshev, con $\ll P_i/\log n$ primos por bloque,
$$
 \frac1n\sum_I d_i(d_i-1)\min((d_i-2)_+,2K_i)
    \ll \frac{(P_i/\log n)^{5/2}\sqrt{K_i}}n
    \ll 2^{-3i/2}G_n .
$$
Se verifican $n<P_i^3$ y $K_i\asymp n/P_i^2$ uniformemente. Pongo $T_i=2^{-i}LG_n/4$. Se tiene $T_i\ge4$ para $n$ grande incluso al final, pues $v+2u>1$. También $T_i\le K_i$, por $(3v-1)/2<1-2v$ y el rango de $L$. Se deduce
$$
                \|d_i1_{d_i>T_i}\|_{2,I}^2\ll 2^{-i/2}/L .
$$
Como $\sum_i T_i\le LG_n/2$, donde $D_A>LG_n$ se cumple $D_A\le2\sum_i d_i1_{d_i>T_i}$. La desigualdad triangular y la convergencia de $\sum_i 2^{-i/4}$ dan (37).

**Consecuencia para el operador.** Tomo $L$ fijo suficientemente grande para que $\sqrt{C_0/L}<a_*/4$ y defino
$$
                  V(x)=\min(|Tf(x)|,L G_n),\qquad x\in J.
$$
Para la entrada común de §7 y todo $S'\subseteq R$ con $s_{S'}\ge h>0$, bajo $w\to0$ se obtiene
$$
              \left\|V\right\|_{2,H\cap \bigcup_{p\in S'}E_{p,z_p}}
                         \ge 3a_*/4-o_h(1).                            \tag{38}
$$
Por (4), sobre $H\cap J$ el módulo de la salida se aproxima en norma dos a $a_nD_A/s_A$, porque el término constante cuesta $o(1)$. Este último perfil cuesta $a_*+o_h(1)$ en el conjunto de (38) por (31). La operación de limitar a $L G_n$ es una contracción en norma dos y en el perfil cuesta a lo sumo $\sqrt{C_0/L}$ por $a_n/s_A\le1$ y (37). Esto prueba (38). Con $L=\log n$ se puede reemplazar el lado derecho por $a_*-o_h(1)$.

Por el mismo argumento de extracción de §7, para mejorar $1/e$ basta que para toda entrada común admitida haya una masa fija de primos con
$$
        \frac pn\sum_{x\in E_{p,z_p}}\min\{|Tf(x)|^2,L^2 G_n^2\}
                       \le K^2                                           \tag{39}
$$
para alguna constante $K$. Basta imponerlo a las entradas específicas de §7 o se puede intentar con todas las acotadas por uno que se anulan en las clases elegidas de $R$. El coste del solo punto $x_0$ de (36) en cada media recortada es a lo sumo $n^{r_1-1}L^2G_n^2=o(1)$, pues $r_1+3v<2$. Más aún, para las clases con ese centro común el resto de los sitios se cobra a lo sumo dos veces. Por Plancherel la suma de las medias de (39) con pesos $1/p$ es $O(1)+|R|L^2G_n^2/n=O(1)$. Se cumple entonces (39) para una masa fija, por Markov, uniformemente en todas las entradas acotadas.

En cambio, si se permite una entrada por primo como en (24), en el ejemplo de §1 y con $0{,}373<r_0<r_1<0{,}378$ se puede saturar el recorte sobre la clase completa en $J$ para casi todos los primos de $R$. En efecto, por (30) la amplitud es constante en módulo en esa clase y se puede tomar una parte real o imaginaria si solo se busca la cota de la media recortada hasta un factor constante. Se tiene $r_0+2b-\alpha>3v-1$. Esa entrada puede anularse en la fila estudiada, sin exigir que se anule en todas las demás. Por tanto siguen siendo esenciales la entrada común y, en la variante restringida, todos los ceros simultáneos.

**Paso pendiente.** La cota (39) para una masa fija de primos de $R$ con una sola entrada y con las clases genuinas queda abierta. En la comparación de §6 los términos de cada fibra se indexan por fracciones $r=a/q$ cercanas. Para dos filas distintas del mismo bloque hay que estudiar conjuntamente las dos congruencias $a+l_r q\equiv0\bmod Q$ y $a'+l'_{r'}q'\equiv0\bmod Q'$ que provienen de las mismas frecuencias de la entrada. El segundo momento sin recorte puede cobrar muchas veces el mismo sitio. El primer ensayo útil sería hacer esta comparación después de apartar las posiciones que admiten más de dos factores en la construcción del centro común, sustituyendo ese centro por los centros reales. Por ahora (39) es un criterio suficiente. Ni él ni una mejora de $1/e$ han sido demostrados en general.

## 10. Cotejos y relevo

Leí y contrasté la ficha y los antecedentes indicados en el lote. De los informes completos ajenos a la ficha usé solo los pasos indicados en los enlaces. Las pruebas necesarias del criterio de B-270 y de la transferencia de Fourier se escriben aquí directamente. La aproximación por polinomios en grupos finitos apareció también de forma independiente en el trabajo de B-278. El §9 usa la cota finita revisada de B-253 y reelabora la suma de B-266. Ningún anexo pendiente de otro revisor es premisa. La construcción (33)–(36) usa dos tamaños de primos y las mismas condiciones simultáneas de anulación. Se distingue de la elección de las fases por primo estudiada en B-272.

La base local no tenía remoto. Sobre `main` en `8e2c5d59dffe41b4c1389f006868ecf57d38d764`, versiones 98/13/190, no cambió ninguna de las siete fuentes ni los cinco programas originales respecto de la copia de cabecera. Los otros dos programas repetidos son los de B-253 y B-266. Huellas SHA-256 en los archivos leídos.

| Fuente | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/multiplicador_primos/alcance.md` | `504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6` |
| `research/packets/ventanas_farey/alcance.md` | `75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219` |
| `research/reviews/lectura_ventanas/informe.md` | `d896a1193d93a847a381879f6c5911d661689fcda05040e668fb1c03628dbe98` |
| `research/packets/energia_breve/alcance.md` | `5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4` |
| `research/packets/signos_primos/informe.md` | `c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2` |
| `research/packets/ondas_exactas/alcance.md` | `8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a` |
| `research/packets/multiplicador_primos/verificar.py` | `7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1` |
| `research/packets/ventanas_farey/verificar.py` | `50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b` |
| `research/packets/energia_breve/verificar.py` | `b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2` |
| `research/packets/signos_primos/verificar.py` | `c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe` |
| `research/packets/ondas_exactas/verificar.py` | `0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79` |
| `research/packets/copias_filas/alcance.md` | `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` |
| `research/packets/copias_filas/informe.md` | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| `research/packets/copias_filas/verificar.py` | `aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4` |
| `research/packets/operador_filas/alcance.md` | `8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b` |
| `research/packets/operador_filas/informe.md` | `f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121` |
| `research/packets/operador_filas/verificar.py` | `1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1` |

Se ejecutaron los modos ordinario, optimizado, adversario y adversario optimizado de los ocho verificadores, incluido el [propio](verificar.py), con salidas concordantes y códigos 0 y 10 según el modo. Ejemplo de reproducción local desde la raíz de la copia.

~~~sh
f=research/packets/operador_suave
python3 "$f/verificar.py"
python3 -O "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK fases (1215, 1224, 8406) fibras (3030, 307, 2242, 10) contraste (76, 1068, 636) cuartas (107, 3324, 9, 98) filas 8022/10201,76091/75625,48083846/36372961 común (3, 961, 17, 58, 7) cola (81506, 220034)
VIOLATION: signo de la proyección 5/11 3 1 16/33
~~~

* Las 8.406 igualdades de medidas con fase se calculan reduciendo polinomios enteros por el polinomio ciclotómico correspondiente. Hay 1.224 cotejos de la proyección de masa y 3.030 ensayos de centros, con 307 empates al elegir la fracción próxima y 2.242 posiciones sin centro de la clase elegida. Diez familias de réplicas comprueban la omisión de un índice de (26).
* Se comparan las dos anchuras de (20) en 76 casos por enumeración de diferencias. Para (19) se rehacen las sumas sobre los numeradores como sumas de raíces de la unidad y se contrastan con las correlaciones entre fibras. En (29) se descartan nueve configuraciones con índices repetidos y se comprueban 3.324 relaciones no triviales de las 107 configuraciones restantes. En 98 de ellas se cumple la cota elegida de cuarta potencia. El ensayo adversario invierte el signo de $l_r$ y hace fallar la reducción del denominador.
* Las tres últimas amplitudes de fila de (30) se comprueban para tablas con peso uno hasta un corte entero y portadora $\theta=1/2$. Se comparan el plegado y el cálculo de las salidas directamente en el intervalo. Para (35) se usan pesos racionales de prueba, 961 diferencias conservadas, 17 exclusiones, 58 retardos compartidos y siete clases de anulación. Finalmente se ensaya el descarte por bloques de (37) sobre 81.506 listas que exceden el tope.
* La puerta local del programa pasó sin errores ni avisos, sin recibo en la copia de autor. Pasaron el control público y el de espacios en los cambios registrados y contra el archivo vacío para los dos archivos nuevos. Estos controles comprueban identidades y casos de prueba. No prueban las estimaciones asintóticas. No hay formalización nueva en Lean.

**Relevo.** Lectura independiente pendiente, en particular para la uniformidad de la mayoración (10) al variar $\theta$, el funcional de (16), la excepción uniforme en (24), la cancelación en (35), los límites en (37) y el argumento desde (38). No se ha reducido la cota general. La pregunta que subsiste después del ejemplo de una entrada común es (39) con recorte.
