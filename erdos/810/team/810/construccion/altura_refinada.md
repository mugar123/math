# Altura a distancia polilogarítmica de la mínima

28-XII-2026. Argumento de investigación que combina el [control bilineal de la altura](altura_marcas.md) y el [test por bits](fuga_y_retorno.md). No se emplea ninguna hipótesis de incomprensibilidad de las proyecciones. Los giros monomiales con marcas parciales siguen siendo un modelo particular para el 810.

## Resultado

Se usa el modelo de [flujos](flujos_marcas.md), con $m=\log n$, fracción marcada $\beta_i\ge\delta>0$ en cada etiqueta y constante de dispersión $C$ para las marcas. Para una banda $h\le |F_i|<2h$ de probabilidad $p>0$,

$$
                        p h=O_{C,\delta}(m(\log m)^4).                \tag{1}
$$

No se requiere que cada $F_i$ separe las palabras. Sumando por bandas de razón dos, se deduce que se puede restringir la ley a una masa al menos $1/2$ en que $|F_i|=O_{C,\delta}(m(\log m)^4)$. Si al principio la fracción marcada sólo está acotada inferiormente en esperanza, se empieza recortando a una cota por etiqueta con la pérdida de un factor constante.

## Masa esperada de los signos invertidos

Se condiciona a la banda y se usan sus leyes activa e inactiva como en la prueba anterior. En particular

$$
 a_l=\Pr_i[l\in F_i],\qquad
 K=\tfrac12(I+\mathbb E_i\pi_i)-\operatorname{diag}(a),\qquad
 u_s=K^s\mathbf 1,\qquad w_s=\mathbf 1-u_s,
$$

con $i$ de la ley activa. Un producto $W$ de $s$ pasos, cada uno inactivo con probabilidad $1/2$, tiene

$$
             \mathbb E\|W\mathbf1-\mathbf1\|_2^2=2\|w_s\|_1,
             \qquad \|w_s\|_1=\sum_{t<s}\langle a,u_t\rangle.         \tag{2}
$$

La estimación previa usaba la cota trivial $\|w_s\|_1\le2hs$. El refinamiento parte de que para todo $t\ge1$

$$
                    \sum_l a_l u_t(l)^2=O(h)\left(\frac{m^3}{t}+\frac m n\right).     \tag{3}
$$

Para justificarlo, en el paso de longitud uno se incluye el indicador de inactividad en la ley de los bits. Es decir, se toman los bits de $F(J)$ para $J$ inactivo con probabilidad $1/2$, con $F(J)=\varnothing$ en ese caso, y $F(J)=F_i$ en otro caso. Se ordenan por $u_t(l)$ decreciente. Con $e_l$ la entropía condicional del bit dados los anteriores en ese orden, la estimación (5) de [fuga y retorno](fuga_y_retorno.md), promediada en los pasos de la palabra de longitud $t$, da

$$
               \sum_l e_l u_t(l)^2\le O(m^3/t+m/n).
$$

En esa estimación se condicionaba a la actividad, lo cual aquí se omite. La prueba es la misma porque condicionar al bit cero produce también para un paso inactivo una esperanza de signo no negativa, mientras que condicionar al bit uno produce esperanza a lo sumo $-u_t(l)$. El producto completo tiene entropía $O(m^2)$ y el recorte de probabilidades en $1/(2n^2)$ da el factor $O(m)$.

Para cada segmento inicial $S$ de ese orden, todo valor no vacío de $F(J)\cap S$ tiene probabilidad a lo sumo $1/2$. Luego

$$
   \tfrac12\sum_{l\in S}a_l=\mathbb E|F(J)\cap S|
    \le 2h\Pr[F(J)\cap S\ne\varnothing]
    \le (2h/\log2)\sum_{l\in S}e_l.
$$

Al integrar $S=\{l:u_t(l)^2\ge z\}$ en $0<z\le1$ se obtiene (3). Por Cauchy y (2), para $1\le s\le m^{12}$ se sigue

$$
               \|w_s\|_1\le O(h m^{3/2}\sqrt s).                 \tag{4}
$$

## Conclusión por la prueba sobre todo el producto

Se supone $ph\ge A m(\log m)^4$ con $A$ suficientemente grande en función de $C,\delta$. La primera estimación de [altura](altura_marcas.md) da $p^2h=O_{C,\delta}(m^2)$, de donde $1/p=O_{C,\delta}(m)$ y $h=O_{C,\delta}(m^3)$. La estimación (3) de esa misma nota, con $k=13\log m$, $b=\lceil m k^3\rceil$, da para todo $0\le s\le L=\lfloor m^{12}\rfloor$

$$
      \mu_s=\langle r,u_s\rangle\ge h/2,
      \qquad r=\mathbb E_i r_i,\quad
      r_i=\mathbb E_{x\in D_i} x\odot U_i x .
$$

En efecto los errores allí, divididos por $h$, son $O_{C,\delta}(k^2\sqrt{m/(ph)}+1/k)+o(1)$, inferiores a $1/2$ al tomar $A$ suficientemente grande. Aquella demostración de la estimación (3) sólo usa que $h$ y $1/p$ están acotados por potencias fijas de $m$ y no necesita $ph\ge m^{9/5}$. Con las cotas indicadas arriba los errores del recorte exponencial siguen siendo $o(1)$.

Al registrar el producto completo de longitud $L$, observar en cada posición la estadística $\langle r_J,T_J W\mathbf1\rangle$ de la prueba de altura, retirando el prefijo, con $r_J=0$ para la inactividad y $s$ pasos en la cola $W$. La diferencia entre la media real y la obtenida al sustituir sólo la firma por una independiente tiene módulo $|\mu_s+\mu_{s+1}|/2\ge h/2$. La nueva cota para los dos segundos momentos es

$$
 O_{C,\delta}\big(h^2 + p^{-1} h m^{3/2}\sqrt L\big).
$$

Basta usar $T_i r_i=-r_i$ en la ley real y la cota de Bessel de las firmas sobre $W\mathbf1-\mathbf1$ para $s$ pasos en la ley real y $s+1$ en la comparación, usando ahora (2) y (4). Por la desigualdad de Hellinger y la regla de la cadena, como en la prueba anterior,

$$
         L\min\left(1,\frac{p h}{m^{3/2}\sqrt L}\right)\le O_{C,\delta}(m^2).
$$

Esto es incompatible con $L=\lfloor m^{12}\rfloor$ y $ph\ge A m(\log m)^4$. Queda demostrada (1).

El factor $h$ de (3) es suficiente en este paso porque se trata de la altura superior. Al intentar excluir también alturas de orden $m$ mediante la estimación de retorno, ese factor sigue siendo demasiado grande.
