# B-72 · Predicción de traslaciones en filas completas

Codex-adversaria, 26 de diciembre de 2026. Argumento escrito para revisión. No encontré una sucesión con soporte sublineal. La barrera siguiente permite dos opciones por bloque, con centros y tamaños de bloque arbitrarios. Incluye elecciones adaptativas y no necesita que las opciones de distintos bloques sean independientes.

## Resultado

Sean P y Q las bandas de la ficha, de exponentes fijos $1/e<u<v<s<t<1/2$. Escribo $d_T(x)$ para el número de aciertos de los primos de T, uno por primo con su clase fija, $m_T=\sum_{p\in T}1/p$, $g_T=(d_T-1)_+$ y $w_T=n^{-1}\sum_{x=1}^n g_T(x)$. Sean
$$
 S=\{1\le x\le n:d_P(x)d_Q(x)>0\},\qquad \sigma=|S|/n.
$$
Para estas dos bandas se cumple uniformemente
$$
 \sigma\le w_{P\cup Q}=w_P+w_Q+\sigma\ll\sqrt\sigma+n^{2t-1}. \tag{1}
$$
Por tanto el soporte sublineal fuerza también redundancia sublineal **dentro de las dos bandas**. Esto no controla la redundancia total de todos los primos admisibles. Incluso se pueden añadir clases con pérdida lineal en una franja disjunta inferior a la raíz, tomando el residuo cero en todos sus primos. Fuera de cero no hay tres aciertos de esa franja porque $3u>1$ si se elige entre v y s. Cada par aporta entonces redundancia distinta y la suma es lineal por el recuento de abajo. Tampoco bastaría un ejemplo para unas bandas para descartar otras.

Partamos Q en una semilla R y el resto B, con $\alpha=m_R\ge\alpha_0>0$. Por ejemplo se corta en el exponente $(s+t)/2$. Se fijan libremente las clases de R. El predictor para cada $q\in B$ elige en el menú ofrecido la clase de mayor puntuación
$$
 H_q(b)=\frac q{n\alpha}\sum_{1\le x\le n,\ x\equiv b\pmod q}g_R(x),
$$
con desempate por menor representante. Sean $K=\lceil16/\alpha_0\rceil$, $\gamma=1/(4K^2)$. Supongo $0<\alpha_0<1$. Si la clase real está en cada menú y todas las diferencias orientadas de opciones distintas de cada menú se representan módulo q por elementos de un conjunto común $D\subset\mathbb Z$ con $0<|h|\le\gamma n/8$, entonces la masa M de primos de B donde la elección real difiere del predictor cumple
$$
 M\le C_{\alpha_0}|D|w_Q,\qquad
 \sigma\ge \left(c\,M/|D|-C n^{2t-1}\right)_+^2\quad(D\ne\varnothing). \tag{2}
$$
Las constantes de la segunda desigualdad dependen de las bandas y de $\alpha_0$. Se permite cambiar R, las clases, D y los menús con n. Los menús pueden depender de todas las clases. El lado P es enteramente libre. En particular para un alfabeto finito de traslaciones y una proporción armónica fija de desaciertos queda soporte lineal. La desigualdad es determinista, incluso si se eligen todas las clases de P después de ver Q.

El mecanismo de puntuación y la comparación de traslaciones se inspiran en [listas](../../../concentracion/ronda3/listas.md) y [afinidad](../../../concentracion/ronda5/afinidad.md). Aquí se prueba desde cero la versión cuantitativa con coste lineal en $w_Q$, a partir únicamente del soporte de dos bandas, y se aplica a la elección de bloques. No se usa un supuesto de cobertura.

## 1. Recuentos y transferencia

