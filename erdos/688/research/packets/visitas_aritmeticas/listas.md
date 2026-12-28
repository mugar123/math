# Síntesis de B y D · Predecir las clases de las otras dos familias

**Sesión 2. D, Codex.** Se combinan la [inversión de B](b/informe.md) y la distinción entre sitios y parejas de [D](d/informe.md). Para el presupuesto de clases uso la idea del cuadrado centrado de [B-196, §2](../choque_entre_bandas/informe.md). La cuenta se demuestra aquí. Es una condición necesaria.

## Resultado

Supongamos una sucesión que negase (L), en la notación de D §1. Con acceso a una muestra de solo $O((\log\log n)/\log n)$ de los primos de $P$ y sus clases, y $O(\log^3 n)$ consultas adicionales en $P$, se pueden formar listas $L_r$ de residuos simultáneamente para **todos** los primos $r\in T\cup S$, sin consultar las clases de $T$ ni las de $S$. Con probabilidad $1-o(1)$ sobre el muestreo se tiene

$$
 \sum_{r\in T\cup S}\frac{|L_r|}r\le\frac1{.65^2}+o(1).
 \tag{I}
$$

En cada una de $T,S$ por separado, la clase auténtica está en la lista salvo en una fracción $o(1)$ de la masa recíproca de esa familia. El tamaño medio con esta ponderación es $O(1)$ en $T$ y $O(\log n)$ en $S$. Esto no garantiza ese tamaño para cada primo ni predice una única clase.

## Construcción

Sea $a_n=s_P\to a=\log(369/368)>0$ y $d=D_P$. Para cada columna definimos
$$
 h_r(b)=\frac{r}{n a_n}\sum_{x\equiv b\ (r),\,1\le x\le n}d(x)1_{\{d(x)\le3\}}.
$$

Aplicar (B1)–(B4) de B con $K=2$. La muestra de Bernoulli se toma una vez en $P$. Al consultar la trayectoria de $p,r$, se omite $p$ de esa muestra. En la trayectoria, el grado verdadero de los otros primos de $P$ es $d-1$. Cada $p'\ne p$ aparece a lo sumo en un sitio de la trayectoria porque $pp'r>n$. Así los grados muestreados en sus sitios son independientes, con leyes binomiales de grados $d(x)-1$. El número de sitios sigue siendo $n/(pr)+O(1)\gg n^{.1335}$ y se toma una unión sobre un número polinómico de trayectorias. No se necesita independencia entre ellas. Para las consultas adicionales se hacen los sorteos independientes con reemplazo y pesos $1/(a_n p)$ de B. El promedio de los recuentos verdaderos normalizados en cada trayectoria es precisamente $h_r(b)$.

Se obtiene, con la probabilidad indicada, un estimador $\widehat h_r(b)$ de error a lo sumo $3/\log n$ simultáneamente en todas las columnas. Incluir en $L_r$ los residuos con $\widehat h_r(b)\le .05$. Para $n$ grande, $h_r(b)\le .1$ en las listas y $h_r(b)>.025$ fuera. En las clases verdaderas de $T$,
$$
 \sum_{d\le3}d D_T\le3W_{P\cup T}=o(n),
$$
porque con $d\ge1$ el exceso combinado es al menos $D_T$. En las clases verdaderas de $S$, por (D1),
$$
 \sum_{d\le3}d D_S\le3(F+Y/(K_i+1))=o(n/\log n).
$$
Al dividir cada cuenta por $n a_n$ se obtiene la suma ponderada de los $h_r$ auténticos de cada familia. La cota fuera de la lista demuestra la captura prometida. El corte $K_i$ de la sucesión no es el parámetro 2 del estimador.

## Coste total

Sea $G=(d-1)_+$ y $\mathbb E$ la media sobre $[1,n]$. Se tiene $\mathbb E G=o(1)$ por la pérdida inicial y $\mathbb E G^2\le\mathbb E d(d-1)\le a^2+o(1)$ por el resto chino. En cualquier columna de las listas, el grado medio escalado con $r/n$ es $a_n+O(r\#P/n)=a+o(1)$. La fracción de sitios ocupados, con el mismo factor, es a lo sumo $.1a_n+(a+o(1))/4$, separando los grados hasta tres de los demás. Por tanto la media escalada de $G$ allí es al menos $.65a-o(1)$.

Sea $M(x)$ el número de columnas de lista que aciertan en $x$ y $B=\sum_r|L_r|/r$. Hay a lo sumo $2n^{.4975}B$ columnas. Se tiene $\mathbb E M=B+O(n^{-.5025} B)$ y
$$
 \operatorname{Var} M\le (1+o(1))B+O(n^{-.005}B^2).
$$
En efecto, las columnas de un mismo primo son disjuntas y cada par de primos distintos cuesta a lo sumo un redondeo por pareja de columnas. Para $B>0$, Cauchy da
$$
 ((.65a-o(1))B)^2\le \operatorname{Cov}(G,M)^2
 \le (a^2+o(1))\operatorname{Var} M.
$$
Absorber el error cuadrático y dividir por $B$ da (I). El caso $B=0$ es inmediato. Dividir (I) por la masa de cada familia da los tamaños medios anunciados.

**Qué falta.** La aproximación ahorra información necesaria para localizar las opciones. No certifica que las listas sean incompatibles entre sí, ni que cada lista contenga pocas clases en sentido absoluto. Falta excluir una elección simultánea que conserve la pérdida pequeña y casi todos los cruces marcados.
