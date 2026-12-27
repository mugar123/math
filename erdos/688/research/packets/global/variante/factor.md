# Variante del potencial logarítmico con coste lineal menor

Esta adenda usa las definiciones de [logaritmica.md](../logaritmica.md). No altera el algoritmo estudiado allí. Se considera otra familia $\mathcal C'_n$ con idénticas palabras y la misma cota para su cardinal. Solo se reemplaza el potencial por
$$
 \Psi_2(z)=\mathbb E\sum_{ij}F_{ij}\log(2+f^{ij}).
$$
La acotación de la derivada segunda y la terminación son iguales, pues $0\le\Psi_2\le2\log(2+M)$. La conclusión de la variante es
$$
 \min_{E\in\mathcal C'_n} w_E\le5\min_D w_D +4Q^2/n+16/t.\tag{A}
$$

Para ello reforzamos (2) de la nota base a $\mathbb E(F/D)\le w_D+2\delta$. La misma prueba de concentración de (3) se aplica a una consulta adicional, sin excluir etiquetas distintas de la diagonal $p=r$. Su matriz es
$$
 H_0(p,r)=\frac{s^2pr}{n}\sum_{x\in R_p\cap R_r}\frac1{D(x)}\quad(p\ne r),\qquad H_0(p,p)=0.
$$
Como $D\ge2$ sobre la intersección, $H_0\le s^2(1+Q^2/n)/2\le1<B$. Ambas medias parciales son a lo sumo uno y la media total es $w_D$. Se añade una sola matriz a las $\sum q$ de la nota base, con coste probabilístico extra $\le(n+2)e^{-t}$, que sigue dando probabilidad total de fallo menor que uno para $n$ grande.

En el criterio de parada se conserva el término negativo del gradiente. Para $y=2+f^{ij}$ en el soporte de cada pareja se obtiene
$$
 \mathbb E\sum F_{ij}(D/y-1)\le\delta.
$$
Como $D/y-1\ge1-y/D$, sigue que
$$
 \mathbb E\sum (F_{ij}/D) f^{ij}
 \ge\mathbb E F-\delta-2\mathbb E(F/D)
 \ge s^2-Q^2/n-6\delta-2w_D.
$$
Aplicando (3) de la nota base sale $\langle g_D,f\rangle\ge s^2-Q^2/n-8\delta-2w_D$. La misma extracción de un vértice y $2\langle g_D,E\rangle\le2s^2+2Q^2/n+w_D-w_E$ dan (A).

Los cinco campos de la vía son los de la ficha logarítmica. Cambian el término constante del logaritmo, el estimador adicional y la pérdida cuantitativa, sin cambiar la premisa abierta, el rango de exponentes ni los mecanismos excluidos. El factor cinco no es una constante demostrada para W. Es la pérdida del algoritmo frente a un minimizante desconocido.

El verificador de esta adenda prueba en los perfiles listados en su función principal la nueva derivada, la tangente, la cota de $H_0$ y (A) con bloques empíricos redondeados. Usa el cálculo racional de la nota base, con las modificaciones indicadas, sin independencia de implementación. El fallo deliberado aumenta la cota inferior de $\mathbb E\sum F_{ij}f^{ij}/D$ en el perfil centrado en uno de longitud 150 hasta uno. El control restaura el umbral original en ese mismo perfil.
