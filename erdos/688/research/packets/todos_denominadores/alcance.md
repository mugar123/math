# B-278 · Una obstrucción para todos los núcleos del criterio fuerte

27 de diciembre de 2026 UTC. Tras cotejar el [informe de autor](informe.md) con el [dictamen independiente de Codex](../../reviews/lectura_denominadores/informe.md) se admite como prueba escrita (1)–(29) y por separado el modelo periódico (30)–(33). Se reprodujeron el [cálculo original](verificar.py), el [contraste independiente](../../reviews/lectura_denominadores/control.py) y sus falsaciones. Los anexos A, B y C del revisor no se incluyen en esta decisión. No hay formalización de este resultado en Lean.

**Enunciado.** Sean $C>0$, $2<r<\infty$ y $1/3<u<v<1/2$ fijos. Para cada $n$ se admite cualquier convolución compleja en $\mathbb Z$ con núcleo $K$ soportado en $[-Cn,Cn]$ y norma de operador a lo sumo uno en $\ell^r$. Sean $m(\theta)=\sum_j K(j)e^{-2\pi i j\theta}$, $B_p(g)=p^{-1}\sum_{a=0}^{p-1}g(a/p)-\int_0^1g$. Entonces
$$
     \sup_K\sum_{n^u<p\le n^v}\frac{|B_p(m)|+|B_p(|m|^2)|}{p}
                      \longrightarrow 0 ,
$$
con la suma sobre primos. Toda cota fija para la norma da la misma conclusión al reescalar. Se permiten elecciones dependientes de las clases y picos en cualquier frecuencia, incluidos todos los denominadores compuestos.

**Por qué es relevante.** [B-270](../multiplicador_primos/alcance.md) obtenía una pérdida fija si alguna de esas dos sumas se mantenía separada de cero con radio $o(n)$ y una norma acotada para un exponente fijo $2<r<1/u$. La nueva demostración descarta construir ese operador en todo el intervalo pendiente. La implicación condicional de B-270 sigue siendo correcta. La estimación de la pérdida y la mejora del exponente siguen abiertas.

**Idea.** La norma acotada controla polinomios de Bernstein complejos formados con medias sobre productos de primos auxiliares. El soporte temporal anula los coeficientes de grado alto. El paso al límite en el interior obliga a que esas medias se anulen también en proporciones positivas de grados bajos. Por otra parte, un contraste persistente en primos fuerza masa en esos mismos grados bajos. Esta segunda parte usa una criba con condiciones de divisibilidad en varias esquinas, un muestreo de numeradores y dos ondas en un grupo cíclico. Las constantes se eligen con la dimensión del cubo de signos fija y uniforme respecto del número de factores auxiliares. En (5) se hace crecer primero $n$ y después la segunda dimensión.

**Límite.** El argumento de continuación requiere la norma sobre todas las entradas. El ejemplo de las tablas compatibles de (30)–(33) tiene control de energía para entradas acotadas por uno en grupos cíclicos, con las medias aritméticas prescritas. No proporciona un núcleo en el intervalo entero. Permanece abierta la vía que restringe las entradas y la energía exigida a las señales de la cobertura.
