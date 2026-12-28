# B-366 · Cuánto cuestan los sitios más baratos

Aceptados los §§1–11 del [informe](informe.md) con [revisión matemática independiente](../../reviews/lectura_coste366/informe.md). Los controles de [autor](verificar.py) y [lector](../../reviews/lectura_coste366/control.py) son verificaciones de ejemplos y márgenes. Las conclusiones asintóticas se justifican por escrito.

Sea $G_-(t)$ el límite inferior, cuando $M\to\infty$, del mínimo de $\log N(T)/(M\log M)$ entre los subconjuntos de $[1,M]$ con $\lfloor tM\rfloor$ elementos. El §2 identifica este coeficiente con el coste logarítmico mínimo de los sitios más baratos, tras elegir una clase para cada primo hasta $M$.

* En las clases de restos se tiene $G_-(t)\ge t^2/4+t^3/12-t^5/32$ para $0<t\le1/2$. Los ejemplos del §4 impiden superar $t^2/(e-1)$ cuando $0<t\le9/40$. Este último umbral corresponde al [primer criterio](../divisor_fijo_lean/alcance.md).
* La información de los momentos en un sitio permite un coeficiente de solo $1/4$ cerca de cero. Las dos construcciones enteras de §§9–10 logran como máximo $50t^2/117$ en el límite superior para $0<t\le0.29$. En ellas faltan las relaciones aritméticas entre los pasos de las filas altas. Por eso estas construcciones no impiden la minoración suficiente $0.43058\,t^2$ en las clases verdaderas del [segundo criterio](../primos_cofactores/alcance.md).
* El límite $\lim_{t\downarrow0}G_-(t)/t^2$ existe y es $1/(2C_*)$. La constante $C_*=\sup_{0<a<1}e^{-\gamma_{\rm E}}(1-F_{a,1})/a$ pertenece a $[1,2]$ y está acotada superiormente por el coeficiente de densidad de las tuplas admisibles. Primero se toma el límite inferior en $M$ y después se hace tender $t$ a cero.

Para el paso siguiente hay que explotar que **todas** las filas representan progresiones en los mismos enteros. Conservar en cada fila alta su historial de aciertos con las clases bajas no basta según el §10. Sigue pendiente determinar $C_*$ o acotarla con el margen necesario para el #688.