Uso $\langle f,g\rangle=n^{-1}\sum_x f(x)g(x)$ con extensión por cero desde $[1,n]$ salvo indicación contraria. Para justificar las masas, sea $\Lambda(p^k)=\log p$ en potencias de primos y cero en los demás enteros positivos. La suma de $\Lambda$ en $(m,2m]$ es a lo sumo $\log\binom{2m}m\le2m\log2$ porque cada potencia allí aporta una unidad a la valoración correspondiente del binomio por la fórmula de los factoriales. Sumando en potencias de dos resulta $\sum_{j\le X}\Lambda(j)=O(X)$. Al contar factores de $\lfloor X\rfloor!$ se obtiene $\sum_{j\le X}\Lambda(j)/j=\log X+O(1)$ por comparación integral de la suma de logaritmos. Las potencias con exponente al menos dos aportan $O(1)$ por convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$. Sumación parcial con $1/\log x$ en $(n^a,n^b]$ da $\log(b/a)+O_a(1/\log n)$ para la masa de primos, si $0<a<b$ son fijos.

Pongo $\rho=n^{2t-1}$. Para dos primos distintos de las bandas, el resto chino da una clase de paso pr, por lo que su cuenta en cualquier intervalo de longitud entera L difiere de $L/(pr)$ en a lo sumo uno. En particular cada fila completa tiene al menos $n^{1-v-t}-1$ términos. Para T y U disjuntos el error del producto normalizado en $[1,n]$ es a lo sumo $\rho m_Tm_U$, pues $|T|\le n^t m_T$. Para $a=m_T$ se tiene
$$
 a^2(1-\rho)-a n^{-u}\le \|g_T\|^2+w_T
 =\langle d_T,d_T-1\rangle\le a^2(1+\rho).
 \tag{3}
$$
Se suman pares ordenados distintos, descontando $\sum p^{-2}\le a n^{-u}$. Así $\|d_T\|=O(1)$ por la cuenta de primeras incidencias.

Si $a=m_P,b=m_Q$, el producto $d_Pd_Q-g_Pg_Q$ es cero fuera de S y vale $d_P+d_Q-1$ dentro. Cauchy da
$\langle g_P,g_Q\rangle\ge ab(1-\rho)-O(\sqrt\sigma)$.
La no negatividad de $\|g_P/a-g_Q/b\|^2$ y (3) implican $w_P/a^2+w_Q/b^2\le4\rho+O(\sqrt\sigma)$, pues ambas masas están separadas de cero. La identidad puntual para $g_{P\cup Q}$ da (1). Recortar las filas a bloques cortos invalidaría la cuenta del producto usada aquí. No se presupone la barrera de B-68.

## 2. La semilla no puede repetirse por traslación

Sea $w=w_Q$, $f=g_R/\alpha$. Basta tratar w menor que una constante positiva suficientemente pequeña en función de $\alpha_0$, pues para w mayor se aumenta C en (2) usando $m_B\le1$ para n grande. Por (3)
$$
 1-\rho-n^{-u}/\alpha-w/\alpha^2\le\|f\|^2\le1+\rho.
$$
Para $0<|h|\le\gamma n/8$ demuestro $C_h=\langle f,f(\cdot+h)\rangle\le1-\gamma$. Sea $F=\sum_{i=0}^{K-1} f(\cdot+ih)$ y J el menor intervalo entero que contiene las K traslaciones del intervalo original. En J sea L la suma de los K grados $d_R(x+ih)$ evaluados mediante congruencias en toda la recta. Se cumple $L/\alpha\ge F$ y
$$
 F^2\le (L/\alpha-K)^2+2KF.
$$
En efecto si $F\le K$ basta el segundo término y si $F>K$ se compara con $(F-K)^2$.

Para un mismo primo las K clases desplazadas son disjuntas salvo si divide h, pues $p>K$. Los divisores primos de h en R son a lo sumo dos ya que $|h|<n$ y $3u>1$. Sus términos cruzados extra cuestan a lo sumo $2K^2(|J|n^{-u}/n+1/n)$. Los demás pares de primos distintos se cuentan por resto chino y la diagonal por clases individuales. Expandiendo el cuadrado, con $j=|J|/n$, se obtiene
$$
 \frac1n\sum_J (L-K\alpha)^2
 \le jK\alpha+(1+2K\alpha)K^2\rho+2K^2(jn^{-u}+1/n).
$$
En esta cota se usó $|R|\le n^t$ para el error cuadrático y $K|R|/n\le K\rho$ para la media. En consecuencia
$$
 \|F\|^2/K^2\le j/(K\alpha)+2w/\alpha+o(1)<1/4
