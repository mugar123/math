# D · Por qué bastaría un solo bloque en longitudes que son potencias de cinco

**B-379. Sesión del 28 de diciembre de 2026. Argumento escrito para revisión entre pares.** Base 3942057e286418fa33e8a103fe26bdd4561d9850. Estado 179, prioridades 16, catálogo previo 368. Usamos los parámetros del [ensayo](../../../../docs/estrategia-2026-12-28/ensayo.md) y la [cuenta de visitas de A](../a/informe.md).

**Conclusión condicional.** Para deducir una mejora estricta en $1/e$ basta resolver (B) del ensayo en el exponente exacto $t=0.4975$, solo para $n=5^j$ y para todas las sucesiones pertinentes de esas longitudes. No hay que demostrar otra estimación uniforme en el extremo inferior del bloque de primos. La clave es aplicar el resultado local en intervalos de distintas longitudes dentro del mismo intervalo grande. Esto no establece (B).

## 1. Qué bastaría probar

En $[1,n]$ tomamos una clase por primo de las familias

$$
 P(n)=(n^{.368},n^{.369}],\qquad T(n)=(n^{.490},n^{.493}],
 \qquad S(n)=(n^t,2n^t],\qquad t=.4975 .
$$

Todos los intervalos de primos son abiertos a la izquierda y cerrados a la derecha. Si $D_B$ es el número de aciertos de $B$ y $s_B=\sum_{p\in B}1/p$, sea $W_B=\sum_x(D_B(x)-1)_+$. Escribimos $W_0=W_{P(n)\cup T(n)}$. Para $K\ge2$ entero definimos

$$
 F_n=\sum_{1\le x\le n,\ D_{T(n)}(x)\le K}D_{P(n)}(x)D_{S(n)}(x).
$$

La hipótesis local suficiente, abierta, es la siguiente.

> **(L)** Hay constantes $K\ge2$, $\tau>0$, $c_0>0$ tales que, para todo $j$ suficientemente grande, en $n=5^j$, cualquier elección de las clases con $W_0\le\tau n$ satisface $F_n\ge c_0 n/\log n$. Se permiten todas las elecciones de las clases de $S(n)$.

Por [A, (2)](../a/informe.md), la versión firmada (B) a esas longitudes implica (L). Detallamos este paso porque afecta a la escala de los errores. Sea $M_n=n s_{P(n)}s_{S(n)}$ y $\Delta_n$ la diferencia entre $M_n$ y el máximo de la suma firmada del ensayo, para las clases ya dadas de $P(n),T(n)$. Para cada vector de clases de $S(n)$ se tiene

$$
 \Delta_n\le R_n+8F_n,\qquad
 R_n=\lfloor n^{.863}\rfloor s_{P(n)}s_{S(n)}+2\,\#P(n)\,\#S(n).
 \tag{D1}
$$

Para comprobar el factor ocho, una pareja aporta al menos $(n-\lfloor n^{.863}\rfloor)/(pr)-2$ enlaces en los tramos completos. En un tramo malo se cargan como máximo cuatro visitas a cada visita sin marca y se pierden a lo sumo dos enlaces por visita. Entre tramos buenos, cada enlace con una visita sin marca pierde a lo sumo dos unidades respecto a uno, pues la marca centrada tiene módulo a lo sumo uno. Cada visita sin marca puede intervenir en dos enlaces. Se carga por separado a visitas en tramos buenos y malos. El máximo de la puntuación solo disminuye el déficit.

Si (B) rige con $\theta_0>0$ para toda sucesión de potencias de cinco con $W_0/n\to0$, entonces para algún $\tau>0$ tenemos $\Delta_n\ge\theta_0 M_n/2$ siempre que $W_0\le\tau n$ y $j$ sea suficientemente grande. Si no, tomando $\tau=1/i$ y $j_i$ estrictamente creciente se contradiría (B). Aquí usamos

$$
 M_n\sim a\,\frac{\log 2}{t}\frac n{\log n},\qquad
 a=\log(369/368)>0,\qquad R_n=o(n/\log n)
