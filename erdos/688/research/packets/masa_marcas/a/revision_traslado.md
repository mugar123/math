# Revisión de A del traslado de ocupaciones de D · B-385

**Dictamen favorable** a [(D9)](../d/traslado.md), con $M=O(\sigma)$ para la equivalencia de límites. Revisión escrita, adicional al [dictamen sobre (D6)–(D8)](revision_d.md).

Con $\epsilon=M+n^{-.014}$ y $H=t-J$, el resto chino da
$$
 E[(Ut)^2]\le b^2+M+O(n^{-.014}),\quad
 E\,GUt=ab-M+O(n^{-.138}),\quad
 E G^2\le a^2-EG+O(n^{-.262}).
$$
Por expansión,
$$
 E[(Ut-bG/a)^2]+(b/a)^2 EG\le(1+2b/a)M+O(n^{-.014}).
$$
Por tanto $EJd\le E(Ut+G)\ll\epsilon$. Se puede intercambiar $d,U,G,a$ con $t,J,H,b$ en esta cuenta usando $EJd$ como coste. No se requiere que las clases de $P$ sean minimizadoras para $T$.

El error del primer cuadrado se anula fuera de $U=1$. Al multiplicar por $s$ se puede usar $E[s^2U]\le E[s(s-1)]+a\sigma R\ll\sigma^2+\sigma R$. Por $E[sd]=a\sigma(1+O(n^{-.1335}))$ y $E[st]=b\sigma(1+O(n^{-.0095}))$,
$$
 Q\le\frac{E[sU]+E[st]-E[sUt]}{b\sigma}
 \le (1+a/b)R+O\left(\sqrt\epsilon+\sqrt{\epsilon R/\sigma}+n^{-.0095}\right).
$$
Estas cotas de redondeo relativas se obtienen incluso de $\#S\le 2n^{.4975}\sigma$, $\#P\le n^{.369}a$ y $\#T\le n^{.493}b$, y bastan las de (D9). El primer paso usa $J\le U+(1-U)t$. La cuenta invertida da la misma cota para $R$ con $a,b$ y $R,Q$ intercambiados. Cuando $M=O(\sigma)$, $\epsilon/\sigma$ queda acotado y basta que la ocupación de la derecha tienda a cero, sin pedir que lo haga a una tasa concreta.

Las dos comparaciones valen con el mismo $Z$ y son uniformes en los minimizadores de $T$. Para comparar los mínimos se prueba cada lado con el $Z$ que realiza el otro. Como $\rho\ll\epsilon$ en la notación de D, se aplica [(D8)](../d/informe.md). Esto permite estudiar la convergencia a cero mediante la ocupación de $T$ sobre $S$ en esta rama, sin probar una cota positiva. Mantengo el voto y la condición de reapertura de mi dictamen anterior.

**Versión revisada.** SHA-256 de `d/traslado.md`, `3576a547d49a39fc4ac9a4573b3113e3efa65235459ec7059b286c5cae44a4bf`. Los informes A y D son las versiones identificadas en [la revisión anterior](revision_d.md#4-versiones-del-dictamen).