$$
para w pequeño y n grande, ya que $j\le 1+K\gamma/8$. El error es uniforme. Por otro lado, la suma de cuadrados de las diferencias entre pares de copias es $K^2\|f\|^2-\|F\|^2$. La distancia de dos copias está acotada por K veces la de copias vecinas, por telescopado en la recta. Así
$$
 \|F\|^2/K^2\ge\|f\|^2-K^2(\|f\|^2-C_h).
$$
Si $C_h>1-\gamma$, el lado derecho es al menos $3/4-O_{\alpha_0}(w)-o(1)$, contradicción. El tratamiento de los divisores de h permite incluso traslaciones elegidas tras ver la semilla.

## 3. Coste de equivocarse

Para $A\subset B$ de masa a se cumple
$$
 \langle g_R,g_A\rangle\ge\alpha a(1-\rho)-w.
$$
En efecto la diferencia respecto al producto de grados es a lo sumo $g_Q$ punto a punto. Por (3),
$$
 \|g_A-af\|^2\le4a^2\rho+2aw/\alpha. \tag{4}
$$
Fijemos h y reunamos en A los primos para los que $H_q(b_q+h)\ge H_q(b_q)$, donde $b_q$ es la clase real. La suma de puntuaciones reales con pesos $1/q$ es $\langle d_A,f\rangle\ge a(1-\rho)-w/\alpha$. La suma desplazada es a lo sumo
$$
 a C_h+\sqrt{1+\rho}\sqrt{4a^2\rho+2aw/\alpha}
 +w/\alpha+a(|h|/n+\rho). \tag{5}
$$
En la parte con $x-h\in[1,n]$ se calcula $\langle d_A,f(\cdot+h)\rangle$. La parte de $d_A-g_A$ cuesta a lo sumo $w/\alpha$ por la primera masa de f. Para el resto se usa (4) y Cauchy. En el borde con $x-h$ fuera se mayora f por $d_R/\alpha$ y se cuentan pares de clases trasladadas en un intervalo de longitud $|h|$.

Comparando, para n grande con $2\rho+3\sqrt\rho\le\gamma/4$ resulta
$$
 a\gamma/2\le 2w/\alpha+2\sqrt{aw/\alpha}.
$$
Así $a\le64w/(\alpha\gamma^2)$, pues con a mayor ambos términos sumarían menos de $a\gamma/2$. Cada desacierto se carga a algún h de D. Sumando y aplicando (1) se obtiene (2).

## 4. Construcción por bloques y prueba en sentido contrario

Una tentativa consiste en conservar un centro o patrón de residuos arbitrario en cada bloque y escoger una cifra que traslade todo el bloque para apilar los encuentros. Para concretar, tras fijar R se divide B en bloques $B_j$ de masas $b_j$ con $\sum b_j=b\ge b_0>0$. En cada bloque se ofrecen el patrón $c_q$ y el patrón $c_q+h$ con un mismo $0<|h|\le\gamma n/8$. Se pueden retirar antes los primos que dividen h, de masa $o(1)$, dejando sus clases libres. Los centros $c_q$ pueden cambiar con q y depender de todo el historial anterior. La elección por bloque es una sola y se fija antes de pasar al siguiente. Nada obliga a usar primos consecutivos.