$$

por Mertens y el teorema de los números primos aplicado a $(n^t,2n^t]$. Por tanto se admite, por ejemplo, $c_0=\theta_0 a\log 2/(32t)$. El supuesto solo secuencial no da un valor computable de $\tau$.

## 2. Cómo repetir la estimación sin cambiar el exponente del bloque

Sea $N$ grande y fijemos, **una sola vez**, todas las clases de las familias

$$
 P^+=(N^{.368\beta_-},N^{.369}],\quad
 \mathcal T=(N^{.490\beta_-},N^{.493}],\quad
 Q=(N^{.496},N^{.499}],\qquad
 \beta_-=.9998,\quad\beta_+=.9999 .
$$

Ponemos $\mathcal A=P^+\cup\mathcal T\cup Q$, $W=W_{\mathcal A}$ en $[1,N]$. Usaremos también la familia común más pequeña $T_*=(N^{.490},N^{.493\beta_-}]$. Conviene distinguir las dos familias intermedias. La grande controla el coste de todas las ventanas. La pequeña permite conservar las visitas sin marca al pasar al intervalo grande.

Sea $J_N=\{j\in\mathbb N:N^{\beta_-}\le5^j\le N^{\beta_+}\}$ y pongamos $n_j=5^j$. Se tienen simultáneamente, para todo $j\in J_N$,

$$
 P(n_j)\subseteq P^+,\qquad T_*\subseteq T(n_j)\subseteq\mathcal T,\qquad
 S(n_j)\subseteq Q .
 \tag{D2}
$$

Las dos primeras relaciones son directas de las cotas sobre $n_j$. La tercera usa $t\beta_-=.4974005>.496$ y $t\beta_+=.49745025<.499$, de modo que incluso $2N^{t\beta_+}\le N^{.499}$ para $N$ suficientemente grande. Todos los $S(n_j)$ son disjuntos porque $5^t>2$. El ancho de $T_*$ es positivo pues $.493\beta_-=.4929014>.490$. El exponente mínimo $.368\beta_-=.3679264$ supera $1/e$. Así la familia $\mathcal A$ está disponible en cualquier cobertura con corte suficientemente próximo a $1/e$. Las desigualdades se comprueban con enteros en [el control racional](control.py).

Para un $j$ fijo, dividir $[1,N]$ en intervalos completos de longitud $n_j$ y un resto más corto. Para una ventana $(h,h+n_j]$ trasladar **todas** las clases locales por $-h$. Así las visitas locales en $x$ son las visitas de las mismas etiquetas en $x+h$. El traslado es común a toda la ventana. La clase que se ve por un primo dado sigue siendo única. No se necesitan hipótesis de independencia entre ventanas, ni conservar los tramos auxiliares de la definición de $U$ al cambiar de tamaño.

La suma de los $W_0$ locales a esta longitud es a lo sumo $W$ por disjunción de las ventanas y monotonía en la familia. La longitud de las ventanas con $W_0>\tau n_j$ es por tanto a lo sumo $W/\tau$. Quedan ventanas buenas de longitud total al menos $N-N^{\beta_+}-W/\tau$. Si esa cota es negativa, sigue siendo válida. Por (L) aportan en conjunto al menos

$$
 \frac{c_0}{\log N}\left(N-N^{\beta_+}-W/\tau\right)
$$

visitas sin marca, pues $\log n_j\le\log N$. Toda visita $(p,r,x)$ local de este tipo produce una visita $(p,r,h+x)$ del recuento

$$
 F_*=\sum_{1\le y\le N,\ D_{T_*}(y)\le K}D_{P^+}(y)D_Q(y).
$$

En efecto, $D_{T_*}(h+x)\le D_{T(n_j)}(h+x)$ para las clases en el intervalo grande. El sentido de la inclusión es importante.

**No hay doble cobro.** La etiqueta $r$ determina el único $j$ que pudo aportar la visita, por disjunción de los $S(n_j)$. Fijado $j$, la posición $h+x$ determina la ventana y el índice $x$. El primo $p$ se conserva. Luego, con $b_N=c_0\,\#J_N/\log N$,

