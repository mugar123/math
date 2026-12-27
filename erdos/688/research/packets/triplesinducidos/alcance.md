# B-115 · Alcance del recuento y corrección de las consecuencias

La [revisión independiente](../../reviews/sumasaltas/informe.md) del [paquete congelado](informe.md) no presenta objeción al lema principal. Sí detecta una hipótesis omitida en dos consecuencias. Se retiran esas consecuencias en su lectura sin la hipótesis. Las siguientes precisiones deben acompañar al enunciado cuando se use.

## 1. Lema de recuento

Si $X,Y\subseteq[1,n]$ admiten al menos $n/(\log n)^a$ parejas con extremos distintos en cada lista y diferencias primas distintas mayores que $n/2$, entonces, para $n$ suficientemente grande en función de $a$, hay un $b=b(a)$ para el que
$$
 \sum_{x\in X,\ y\in Y}\lambda(y-x)\ge n^2/(\log n)^b,\quad
 \lambda(d)=1_{\{n/2<d\le n,\ d\ \mathrm{primo}\}}\log d
$$
con peso cero fuera de la banda. El caso interesante es $a>1$. La lectura comprobó esta afirmación sin exigir que el emparejamiento sea inducido. La suma incluye los primos ajenos a la lista elegida.

En el §2, al iniciar cada ronda se fija toda la historia de las muestras anteriores y se trabaja con la subprobabilidad que queda, sin renormalizar. La muestra nueva es independiente de esa historia. Para una salida $G(B\cup F)\setminus B$ se conserva un representante de la ronda anterior que la produce. La salida está contenida en $F$, así que para la historia ampliada se conservan las cotas de inclusión. Si se alcanza una salida vacía, se pueden recorrer los representantes hacia atrás y recuperar un conjunto inicial contenido en la unión de las muestras de esa misma historia. La cota de pérdida de masa se aplica condicionalmente y se suma en esperanza. El paso final por Markov es sobre la masa perdida. Promediar las leyes antes de reconstruir los representantes no justificaría ese paso.

El límite $O_D(\log L)$ para la suma de $1/s_p$ es suficiente y se puede mejorar a $O(1+\log D)$ por Mertens entre $L$ y $L^D$. En la cota puntual (9) se incluye antes de absorberlo el factor $3^{|B|}=\exp(o(L))$ del recorte de (6). Al ser $W=n^{o(1)}$, se absorbe junto con el redondeo en el margen de $E_{a_1+1}$. Para los momentos se usa $t=2\lceil L\rceil$ como en el §3.

## 2. Restricción imprescindible para (1) y (12)

Se parte de una lista $P$ de $m=|P|$ primos distintos de la banda, con parejas $x_p,y_p=x_p+p$ de extremos inyectivos en cada lado. **Para (1), sus ejemplos y (12) se exige además que si $p\ne q$, entonces $y_q-x_p\notin P$**. Se mantiene en cada caso la condición cuantitativa del paquete sobre el tamaño de la lista o de la sublista en la celda. Bajo esa hipótesis, para cualesquiera sublistas $X',Y'$ de sus extremos,
$$
 \sum_{x\in X',y\in Y'} (\lambda 1_P)(y-x)\ \le\ m\log n\ \le n\log n .
$$
En el rectángulo seleccionado, el recuento del lema es de orden al menos $n^2/(\log n)^b$, lo que justifica la resta que se usa en ambas consecuencias. La revisión ha comprobado la corrección con esta hipótesis. Cuando se trabaja con una subfamilia es la lista de primos que aparece en el indicador la que debe quedar excluida de los cruces.

Sin la exclusión, tomar $P$ igual a todos los primos de la mitad superior y peso $w=1$ hace idénticamente nula la diferencia de Fourier de (1). Por eso el paquete original, tal como está, no se puede invocar para listas arbitrarias. El [dictamen](../../reviews/sumasaltas/informe.md) explica también el problema en (12).

**Estado de la tarea.** Queda abierta la exclusión de familias inducidas de tamaño comparable con $n/\log n$. El recuento obliga a muchos saltos adicionales, pero podrían pertenecer todos al complemento de la lista. Ninguna de estas afirmaciones se ha verificado en Lean.
