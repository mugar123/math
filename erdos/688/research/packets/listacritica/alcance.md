# B-147 · Una lista simultánea hasta la escala de Dickman

El [dictamen independiente de Codex](../../reviews/reservacritica/informe.md) fue favorable para cada $\kappa$ **fijo** tal que $0<\kappa<1/4$. Se cotejaron 18 fuentes de la [copia revisada](../../reviews/reservacritica/congelado.zip). La [demostración](informe.md) es escrita, con las entradas externas citadas. El resultado depende de la construcción de [B-136](../residuoexacto/alcance.md).

Para $L=\log n$, sean $\rho$ la función de Dickman, $\rho(u)=\kappa/L$, $y=n^{1/u}$ y $g=\lfloor n e^{-5\sqrt L}\rfloor$. Para todo entero $n$ suficientemente grande en función de $\kappa$ hay **una sola** elección de clases $a_p$ para los primos impares $p\le n/2$ y una lista $H$ que, para **todo** $2\le z\le y$, es el conjunto completo de enteros de $[1,n]$ no cubiertos por las clases de $z<p\le n/2$. En cada $i\in H$ la diferencia $i-\lfloor n/2\rfloor$ es coprima con los primos impares hasta $y$.

Al utilizar todos los primos $n/2<p\le n$ sobre esa lista, el máximo fraccional es $F(H)=|H|$ y el máximo entero es $I(H)=|H|-g$. El extremo $1/4$ no queda incluido. El enunciado mantiene **fija** la elección para los primos inferiores. No acota lo que se consigue con una elección distinta, ni da una cota superior para $\varepsilon_n$.

El [control adversario](../../reviews/reservacritica/control_revisor.py) reproduce tres casos de paridades y extremos distintos. Al omitir el tercer salto de una clase de limpieza conserva una posición que debería desaparecer. La comprobación de ese fallo acaba con código 10. Las entradas analíticas no se deducen de esos ejemplos.
