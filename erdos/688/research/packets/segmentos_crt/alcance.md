# B-260 · Sumas de segmentos de dos parejas disjuntas en una raíz

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_segmentos/informe.md) se admite como prueba escrita el [informe](informe.md), (1)–(18) y la implicación condicional del §8. Se repitieron el [programa de autor](verificar.py), el [contraste](../../reviews/lectura_segmentos/control.py) y las falsaciones. El anexo A de la revisión sobre el borde y una ampliación con segundas direcciones restringidas no queda incluido.

Se elige una clase por primo en $(n^u,n^v]$ para $1/e<u<v<7/19$ fijos. Una dirección $e$ es un par de primos distintos. Su conjunto de aciertos $X_e$ es el segmento de una progresión de paso igual al producto, dentro de $[1,n]$. Sea $\mu$ la probabilidad en los sitios proporcional a $\binom{D(x)}2$ y $w$ el exceso por sitio en la franja.

Para todo conjunto $A$ de sitios se consideran las sumas $ky+z$ para las cuales hay $x\in A$ y dos direcciones disjuntas $e,b$ en $x$ con $y\in(A\cap X_e)\setminus\{x\}$ y $z\in(A\cap X_b)\setminus\{x\}$. Si $w\to0$, el número de sumas distintas es como mínimo
$$
                 (\mu(A)-o(1))(|k|+1)n
$$
para $k$ entero no nulo de módulo $n^{o(1)}$. Las tres posiciones pueden restringirse a grados al menos $T$ con $T\to\infty$ y $Tw\to0$. El error es uniforme en $A$. La variante (18) admite representantes de los bloques de una primera dirección según el §6 del autor, con los rangos de potencias que se declaran allí.

La conclusión es sobre la unión al variar la raíz. Falta demostrar una omisión común de magnitud fija para contradecir la cota. Una pérdida positiva bastaría para mejorar $1/e$, pero esta estrecha franja por sí sola no alcanza la pérdida requerida para $0{,}36$, pues $W\le\sum_x\binom{D(x)}2$ y $\log^2(v/u)/2<1/(2\cdot475^2)$.
