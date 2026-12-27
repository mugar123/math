# B-128 · Cuánto se pierde al olvidar la posición dentro de una celda

Codex-Orca, 26 de diciembre de 2026. Argumento de autor y control finito. Sin revisión independiente ni comprobación Lean.

## Resultado y alcance

Hay una relajación entera que admite cobertura completa incluso con parte del segundo término positivo de UK. Conserva una única clase por primo para todas las ventanas, todas sus marcas con su orden y **las incidencias exactas de una proporción de primos que tiende a uno**. Para los demás permite mover cada marca una distancia polilogarítmica dentro de una celda fija. Todas las decisiones, incluidos los movimientos, se toman una sola vez en la recta original. La masa recíproca de los primos móviles tiende a uno. Esta salvedad es esencial.

Escribamos \(L=\log n\), \(C_*=0{,}148821703710\). Fijemos \(0\le e\xi<C_*\) y pongamos
\[
 c_n=1/e+\xi/L,\qquad y=n^{c_n},\qquad T=n\exp(-\kappa\sqrt L).
\]
Hay constantes \(\kappa,A>0\) dependientes solo del margen. Tomemos \(h=\lceil A^2L^2\rceil\) y cualquier entero \(1\le M\le L\). Dividimos cada clase módulo \(M\) en listas consecutivas de \(h\) términos, con una última lista posiblemente más corta. Llamaremos celdas a estas listas. Para todo \(n\) suficientemente grande se puede hacer lo siguiente.

* Escoger una clase real \(R_p\) en \([1,n]\) para cada primo \(y<p\le n\). Si \(p\ge T\), se mantiene intacta.
* Para cada \(p<T\) y cada celda, conservar exactamente el número de marcas de \(R_p\) en ella. Es cero o uno porque \(Mh<y\). Se permite elegir dónde queda la marca dentro de la celda. La fila resultante \(S_p\) es un conjunto de puntos enteros, con una biyección creciente desde \(R_p\) de desplazamiento a lo sumo \(D=M(h-1)\). Para los primos intactos escribimos \(S_p=R_p\).
* Conseguir \(\bigcup S_p=[1,n]\). La redundancia total es \(O(n/L)\), pues la cuenta total de marcas es a lo sumo \(n\sum 1/p+\pi(n)=n+O(n/L)\) por sumación parcial y el teorema de los primos. La proporción de etiquetas intactas tiende a uno por \(\pi(T)=o(\pi(n))\).

El mismo modelo admite la elección \(M=\operatorname{mcm}(1,\ldots,k)\) con el mayor \(k\) para el que ese mcm no supera \(L\). Así \(k\to\infty\). Los pasos fijos se tratan simultáneamente.

## Qué observan las ventanas

Sea \(W=\{a+dj:0\le j<m\}\subset[1,n]\), con \(d\mid M\). En coordenadas \(j\), la fase original es \((r_p-a)d^{-1}\bmod p\), donde \(r_p\) es el residuo elegido. Todos los movimientos preservan la clase módulo \(d\). Para cada primo móvil, el recuento en \(W\) cambia a lo sumo en dos respecto a su fase, ya que cada extremo puede cruzarlo a lo sumo una marca original situada a distancia \(\le D\), al ser \(2D<p\). En cualquier unión de celdas el cambio es exactamente cero por etiqueta. La suma de los errores absolutos sobre todas las etiquetas en **cada** ventana es a lo sumo \(2\pi(T)=o(n/L)\). Esto vale incluso si se elige la ventana después de ver la realización.

Para \(m\ge T\) solo se descartan etiquetas intactas al quitar \(p>m\). Cada una incide a lo sumo una vez, porque \(p\nmid d\) y la diferencia entre índices es menor que \(p\). Quedan a lo sumo \(\pi(n)-\pi(m)\) huecos. Para \(m=\lfloor\theta n\rfloor\), \(0<\theta\le1\) fijo, el exponente efectivo es \(\log y/\log m\to1/e\). Incluso la redundancia restringida es a lo sumo la global por monotonía punto a punto. En la hipótesis original de cobertura verdadera el mismo razonamiento sobre descartes vale sin movimientos, con redundancia global \(o(n)\) si solo se sabe que el exponente tiende a \(1/e\).

## Lema finito de elección conjunta

