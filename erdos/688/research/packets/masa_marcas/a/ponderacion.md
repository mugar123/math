# A · Refuerzo a partir del argumento armónico de D

**B-385. Apéndice al [informe A](informe.md), con su notación. Prueba escrita.** Se puede mejorar la dependencia de $M$ añadiendo como dato para cada minimizador su coste $u_q=q\mathbb E UX_{qz_q}>0$. En este apartado no se piden las listas $L_q$ como dato para predecir $m$. Tras leer [D, §2](../d/informe.md) tomo
$$
 W_0=\sum_{q\in T}\frac{1}{q u_q},\qquad
 \xi=W_0^{-1}+n^{-.014},\qquad \lambda_q=1/(W_0u_q),\qquad
 w=\sum_q\lambda_q X_{qz_q}.
$$
Se tiene $\xi\ll\rho$ por Cauchy. Todas las columnas originales de cada primo tienen coste al menos $u_q$, luego $W_*\le W_0$ en la notación de D. La marca que sigue es distinta de la original.

**Retirar solo la mayor contribución.** Sean $w_1=\max_q\lambda_q X_{qz_q}$ y $A=w-w_1$. Se cumple
$$
 \mathbb E(A-G/a)^2+\mathbb E G\ll\xi .                                \tag{A7}
$$
En efecto $\sum\lambda_q/q=1$, $\sum\lambda_q\le n^{.493}$ y
$$
 \mathbb E Uw=b/W_0,\qquad
 \mathbb E U\sum\lambda_q^2 X_{qz_q}=1/W_0,\qquad
 \mathbb E Gw=a-b/W_0+O(n^{-.138}).
$$
Por el resto chino $\mathbb E(w^2-\sum\lambda_q^2X_{qz_q})\le1+O(n^{-.014})$ y $\mathbb EG^2\le a^2-\mathbb EG+O(n^{-.262})$. Desarrollando el cuadrado se obtiene
$$
 \mathbb E(Uw-G/a)^2+\mathbb EG/a^2
 +\mathbb E (1-U)(w^2-\sum\lambda_q^2X_{qz_q})\ll\xi .
$$

Sobre $U=1$ retirar el mayor sumando cuesta en cuadrado a lo sumo la diagonal ya estimada. Fuera se tiene $A^2\le w^2-\sum\lambda_q^2X_{qz_q}$, pues $\sum\lambda_q^2X_{qz_q}\le w_1w$. Esto prueba (A7).

El nuevo perfil es $k_q^*(z)=1-q\mathbb E X_{qz} A$. Ahora la masa de discrepancias $|h_q-k_q^*|\ge\delta$ es $O_\delta(\xi)$, aun incluyendo los minimizadores. Para verlo, (A7) da $\mathbb E[A-(d-f(d))/a]^2\ll\xi$ y para el $Y$ de la prueba de (A1) basta $\mathbb E Yd/a=\beta+O(n^{-.138}\beta)$. Se aplica la misma desigualdad de Cauchy por signos, sin restar clase alguna del mismo primo.

Sea $v_*$ el número de primos de $T$ en que $x$ acierta $z_q$ o un residuo con $k_q^*\le .10$, contando una unidad por primo y sin divisor de talla. La masa de las columnas permitidas es $O(1)$ como en §2, y $m\le v_*+e_*$ con $\mathbb E se_*\ll\sigma\xi$ cargando solo las opciones originales ausentes. En cada sitio
$$
 (Uw)^2\le v_*\,U\sum_q\lambda_q^2 X_{qz_q}.
$$
Así, por la cota de $\mathbb E(Uw-G/a)^2$,
$$
 \mathbb E\frac{G^2}{1+v_*}\ll \xi .
$$

Para $K$ fijo y $L>K$, en $F_*=\{v_*\le K,m\ge L\}$ se tiene $\mathbb E 1_{F_*}G^2\ll_K\xi$ y $\mathbb E 1_{F_*}s\ll\sigma\xi/(L-K)$. El mismo cálculo de (A4), con $d\le 1+G$, da
$$
 \mu(F_*)\ll_K\frac{\xi}{L-K}+\sqrt{\xi}
                            +\frac{\xi}{\sqrt{\sigma(L-K)}} .           \tag{A8}
$$
También se deduce (A5) con $v_*,\xi$ en lugar de $v,\rho$. En particular, si $\xi=O(\sqrt\sigma)$, cualquier fallo de (D4) exige $v_*\to\infty$ en probabilidad. El precio del cambio de escala es usar los costes individuales y perder el divisor interior de (A4). El estimador no requiere conocer $U$ una vez entregadas las clases minimizadoras y sus costes. La conclusión todavía permite que las visitas se concentren en muchos aciertos.