$$
 \frac{F_*}N\ge b_N\left(1-N^{\beta_+-1}-\frac W{\tau N}\right),\qquad
 b_N\longrightarrow b=\frac{c_0(\beta_+-\beta_-)}{\log 5}>0 .
 \tag{D3}
$$

Las ventanas de longitudes distintas sí pueden solaparse en posiciones. Lo inyectivo es el registro de **la pareja de primos y la posición**. No hemos sumado el desperdicio observado como si procediera de familias disjuntas.

## 3. Una sola cota superior para todas las ventanas

Para $S_*=P^+\cup Q$ ponemos $\mu_N=s_{S_*}/s_{T_*}$ y $m_N=\#S_*+\mu_N\#T_*$. Las masas tienden a constantes positivas por Mertens. En particular

$$
 \mu_N\to\mu_*=
 \frac{\log(.369/(.368\beta_-))+\log(.499/.496)}
      {\log(.493\beta_-/.490)} .
$$

Aplicar la versión de [A, (4)](../a/informe.md) procedente de la ronda 4 con universo $\mathcal A$, grupos $S_*,T_*$ y parejas $P^+,Q$. La cota es finita para cualesquiera familias de primos con $P^+$ disjunta de $Q$ y $s_{T_*}>0$. El error y el coeficiente son

$$
 4F_*\le m_N^2+(3+2\mu_N K)W,\qquad
 m_N^2=O(N^{.998})=o(N).
 \tag{D4}
$$

Esta es la parte aritmética que comprueba la declaración [unmarked_bound](lean.md) sobre las definiciones de clases del proyecto. Se usa **una vez en el intervalo grande**. No hay un coste $W$ por cada valor de $j$ en (D4).

Con (D3) se sigue

$$
 \left(3+2\mu_N K+4b_N/\tau\right)\frac WN
 \ \ge\ 4b_N(1-N^{\beta_+-1})-\frac{m_N^2}{N}.
$$

De aquí, uniformemente en todas las clases de $\mathcal A$,

$$
 W/N\ge \eta-o(1),\qquad
 \eta=\frac{4b}{3+2\mu_* K+4b/\tau}>0 .
 \tag{D5}
$$

Para cada $u$ fijo con $\exp(-1-\eta)<u<1/e$, las progresiones de todos los primos en $(N^u,N]$ suman a lo sumo $(-\log u+o(1))N$ incidencias por Mertens y $\pi(N)=o(N)$. Cubrir el intervalo exigiría al menos $N+W$ incidencias, por inclusión de $\mathcal A$ y monotonía del desperdicio. Como $-\log u<1+\eta$, esto es imposible para todo $N$ grande. El supremo del enunciado original satisface por tanto

$$
 \limsup_N\varepsilon_N\le\exp(-1-\eta)<1/e\qquad\text{bajo (L).}
 \tag{D6}
$$

## 4. Qué cambia respecto al diseño

El control de [A, §6](../a/informe.md) para una lista numerable asigna déficits abstractos de forma independiente a cada longitud. Aquí se usan las restricciones de la **misma** elección de clases a muchos intervalos. La aditividad en los primos por sí sola no habría bastado. El procedimiento tampoco extiende una tabla finita. Requiere (L) para todas las potencias de cinco suficientemente grandes y todos los residuos pertinentes, con las constantes indicadas.

El ensayo contemplaba obtener primero un ahorro en un bloque y luego estudiar si era uniforme para muchos otros. (D2)–(D6) eliminan esa segunda exigencia en esta aplicación. El resultado de la ronda 28 sobre el tamaño máximo de un ahorro **en un solo bloque a longitud fija** sigue intacto. Los cambios de longitud se hacen antes de combinar las cuentas y se preserva el paso a una franja fija en el intervalo grande.

La hipótesis (L) continúa abierta. Ni la suma con signos ni esta ampliación proporcionan el margen exigido por (L). La cifra $0.36$ y ambas preguntas del problema permanecen fuera del alcance incondicional de esta nota.