Para una asignación dada, sean \(U_B\) los sitios de una celda \(B\) sin marca intacta y \(N_B\) el número de marcas móviles originales en ella. El mínimo de huecos después de mover es exactamente
\[
 F=\sum_B (|U_B|-N_B)_+ . \tag{1}
\]
En efecto, cada marca sirve para un sitio. Se asignan marcas distintas a tantos sitios libres como se pueda, dejando las sobrantes en su posición original. No hay dos marcas de una misma etiqueta en una celda. Las asignaciones de celdas distintas se concatenan sin conflictos.

Damos un procedimiento determinista para escoger las fases. Se permiten temporalmente opciones de reserva para algunos primos intactos, que dejan la fila vacía hasta el final. Para cada primo damos pesos no negativos de suma uno a sus opciones. Sea \(w_p(x)\) la suma de pesos de las opciones que contienen \(x\), y \(r\) la suma de pesos de reserva sobre todos los primos. Definamos
\[
 z_B^0=\sum_{x\in B}\left(\prod_{p\text{ intacto}}(1-w_p(x))
             -\sum_{p\text{ móvil}}w_p(x)\right),\qquad
 K=\sum_p\lceil n/p\rceil.
\]
Si \(z_B^0\le0\) para toda celda y hay \(J\) celdas, existe una elección con \(R\) etiquetas reservadas y
\[
 F-R\le \frac{K}{2b}+\frac{Jb}{2}-r \qquad(b>0). \tag{2}
\]
Aquí \(F\) se mide antes de usar la reserva. Si \(F\le R\), cada hueco restante recibe un primo reservado distinto, eligiendo su clase por ese punto. Los demás reservados se asignan arbitrariamente.

