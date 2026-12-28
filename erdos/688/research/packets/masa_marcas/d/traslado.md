# D · Pasar la cuenta sin pesos de P a T

**B-385. Corolario de [D, §§2–4](informe.md) y [A, §2](../a/informe.md).** Mantengo la notación de D. Elegimos un minimizador en cada $q\in T$, con grado $t$, y escribimos $J=1_{t>0}$, $G=d-U$ y $\epsilon=M+n^{-.014}$. Para un mismo vector de clases $Z$ de $S$ ponemos
$$
 R=R(Z)=\frac{E sU}{a\sigma},\qquad Q=Q(Z)=\frac{E sJ}{b\sigma}.
$$
Por el resto chino $E st=b\sigma+O(n^{-.0095})$ y $E sd=a\sigma+O(n^{-.1335})$. Para todo $Z$ se tiene
$$
 Q\le (1+a/b)R+O\left(\sqrt\epsilon+\sqrt{\epsilon R/\sigma}+n^{-.0095}/\sigma\right).
                                                                  \tag{D9}
$$
También se cumple la desigualdad cambiando $R,Q$ y $a,b$ entre sí. Las constantes son uniformes en los minimizadores.

**Prueba.** La cuenta de momentos es
$$
 E(Ut)^2\le b^2+M+O(n^{-.014}),\quad
 E Gt=ab-M+O(n^{-.138}),\quad E G^2\le a^2-E G+O(n^{-.262}).
$$
En la última usamos $G^2=d(d-1)-G$. Por tanto $E(Ut-bG/a)^2+(b/a)^2 E G\ll \epsilon$.
El error del cuadrado solo aparece sobre $U=1$. Por Cauchy y $E[s^2 U]\le E[s(s-1)]+E[sU]\ll \sigma^2+\sigma R$,
$$
 \frac{E[s Ut]}{b\sigma}
 =1-R+O\left(\sqrt\epsilon+\sqrt{\epsilon R/\sigma}+n^{-.1335}/\sigma\right).
$$
Aplicar $J\le U+(1-U)t$ y la media de $st$ da (D9). Para el sentido inverso se repite el cálculo con las familias permutadas. Su coste $E[Jd]$ es $O(\epsilon)$ por $Jd\le Ut+G$ y la cota para $E G$.

En consecuencia, **si $M=O(\sigma)$**, en cualquier sucesión son equivalentes
$$
 \mathcal D_n(P)\to0,\qquad \min_Z R(Z)\to0,\qquad \min_Z Q(Z)\to0.
$$
Para las dos primeras usar (D6) y (D8). Para las dos últimas, aplicar (D9) al minimizador del lado que tiende a cero. La implicación desde $R$ vale para cualquier elección de minimizadores de $T$ y en el sentido inverso basta una. La última cuenta mide solo la ocupación de las filas de $S$ por esos minimizadores. No conocemos una cota positiva para ella. Este alcance exige $M=O(\sigma)$, no solo el supuesto sobre la media armónica de (D8).

[Revisión independiente](../a/revision_traslado.md).
