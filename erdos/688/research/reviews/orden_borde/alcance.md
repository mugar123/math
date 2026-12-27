# B-169 y B-173 · El coste de incluir primos cerca de la raíz

Para $I=\{1,\ldots,n\}$, $E$ la media sobre $I$ y $\mathcal P$ cualquier conjunto de primos entre $\sqrt n$ (excluida) y $n$ (incluido), definimos
$$
 Q(f)=\sum_{p\in\mathcal P}\frac n{p^3}\sum_{z\bmod p}
   \left|\frac pn\sum_{x\in I,\ x\equiv z\bmod p} f(x)-Ef\right|^2.
$$
Sea $C$ la mejor constante que permite $Q(f)\le C E(f^2)$ para toda $f$ real. Sea $C_{\rm ind}$ la misma constante al usar solo indicadores. Sea $M$ el peso máximo en un arco circular cerrado de radio $1/n$ del conjunto de frecuencias $j/p$, $1\le j<p$, cada una con peso $n/p^2$. Entonces
$$
 M/128\le C_{\rm ind}\le C\le14M.
$$
La primera desigualdad se consigue incluso tomando conjuntos de tamaño $\lceil n/64\rceil$.

Para **todos** los primos en $L\sqrt n<p\le\min(H\sqrt n,n)$ con $1\le L<H$ fijos, las tres cantidades tienen orden
$$
 1+\log\!\left(\frac{\log(2H)}{\log(2L)}\right)
$$
con constantes absolutas y desde un tamaño $n_0(L,H)$. La cota superior vale aun para extremos variables. La inferior usa el [teorema 1.6 de Tao y Teräväinen](https://arxiv.org/abs/2107.02158v4) con un sistema fijo de formas lineales por cada aplicación. En particular para $L$ fijo la constante diverge si $H=H(n)\to\infty$, por inclusión de cualquier ventana fija. Esto no establece su tasa de crecimiento en toda la banda ni permite aplicar directamente la cota inferior con un extremo que dependa de $n$.

Se aceptan como prueba escrita las [estimaciones de B-169](../frontera_altos/informe.md) con los antecedentes de [la primera revisión](../criba_altos/informe.md), tras el [dictamen sobre ambas cotas](informe.md) y el cotejo del enunciado externo. La mejora adicional de las constantes propuesta en el §6 de ese dictamen se mantiene fuera de esta decisión. No se afirma que la ley de Poisson del grado falle en el extremo. El obstáculo es para la desigualdad de criba utilizada en su prueba. No se ha comprobado prioridad bibliográfica.
