# Dictamen de lectura independiente

La huella SHA-256 de `tipos.txt` coincide con la indicada, `d0eab1157e83588193d6529782ace5b9287b8197a4faf31b5782a301b4255de1`. Esta lectura se limita a las definiciones y a los tipos declarados. No verifica las pruebas.

## Notación y significado de la hipótesis común

Para \(n\ge 1\) escribo \(X_n=\{1,\ldots,n\}\), \(h_n=(\log n)/n\) y
\[
B_n(u,v)=\{p\text{ primo}\mid n^u<p\le n^v\}.
\]
Los pisos naturales de `band` dan exactamente esos extremos, abierto abajo y cerrado arriba. En particular \(B_n(a,1)\) termina en \(n\). Todas las afirmaciones eventuales permiten restringirse a \(n\ge 2\).

Una función \(f\colon\mathbb N\to\mathbb N\) elige la clase de \(f(p)\) módulo cada primo \(p\). No se exige \(f(p)<p\). Escribo
\[
U(X,P,f)=\{x\in X\mid \forall p\in P,\ f(p)\not\equiv x\pmod p\},
\qquad L_n(a,f)=h_n\,|U(X_n,B_n(a,1),f)|.
\]
Así, `loss n a f` es \(L_n(a,f)\) y `Few n a C` significa \(\exists f,\ L_n(a,f)\le C\). Para \(n\ge2\) esto permite hasta \(Cn/\log n\) enteros sin cubrir. La constante \(C\) no es una proporción de \(X_n\).

Para \(k\in\mathbb N\) defino
\[
T_{n,k}=\{q\text{ primo}\mid n/(k+2)<q\le n/(k+1)\},\qquad
A_{n,f}(q)=\{x\in X_n\mid f(q)\equiv x\pmod q\}.
\]
El conjunto \(T_{n,k}\) corresponde a `layer n k`. Para \(P=B_n(b,a)\), sea
\[
R_k(g)=\#\{q\in T_{n,k}\mid U(A_{n,f}(q),P,g)=\varnothing\}.
\]
Se cuenta un primo \(q\) si todos los puntos de su clase elegida por \(f\) quedan cubiertos por \(g\) usando \(P\). El primo de \(P\) que cubre cada punto puede variar. Se cuentan primos \(q\), no puntos.

La hipótesis `Estimates a b s` significa que para todo \(K\in\mathbb N\) y todo real \(e>0\) existe un umbral \(N\) tal que para todo natural \(n\ge N\) y toda función \(f\colon\mathbb N\to\mathbb N\) existe una distribución finita \(D\) sobre funciones \(g\colon\mathbb N\to\mathbb N\) que cumple simultáneamente
\[
\begin{aligned}
&\forall x\in X_n,\qquad
 \Pr_D[x\in U(X_n,P,g)]\le s+e,\\
&\forall k<K,\qquad
 \left(\frac1{k+1}-\frac1{k+2}\right)(1-s)^{k+2}
 \le h_n\,\mathbb E_D[R_k(g)]+e .
\end{aligned}
\]
La distribución tiene una lista no vacía de opciones con pesos reales no negativos de suma uno. Puede depender de \(K,e,n,f\) y de los parámetros fijos. El umbral puede depender de \(K,e,a,b,s\), pero es uniforme en \(f\). Se usa la misma distribución para todos los puntos y todas las capas solicitadas. Las cotas son sobre promedios y no exigen que una sola opción cumpla todas las cotas por separado. Tampoco se presupone independencia entre primos. \(K\) se fija antes de tomar \(n\) grande.

## Primer teorema, `full_bound`

Para cualesquiera reales \(b<a<1\) y \(0<s<1\) que satisfagan `Estimates a b s`, y para cada real fijo \(d>0\), existe \(N\) tal que
\[
\forall n\in\mathbb N,\ n\ge N\ \Longrightarrow\
\forall f\colon\mathbb N\to\mathbb N,\ 
\exists g\colon\mathbb N\to\mathbb N,\quad
L_n(b,g)\le
\max\{0,(s+d)L_n(a,f)-(1-s+s\log s)+d\}.
\]
El umbral puede depender de los parámetros fijos y de \(d\), y precede a la elección de \(f\). El testigo \(g\) puede depender de \(n,f\). No se pide que conserve las clases de \(f\) en los primos comunes. El tipo tampoco exige \(b>0\).

El cambio de \(a\) a \(b\) baja el umbral de primos y amplía la banda disponible con \(n^b<p\le n^a\). La pérdida de entrada es la de la función dada, sin ninguna cota previa. El máximo con cero abarca la expresión completa, incluido el último \(+d\). Si esa expresión es no positiva, para \(n\ge2\) la pérdida de salida debe ser cero y se obtiene cobertura total. En general solo se concluye la cota. El tipo no permite sustituir \(d\) por cero ni garantiza un mismo umbral para todo \(d>0\).

## Segundo teorema, `exact_transfer`

Para todo real \(s\le 4954589/10000000\) que satisfaga `Estimates (9/25) (9/50) s`, existe \(N\) tal que, para cada natural \(n\ge N\), se cumple la implicación
\[
\begin{aligned}
&\left(\exists f\colon\mathbb N\to\mathbb N,\quad
L_n(9/25,f)\le 316060/1000000\right)\\
&\quad\Longrightarrow
\left(\exists g\colon\mathbb N\to\mathbb N,\quad
\forall m\in X_n,\ \exists p\text{ primo},\
n^{9/50}<p\le n\ \land\ g(p)\equiv m\pmod p\right).
\end{aligned}
\]
Los cocientes son reales exactos. El umbral puede depender de \(s\). Se pasa de cobertura parcial con exponente \(0.36\) a cobertura completa con exponente \(0.18\) para el mismo \(n\). Una sola función \(g\) sirve para todos los \(m\) de ese \(n\), mientras que \(p\) puede depender de \(m\). No se exige una función común para todos los \(n\).

La desigualdad sobre \(s\) incluye el extremo \(0.4954589\). El tipo no impone explícitamente \(0<s\), a diferencia del primero. La primera cota de `Estimates` excluye por sí sola \(s<0\), pues para \(0<e<-s\) exigiría una probabilidad negativa como cota superior. No hace falta suponer positividad estricta para leer el segundo enunciado.

La implicación está dentro de «para todo \(n\) suficientemente grande». Se aplica individualmente en los \(n\) que cumplen el antecedente, incluso si solo forman una subsucesión. Ninguno de los dos tipos establece la hipótesis `Estimates` ni garantiza por sí solo el antecedente numérico del segundo. Para deducir de esta transferencia la cobertura completa para todo \(n\) suficientemente grande, habría que justificar también esas premisas.
