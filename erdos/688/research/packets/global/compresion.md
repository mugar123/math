# Una familia de residuos con menos parámetros que el menor primo

Propuesta B-52, 25 de diciembre de 2026. Argumento escrito pendiente de revisión independiente. La premisa W para esta familia sigue abierta.

Fijemos $1/e<u<v<2/5$, por ejemplo $u=369/1000$, $v=37/100$. En la franja $n^u<p\le n^v$ sean $\mathcal P$ los primos y $M=|\mathcal P|$. Para $M\ge1$ definimos a continuación un conjunto $\mathcal C_n$ de perfiles de clases, generado por un algoritmo determinista de tiempo polinómico por palabra. Se cumple
$$
 \log |\mathcal C_n|\ll n^{6v-2}(\log n)^2,\qquad
 \min_{E\in\mathcal C_n}w_E\le 4 M^2/n+3w_*+O(\sqrt{w_*}),\tag{1}
$$
donde $w_E=W_E/n$ y $w_*$ es el mínimo sobre todos los perfiles.

Para los exponentes del ejemplo, se pasa de $\log \prod p\sim n^{0.37}$ a $O(n^{0.22}\log^2 n)$. Basta demostrar W para las salidas del algoritmo, con cualquier constante positiva. La implicación recíproca es trivial por inclusión. La reducción es del dominio cuantificado y tiene decodificación polinómica, sin una minimización implícita de W. Por sí sola no prueba una mejora en el exponente de Erdős.

## 1. Datos que se transmiten

Sea $D=\sum_{p\in\mathcal P}D_p$ el grado de un perfil arbitrario, con $D_p(x)=1_{x\equiv a_p\bmod p}$. Una fila es $R(q,b)=\{1\le x\le n:x\equiv b\bmod q\}$, para $q\in\mathcal P$, $0\le b<q$. Definamos
$$
 A(q,b)=\sum_{x\in R(q,b)}(D-D_q)(D-D_q-1).
$$
Una palabra contiene $k$ bloques de $m$ parejas ordenadas de etiquetas con sus residuos, permitiendo repeticiones,
$$
 m=\lceil4 M^6/n^2\rceil,\qquad k=2\lceil\log_2(2\textstyle\sum_{q\in\mathcal P}q)\rceil+1.
$$
Para cada fila y cada bloque se cuenta cuántas parejas $(p,r)$ tienen $p,r,q$ distintos y un encuentro de sus dos clases en la fila. Se multiplica la cuenta por $M^2/m$ y se toma la mediana de los $k$ resultados para obtener $\widehat A(q,b)$. Se admiten incluso palabras con residuos incoherentes, sin que haga falta usarlas en la prueba de existencia.

**Para cada D existe una palabra con**
$$
 \max_{q,b}|\widehat A(q,b)-A(q,b)|\le n/M.\tag{2}
$$
En efecto, tomamos en cada lugar dos primos uniformes independientes con reemplazo y sus residuos verdaderos, independientemente en toda la palabra. Como $p r q>n$, por CRT cada pareja admisible contribuye cero o uno. La probabilidad de contribuir uno es exactamente $A(q,b)/M^2$. La varianza del estimador por bloque es a lo sumo $M^4/(4m)$. Por Chebyshev la probabilidad de fallar en la fila es a lo sumo $1/16$. Para que falle la mediana deben fallar al menos $(k+1)/2$ bloques, con probabilidad a lo sumo $2^k16^{-(k+1)/2}<2^{-k}$. Se suma sobre las $\sum_q q$ filas. La longitud y el alfabeto de la palabra dan la cota de cardinal de (1).

## 2. Reconstrucción fraccionaria mediante un potencial cúbico

Escribimos $\langle f,g\rangle=n^{-1}\sum_{x=1}^n f(x)g(x)$ y $\mathbb E f=\langle f,1\rangle$. En cada primo $q$ usamos una distribución $z_{qb}$ sobre sus residuos. Sea $f(x)=\sum_q z_{q,x\bmod q}$. Conocida únicamente la palabra se considera
$$
 \Phi(z)=\mathbb E f^3/3-\frac1n\sum_{q,b}\widehat A(q,b)z_{qb}.
$$
Se empieza con todo el peso en el residuo cero. Se obtiene un vértice $y$ minimizando el producto escalar con el gradiente de $\Phi$ en $z$, es decir, eligiendo por primo el menor minimizante de $\sum_{x\in R(q,b)} f(x)^2-\widehat A(q,b)$. Si $\nabla\Phi(z)\cdot(z-y)\le1$, se guarda $z$. En otro caso se sustituye $z$ por $(1-\eta)z+\eta y$ con $\eta=1/(2M^3)$ y se repite.

La derivada segunda en el segmento es $2\mathbb E f_t(f_y-f)^2\le2M^3$, siendo $f_y$ el grado de $y$ y $f_t=(1-t)f+tf_y$. Cada actualización baja el potencial en más de $\eta-\eta^2M^3=\eta/2$. Como $-M^3/n\le\Phi\le M^3/3$, hay $O(M^6)$ pasos y el denominador de $z$ divide $(2M^3)^j$ tras $j$ pasos. Las operaciones y los bits usados son polinómicos en $n$. Al parar, la desigualdad del gradiente vale para todo vértice, incluido el perfil inicial desconocido de grado $D$.