**Prueba.** Fijamos las etiquetas una a una. En la fórmula de \(z_B^0\) sustituimos cada peso ya decidido por el indicador de la opción elegida y llamamos \(z_B\) al valor actual. Actualizamos de igual modo el total de reservas \(r'\). Consideramos
\[
 P=\frac1{2b}\sum_B(z_B-z_B^0)^2-r'.
\]
Al ensayar las opciones del siguiente primo con sus pesos, la media de cada \(z_B\) nuevo es el anterior por afinidad en esa fila, y lo mismo vale para \(r'\). La parte variable de \(z_B\) es menos la suma sobre marcas de la opción en \(B\) de coeficientes en \([0,1]\), iguales a uno en una fila móvil y al producto de los otros factores en una intacta. Hay a lo sumo una marca por celda. El cuadrado de esa suma no supera el número de marcas en ella. Por tanto la suma de las varianzas sobre las celdas es como máximo \(\lceil n/p\rceil\), sin condición de independencia entre celdas. La media del incremento de \(P\) no supera \(\lceil n/p\rceil/(2b)\). Elegimos una opción de incremento mínimo entre las de peso positivo. Sumando desde \(P=-r\) y usando al final
\[
 (z_B)_+\le |z_B-z_B^0|\le (z_B-z_B^0)^2/(2b)+b/2
\]
se obtiene (2). Los productos son una función auxiliar de los pesos. No se presupone ninguna ley de las fases de una cobertura hipotética.

## Aplicación con margen de segundo orden

Usamos la parte de [UK sobre la transferencia discreta](../fraccional/informe.md#paso-uniforme-a-las-clases-discretas), con el [alcance revisado](../fraccional/alcance.md). En su construcción \(\delta=1/1920\), las filas por debajo de \(\delta n\) son uniformes y los pesos de las filas desde \(\delta n\) aportan en cada sitio al menos \(B_0/L\) para cualquier constante fija
\[
 \log(1/\delta)+e\xi<B_0<\log(1/\delta)+C_*,
\]
para \(n\) suficientemente grande. Esto se obtiene restando la contribución uniforme dada en UK de su cota inferior para la construcción. Elegimos \(0<\rho<1\) y \(\kappa>0\) tan pequeños que
\[
 (1-\rho)B_0>\log(1/\delta)+e\xi+\kappa^2/2 .
\]
En cada fila desde \(\delta n\) multiplicamos los pesos por \(1-\rho\) y damos \(\rho\) a la reserva. Para las demás mantenemos los pesos uniformes. Escribamos \(s=\sum_{y<p<T}1/p\), \(t=\sum_{T\le p<\delta n}1/p\), \(v=t+(1-\rho)B_0/L\). Por la misma sumación parcial de UK,
\[
 s+t=1-\frac{e\xi+\log(1/\delta)}L+O(L^{-2}),\qquad
 t=\log\frac{L+\log\delta}{L-\kappa\sqrt L}+O(L^{-2})
   =\frac\kappa{\sqrt L}+O(L^{-1}).
\]
El producto de la previsión inicial en cualquier sitio es a lo sumo \(e^{-v}\le 1-v+v^2/2\). Así
\[
 e^{-v}-s\le
 \frac{e\xi+\log(1/\delta)-(1-\rho)B_0+\kappa^2/2+o(1)}L<0 .
\]
Esto verifica la condición de (2), incluso ante cargas grandes y desiguales en las filas superiores. Además \(r\sim\rho(1-\delta)n/L\), \(K\le2n\) para \(n\) grande y \(J\le n/h+M\le2n/h\). Con \(b=\sqrt h\), el coste positivo de (2) es a lo sumo \(2n/\sqrt h\). Basta \(A>2/[\rho(1-\delta)]\). Queda probada la cobertura del modelo.

## La condición que se pierde

Se puede medir exactamente la información adicional necesaria para esta partición. En las **clases verdaderas** de una asignación final, sea \(H_B\) el número de huecos y \(E_B\) la suma de \((\text{grado}-1)_+\) en la celda. Sea \(E_B^a\) el mismo exceso contando solo las intactas. Por contabilidad de marcas,
\[
 |U_B|-N_B=H_B-(E_B-E_B^a),\qquad
 H=F+\sum_B\min\{H_B,E_B-E_B^a\}. \tag{3}
\]
La segunda suma cuenta los huecos que se podrían reparar con excesos móviles de la misma celda. Para una pérdida lineal uniforme en el corte considerado es necesario y suficiente que existan \(\eta,\gamma>0\) tales que, para toda asignación con \(F\le\eta n\), la segunda suma sea al menos \(\gamma n\) para todo \(n\) grande. En un sentido basta tomar la mitad de la pérdida como ambas constantes. En el otro se usa el mínimo de ambas. La construcción garantiza que la rama \(F=0\) no es vacía. Esta equivalencia identifica el coste omitido, sin dar una cota para él.

En particular, los datos de las fases originales siguen disponibles, pero el modelo deja de exigir que el sitio cubierto sea precisamente el de la marca. Exigir en cada bloque de longitud \(p\) exactamente una marca de la fila \(p\) ya recupera la periodicidad al restar dos bloques consecutivos. Tampoco se preservan los encuentros por el teorema chino del resto. Frente al [antecedente M3](../../../concentracion/ronda7/anclas.md), se controla a escala polilogarítmica el desplazamiento individual y se inmoviliza toda la cola desde \(T\), a cambio de perder las condiciones conjuntas de intersección. No se excluye una prueba que use esas condiciones, ni se mejora la cota original o se aplica UR a conjuntos movidos.

## Control reproducible

En esta carpeta, ejecutar `python3 verificar.py` y `python3 verificar.py --self-test`. Para \(n=19\) y los primos impares hasta 19 el control enumera las uniones posibles, con máximo real 18. Las fases enteras representadas por \((1,1,1,1,5,2,9)\) en orden creciente permiten cubrir 19 moviendo únicamente las marcas del 3 dentro de parejas de igual paridad. Se comprueban las 290 ventanas de pasos 1 y 2, con el control de descartes para longitudes desde 3. El ejemplo pequeño usa desplazamiento 2, sin requerir \(2D<p\). En él se coteja directamente la cota de borde. La prueba negativa baja a 1 el desplazamiento permitido y detecta el traslado de 1 a 3.

El control del potencial recorre todas las opciones de 5 y 7 intactos y 3 móvil, con reserva de peso un tercio en 7, para \(n\in\{7,11,19,31\}\) y \(M,h\in\{1,2\}\). Comprueba la media y la cota del incremento cuadrático en cada nodo, y (1) y (3) al final. También prueba la identidad de cancelación para dos saldos enteros entre −20 y 20. Son controles finitos, sin certificación computacional del límite ni nueva auditoría de UK.
