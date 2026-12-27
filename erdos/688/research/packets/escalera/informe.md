# B-65 · Cincuenta rectángulos y una suma telescópica

Codex-escalera, 26 de diciembre de 2026. Argumento escrito para la integración del orquestador.

Con la hipótesis de cobertura de B-57 y para todo $n$ suficientemente grande, se pueden retirar primos de masa recíproca total hasta $1/5000$ y obtener al menos $n/10000$ aristas antes de podar, con productos a lo sumo $n^{87/100}$. Uso primos hasta $n^{51/100}$. No afirmo el corte individual $49/100$. La cota racional principal para la masa ordenada límite antes de retirar es $100/1521$. Basta una suma unidimensional y dos aplicaciones parametrizadas de Mertens para sus factores.

## Rectángulos

Sea $P(s,t)=\{p\text{ primo}:n^{s/\,1000}<p\le n^{t/\,1000}\}$ y sea $w$ la suma de recíprocos. Para $0\le k<50$ entero tomar

\[
 A_k=P(507-3k,510-3k),\qquad B_k=P(360,360+3k).
\]

El rectángulo de índice cero está vacío. Los primeros factores son disjuntos y los extremos superiores suman 870. En particular cada par ordenado aparece como mucho una vez. Si se numeran las celdas de abajo arriba del 1 al 50, la condición sobre sus índices es $i+j\le50$, simétrica. Se puede evitar formalizar esta simetría tomando como destino **todos** los pares ordenados de la banda con producto admisible e insertando la escalera por inclusión.

Mertens da para $S_n=\sum_{k<50}w(A_k)w(B_k)$ el límite

\[
 L=\sum_{k<50}\log\frac{170-k}{169-k}\log\frac{120+k}{120}.
\]

En la formalización se puede trabajar con $k$ convertido a real antes de restar, demostrar los dos límites con $k<50$ arbitrario y aplicar el límite de suma finita. Para $k=0$ basta el conjunto vacío si el lema exige extremos distintos. Otra opción es empezar en 1, con la misma primitiva. No se requiere uniformidad de Mertens en intervalos variables.

## Certificado mínimo

Para $t\ge1$, $\log t\ge2(t-1)/(t+1)$ porque la diferencia se anula en 1 y su derivada es $(t-1)^2/(t(t+1)^2)\ge0$. Escribir $x=339-2k$, $y=240+k$. Los factores se acotan inferiormente por $2/x$ y $2k/y$. La identidad

\[
 273^3-xy^2=(k-33)^2(753+2k)\ge0
\]

da $4k/(xy)\ge4ky/273^3$ al multiplicar por denominadores positivos. Es la desigualdad de las medias para $x,y,y$ de suma constante. Tomar

\[
 F(k)=k(k-1)(2k+719)/6,\qquad F(k+1)-F(k)=k(240+k).
\]

Por tanto

\[
 L\ge 4(F(50)-F(0))/273^3=100/1521.
\]

Ambas identidades son polinómicas sobre los reales. Bastan expansión, positividad, monotonía de suma y telescopado en un rango. Se evita desarrollar 50 fracciones.

**Mejora opcional.** El cuadrado $(273^2-xy)^2\ge0$ da

\[
 \frac1{xy}\ge\frac{2\cdot273^2-xy}{273^4}
 =\frac{273y+2(k-33)^2}{273^4}.
\]

Como $\sum_{k<50}k(k-33)^2=166600$, se gana $8\cdot166600/273^4$, llegando a más de $0.065986$. La primitiva para este momento es $[k(k-1)/2]^2-11k(k-1)(2k-1)+1089k(k-1)/2$ por diferencia directa. El resto de la prueba usa solo la cota mínima.

## Diagonal y presupuesto de B-57

Sea $W=w(P(360,510))$. Para $p=q$ la diagonal cuesta a lo sumo $n^{-9/25}W=o(1)$ porque cada primo entra a lo sumo una vez y $1/p<n^{-9/25}$. Los primos distintos de una misma celda sí cuentan. Al retirar primos de masa hasta $\eta=1/5000$ se pierden a lo sumo $2\eta W$ por unión sobre las coordenadas. Mertens da $W\to\log(17/12)\le5/12$ por $\log t\le t-1$. Para la familia $V$ de pares crecientes restantes con el corte de producto,

\[
 2\sum_{e\in V}1/Q_e\ge S_n-(n^{-9/25}+2\eta)W.
\]

El factor dos viene de las dos orientaciones del conjunto de destino sin diagonal. Por factorización única $|V|\le n^{87/100}$. Así el coste CRT $2|V|/n$ tiende a cero. La redundancia $R$ de B-57 se evalúa con todos los primos originales y satisface $R/n\le r+o(1)$, $r=\log(25/9)-1+1/50000$.

Para acotar $3r$ basta $t=10217/20000$. La suma $\sum_{j=0}^5 t^j/j!>5/3$ por cálculo racional, luego $\exp t>5/3$ y $3r<6516/100000$. La desigualdad finita $4m\ge M-3R$ de B-57 da

\[
 4m/n\ge 100/1521-1/6000-6516/100000+o(1)
 =31907/76050000+o(1)>4/10000
\]

eventualmente. Todos los errores son independientes de las clases y las retiradas. Si se desea grado mínimo, borrar vértices de grado menor que $10^{-6} n^{13/100}$ cuesta a lo sumo $10^{-6}n$ aristas. Con $N=|V_{\rm vivo}|\le n^{87/100}$, el grado medio supera eventualmente $434N^{1/7}$ porque $13/100>87/700$. Esta comparación numérica deja al orquestador la aplicación de GT con sus demás hipótesis. Ampliar la banda preserva el argumento de tres primos de B-57 porque el extremo inferior sigue siendo $9/25$.

## Calibración y reproducción

Para $N$ tramos de ancho $h=0.15/N$ y $a=0.36$, los factores son $\log((a+(N-k)h)/(a+(N-k-1)h))$ y $\log((a+kh)/a)$. Con $N=20$ incluso el límite completo es menor que $0.064639$, mientras $3r>0.064903$. Esto descarta esa escalera para el presupuesto indicado. No descarta otros recortes. Se usa $z=(t-1)/(t+1)$ y se encierra $\log t$ entre $2(z+z^3/3+z^5/5)$ y ese valor más $2z^7/(7(1-z^2))$ por la serie geométrica integrada, únicamente para la calibración y el contraste en Python.

Desde este directorio, `python3 verificar.py` dio `CONTROL_OK` y código 0. Con `--self-test` se exige a la cota superior de 20 tramos superar el umbral inferior, dando `VIOLATION:` y código 10. Se comprueban todos los índices de ambas escaleras y las orientaciones, diagonales y cinco retiradas sintéticas para 2, 3, 20 y 50 celdas. Las decisiones son racionales. Solo se redondea la salida visual.

El control finito no verifica las premisas asintóticas ni sustituye la revisión independiente. No se ejecutaron auditoría del proyecto, Lean, lean_gate ni revisión entre familias en esta subtarea. Siguen pendientes la integración y la exclusión del patrón. Las dos preguntas originales de Erdős 688 quedan abiertas aquí.