Definamos las cotas CRT
$$
 a=\frac1n\sum_{p\ne r}\lfloor n/(pr)\rfloor,\quad
 B=\frac1n\sum_{p\ne r}\lceil n/(pr)\rceil,\quad
 S=\frac1n\sum_p\lceil n/p\rceil.
$$
Para cualquier perfil entero $E$, $a\le\mathbb E E(E-1)\le B$, $\mathbb E E\le S$ y $B-a\le M^2/n$. Para una palabra que cumple (2) afirmamos
$$
 \mathbb E (f-D)^2(f+D)\le C=3+3(S+B).\tag{3}
$$
Si $z^D$ es el vértice verdadero, el lado izquierdo es
$$
 \nabla\Phi(z)\cdot(z-z^D)+\frac1n\sum_{q,b}(\widehat A(q,b)-\sum_{x\in R(q,b)}D^2)(z_{qb}-z^D_{qb}).
$$
El primer término es a lo sumo uno. Reemplazar $\widehat A$ por $A$ cuesta a lo sumo dos por (2). El resto se acota usando la identidad
$$
 0\le D^2-(D-D_q)(D-D_q-1)=D+2D_q(D-1)\le3D.
$$
Solo hace falta retener el signo positivo del término con $z^D$ y se paga $3\mathbb E D^2\le3(S+B)$. Esto prueba (3). La exclusión de $q$ al muestrear es decisiva y su coste se controla sin conocer qué clases pertenecen al perfil original.

## 3. Redondeo mediante la redundancia

Para $h\ge0$ escribamos $g_h=(h-1)_+$ y $w_h=\mathbb E g_h$. La salida $E$ se forma eligiendo para cada $q$ el menor residuo que maximiza $\sum_{x\in R(q,b)} g_f(x)$. Las salidas de todas las palabras forman $\mathcal C_n$.

Como $g_D^2+g_D=D(D-1)$, por convexidad de $t\mapsto(t-1)_+^2+(t-1)_+$ y escribiendo $f$ como media de perfiles enteros, se tiene
$$
 \|g_f\|_2^2+w_f\le B,\quad a\le \|g_D\|_2^2+w_D\le B.
$$
Por Lipschitz y Cauchy con (3),
$$
 |\langle g_D-g_f,g_D\rangle|\le
 \sqrt{C\,\mathbb E[g_D^2/(D+f)]}\le\sqrt{C w_D},
$$
con cociente cero para $D+f=0$. Así, para $L=a-w_D-\sqrt{C w_D}$,
$$
 2L\le2\langle g_f,g_D\rangle\le 2B-w_f-w_D.
$$
Al maximizar se obtiene
$$
 2L\le 2\langle g_f,D\rangle\le2\langle g_f,E\rangle
 \le 2 w_f+\|g_f\|_2^2+\|g_E\|_2^2\le 2B+w_f-w_E.
$$
La penúltima desigualdad usa $E\le1+g_E$. Se elimina $w_f$ entre las dos cotas y resulta
$$
 \boxed{w_E\le4(B-a)+3w_D+4\sqrt{C w_D}.}\tag{4}
$$
Por Mertens $S+B=O_{u,v}(1)$. Aplicar (4) a un minimizante de $w_D$ prueba (1).

## 4. Ficha de la vía

1. **Obstáculos.** M1 no proporciona el operador de ternas $A(q,b)$ para todas las clases alternativas. M2 no controla la redundancia del perfil entero resultante al maximizar con $g_f$. M3 no determina con dos residuos la posición exacta del encuentro en cada fila. M4 no interviene. La prueba usa que una pareja especificada por dos etiquetas y dos residuos resuelve simultáneamente todas esas consultas por CRT. La sola unicidad de ternas en un modelo abstracto no codifica su incidencia en esos datos.
2. **Puente.** (1) reduce el dominio a todas las palabras breves de §1 con un decodificador explícito. Para comprobar un perfil no se optimiza W dentro de ninguna fibra. En el régimen del ejemplo, aun limitando a $O(n^{0.22}\log n)$ primos con cualquier elección de residuos, su masa recíproca tiende a cero. La compresión de una franja fija por otra de masa fija no llega a esa escala.
3. **Falsación.** Verificar (2) para muestras exactas, el signo de las correcciones en (3), la terminación y la transferencia (4) con aritmética racional. Contrastar con una clase desplazada donde usar solo el ancla cambia la respuesta de una terna.
4. **Escala.** La condición de ahorro frente al número de primos de la banda es $6v-2<v$, con umbral $v=2/5$. Para que el coste sea menor que el primo mínimo se pide además $6v-2<u$, como en el ejemplo. La prueba de (4) sigue siendo válida cuando se pierde ese ahorro. En tamaños pequeños $m$ puede ser uno, y el redondeo $B-a$ puede dominar. Los perfiles centrados, dos centros y clases no alineadas prueban distintas diagonales. No se infiere ninguna desigualdad uniforme para W de las pruebas locales.
5. **Medida.** La premisa W de H3 queda restringida de $\exp((1+o(1))n^v)$ perfiles a $\exp(O(n^{6v-2}\log^2 n))$ salidas. Es una reducción de dominio propuesta, no un descenso del número de premisas abiertas. La familia todavía es superpolinómica.