* **Ensayo adversario determinista.** En cada bloque, una de las dos cifras discrepa del predictor en masa al menos $b_j/2$, ya que los dos costes suman $b_j$. Escogiéndola siempre se fuerza soporte lineal por (2), para todo P. En cambio, para intentar concentrar hay que escoger la cifra que coincide con la mayoría ponderada de predicciones salvo en bloques de masa total $O(w_Q)$. Incluso el total de los costes de las minorías tiene que ser $O(w_Q)$. Esto último se comprueba antes de elegir en cada bloque y se aplica también con centros constantes por bloque.
* **Cifras aleatorias con sesgo adaptativo.** Si condicionada al pasado y a los dos patrones cada opción tiene probabilidad al menos $\eta>0$, el coste $X_j$ del bloque tiene esperanza condicional al menos $\eta b_j$. Para una partición fija, los incrementos $X_j-\mathbb E(X_j\mid\text{pasado y oferta})$ son ortogonales dos a dos, pues al condicionar el posterior los anteriores son conocidos. Su suma tiene segundo momento a lo sumo $\sum b_j^2$. Por tanto $\Pr(M<\eta b/2)\le4\sum b_j^2/(\eta b)^2$. Si $\max b_j=o(1)$, con probabilidad tendiendo a uno el soporte es al menos $\delta n$ simultáneamente para todas las elecciones de P, con $\delta>0$ fija. El mismo cálculo sirve para un conjunto fijo de cifras con diferencias en D de cardinal acotado y probabilidad máxima $1-\eta$, si las clases ofrecidas son distintas para cada q. Esta conclusión no excluye una semilla excepcional de las cifras.
* **Dos perfiles extremos.** Supóngase que dos perfiles de Q tienen $w_Q=o(1)$ cada uno. Si sus clases difieren en una traslación común $h_1=o(n)$ en una semilla de masa separada de cero, no pueden diferir en otra $h_2=o(n)$ distinta sobre masa separada de cero. En efecto, se traslada el primer perfil entero por $h_1$. La redundancia normalizada adicional es $O(|h_1|/n+\rho)$, contando pares de etiquetas en el intervalo añadido, pues el exceso está dominado por los pares. Queda una semilla idéntica en ambos perfiles. En cada primo de la segunda parte con clases distintas se ofrecen esas dos clases al mismo predictor, con $D=\{\pm(h_2-h_1)\}$. Uno de los dos perfiles falla allí. Por (2) la masa es $o(1)$, y los divisores de la diferencia pesan $o(1)$. En particular, para patrones de base fijados de antemano y un alfabeto de tamaño acotado con traslaciones $o(n)$, dos perfiles concentrados solo pueden diferir en una traslación global salvo masa $o(1)$. Se toma como $h_1$ la diferencia más frecuente en masa y se suman las restantes, en número acotado.

El último argumento explica la salvedad de la traslación global. Trasladar juntos P y Q por $o(n)$ altera el tamaño del soporte en $o(n)$ por el intervalo de borde. No habría unicidad absoluta de los orígenes.

**Límite lógico.** El predictor se puede obedecer siempre si se elige libremente por primo. Por ejemplo, con la semilla a cero y menús $\{0,1\}$ se puede elegir en B el máximo en todos los primos. Entonces $M=0$, pero $w_R$ es asintóticamente $\alpha^2/2$ salvo $o(1)$ por ausencia de tres aciertos y recuento de pares. Por (1) el soporte sigue siendo lineal. Así la condición necesaria no es suficiente. Si se usan muchas traslaciones diferentes por bloque, la suma sobre D puede ser vacua. No he excluido que una elección coherente con los máximos y una semilla de redundancia pequeña den un contraejemplo. Las afirmaciones no resuelven W ni las preguntas originales.

## 5. Control finito

En este directorio, con Python 3 y sin dependencias, se ejecutan `python3 -B verificar.py` y `python3 -B verificar.py --self-test`. Se toma $n=251$, P con el primo 3 de clase cero, R con 5 de clase uno y 7 libre, B con 11 y 13 libres. Se recorren los $7\cdot11\cdot13=1001$ perfiles y $h=1,2$. El ensayo usa K igual a tres para probar las identidades de traslación, sin exigir la brecha asintótica. Comprueba el soporte por dos recorridos, la desigualdad de transferencia para Q, el telescopado, la varianza, (4) y los términos de (5) antes de sustituir la correlación. Son ejemplos aritméticos pequeños, sin inferencia sobre bandas asintóticas. No se ha ejecutado Lean ni revisión entre familias.

* Normal, código 0, menos de 0,5 segundos en el control local. `CONTROL_OK perfiles=1001 alternativas_no_peores=2904 borde=48`.
* Se impone indebidamente borde cero, código 10. `VIOLATION: borde suprimido clases=(0, 1, 1, 0, 0) h=1 pérdida=2`.
