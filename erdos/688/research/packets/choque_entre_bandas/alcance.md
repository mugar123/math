# B-196 · La cuarta clase y el coste de la primera

26 de diciembre de 2026. Acepto el [trabajo de autor](informe.md) con las precisiones de los §§1–6 del [dictamen independiente de Codex](../../reviews/choque/informe.md). Se cotejaron las huellas y se reprodujo el [segundo control](../../reviews/choque/control.py) en modo normal y optimizado. El ensayo que omite el cuadrado de la multiplicidad por primo produce la contradicción esperada en $n=372$ con salida 10. Los controles finitos no demuestran las estimaciones asintóticas. No se asigna a estas pruebas escritas el rango de comprobaciones en Lean.

En $1/e<u<a<v<1/2$ fijos se permite escoger las clases libremente. Se denotan por $A,T$ los primos de las bandas de exponentes $(u,a]$ y $(a,v]$. Se usa $D$ para el grado, $U$ para el indicador de la unión, $g=D-U$, $w=\mathbb E g$ y $r=s_T/s_A$ para la razón de masas recíprocas. El coste $M=\mathbb E U_A D_T$ cuenta cada cruce de una clase de arriba con la **unión** de abajo, incluso si varias clases superiores pasan por el mismo punto. La identidad
$$
\|g_T+U_AU_T-rg_A\|_2^2+w_T+r^2 w_A+\mathbb E U_A U_T
=2(1+r)M+O(n^{2v-1}+n^{-u})
$$
y $M\le w_{A\cup T}$ hacen equivalente que esas dos pérdidas tiendan a cero para toda razón fija positiva en el límite. El error exacto está en (1). Minimizar $M$ con $A$ fijado se hace primo a primo.

En las bandas $(0{,}368,0{,}390]$ y $(0{,}390,0{,}499]$ se ordenan, en cada primo $q$ de arriba, los valores $q\mathbb E U_A X_{q,z}$. El cuarto menor, sumado con peso $1/q$ **sin normalizar de nuevo**, supera $0{,}000318$ para todos los tamaños suficientemente grandes. Una masa recíproca mayor que $0{,}00619$ tiene como máximo tres opciones de coste $\le s_A/100$. Estas conclusiones son uniformes en las clases de abajo. Sigue faltando una cota positiva sobre la suma de los **primeros** valores.

La estimación (6) con $a<2/5$ se sostiene con las restricciones indicadas sobre el orden de los caracteres y el grado y los coeficientes de las fases. Se comprueban las pruebas dadas en el propio informe, incluidas la raíz simple y las colisiones en los intervalos. La necesidad de equilibrio es agregada y se usa una marca común. En (10a) se mantiene la hipótesis de masa $b_B\ge b/2$. En (14) el vector escogido puede depender del perfil inferior, con la minimización por residuo dentro de cada vector. El modelo finito del §6.1 sirve para distinguir los controles por arcos de los controles por signos.

Las dos variantes del §7 del revisor se dejan separadas para una lectura ulterior.
