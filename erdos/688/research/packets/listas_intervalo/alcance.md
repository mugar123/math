# B-176, B-182 y B-183 · Cuándo bastaría contar posiciones de grado tres

El [informe de B-176](informe.md) tiene huella `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224`. La revisión se dividió por afirmaciones. Se han cotejado las hipótesis, el sentido de las implicaciones y los [controles del autor](verificar.py). Las ampliaciones de cada revisor requieren una lectura aparte.

Sea $P$ la banda $n^{0{,}37}<p\le n^{0{,}495}$, $\alpha=n^{-1/300}$ y $A\subseteq P$. Se elige una clase por primo de $A$. La masa es $s_A=\sum_{p\in A}1/p$, el grado en un entero $x$ es el número $D_A(x)$ de aciertos y
$$
 Z(A)=\sum_{x=1}^n \binom{\max(0,D_A(x)-1)}2.
$$
Esta cantidad cuenta las ternas incidentes a un acierto designado en cada punto. Si $D=3$ el punto cuenta una vez. Si $D=11$ cuenta 45 veces.

## Resultados incondicionales

El [primer dictamen](../../reviews/doscentros/informe.md) admite (1)–(7) y las aplicaciones de §§1–3.

* Para $s_A\le 0{,}3\alpha$, si cada clase es la de uno de **dos** enteros fijos $a,b$ con $|a|,|b|\le 2n$, se obtiene $Z(A)\le n s_A^3/8+o(n\alpha^3)$. En particular $49Z(A)\le n\alpha^3$ para todo $n$ suficientemente grande en esta familia. Con más grupos, esa cota solo cubre la contribución de ternas con dos etiquetas del mismo grupo.
* Incluso con clases arbitrarias, si $s_A\le\rho$ para $\rho\in\{\alpha,1\}$, los enteros con grado $\ge n^{0{,}246}$ aportan $o(n\rho^3)$ a $Z(A)$. Queda la posibilidad de concentración en grados que crezcan lentamente.

## Dos vías condicionales para mejorar $1/e$

Las listas intervalo contienen los primeros $\lfloor\alpha p\rfloor$ residuos con una traslación fija que puede ser distinta en cada primo. La coordenada se mide antes de esa traslación.

1. El [segundo dictamen](../../reviews/separadas/informe.md) admite §§4, 5 y 7. Póngase $t=n^{-0{,}249}$, $\beta=\alpha t$. Para toda elección de las listas de masa $\le0{,}3\beta$, con las separaciones y exclusiones de (9) y §5, se querría acotar el tamaño de un subconjunto de posiciones de **grado exactamente tres**. La pareja $p,q$ se usa a lo sumo $1+\lfloor t\log n(n/(pq)+1)\rfloor$ veces y cada primo usado aparece al menos $n\beta^2/(p\log n)$ veces dentro del subconjunto. Bastaría un máximo $O(n\beta^3)=O(n^{0{,}243})$ en esas condiciones.
2. El [tercer dictamen](../../reviews/reciprocos/informe.md) admite §6 en la franja $n^{0{,}37}<p\le n^{0{,}395}$. Ahí bastaría $Z(A)=O(n\alpha^3)$ para toda elección de masa $\le0{,}066\alpha$ con coordenadas separadas al menos $\sqrt{\log n}$.

En cada alternativa, cualquier constante fija en la cota superior propuesta daría un ahorro positivo en el exponente por (15). Hace falta una familia de listas para cada tamaño suficientemente grande y control simultáneo de todas las elecciones indicadas. Tampoco se sabe probar el tope de [B-171](../ofertas_fijas/alcance.md) con 24 o 49 en general. La deducción literal de ese tope desde (10) usa las restricciones de §4, sin añadir la separación de coordenadas de §5, y necesita un margen estricto. Para otros tamaños de lista se acepta la variante del §7 con $0<\sigma<1/150$ fijo.
