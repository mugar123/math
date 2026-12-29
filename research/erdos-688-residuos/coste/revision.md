# Revisión interna de la transferencia asintótica y las pruebas de congruencias

**29 de diciembre de 2026. B.** Dictamen favorable para las dos notas en las versiones indicadas. He cotejado el uso de los resultados previos, sin repetir la prueba de determinantes de B-228 ni los certificados del valor fraccionario. Las conclusiones son parciales y escritas.

## 1. [Transferencia de D](../conjunto/mixto.md)

Revisé el archivo de huella SHA-256 `470c6790b509d89d2935eac9c6993d0a6b222eb4dfe53e8466496a51a3488f51` frente a [B-213](../../../erdos/688/research/packets/capacidad_fina/alcance.md), [B-228](../../../erdos/688/research/packets/brecha_entera/informe.md) y [su revisión](../../../erdos/688/research/reviews/lectura_exponentes/informe.md).

**Umbral y ventanas.** En $`v_0=e^{-1/2}`$, el término $`C/L`$ de B-213 es imprescindible en esta deducción. La masa $`1/2-C/L+o(1/L)`$ satisface (M2) con $`\gamma=.003`$. También comprobé la variante (M2). Permite elegir $`\gamma\lt\rho\lt\min(.1,1-v-\alpha-\gamma)`$ y luego $`\alpha\lt t\lt\min(.43,v,1-v-\rho-\gamma)`$. En (M5) basta $`0\lt2\lambda\lt\min(d_*,\rho)-\gamma`$. La discrepancia $`n^{t+v}/h'`$ es $`o(n^{-\gamma})`$. El posible error mayor que $`\sigma`$ de la ventana larga solo se usa para seleccionar primos. En (M4) la ventana corta tiene borde $`O(n^{-.1})=o(\sigma)`$. La identidad de la parte positiva vale también con cargas reales.

**Cálculo de (M6).** Para cada par de períodos distintos, expandir sus distribuciones como medias de indicadoras da un error total en la media de $`\le1/n`$ porque cada distribución tiene masa uno. Al sumar hasta la raíz se pierde $`O(L^{-2})`$. Como $`T\ge(1-\eta)D_0+V`$,

```math
 E_\Omega D_0\le\frac{2W_1}{n(1-2\eta)},\qquad
 E_\Omega V\le W_1/n,\qquad
 E_{\Omega^c}D_0 V\le W_1/n+\eta .
```

El primer control permite restablecer la diagonal de $`D_0^2`$, el segundo paga en $`V^2`$ la suma de cuadrados de los pesos de un único primo y el tercero devuelve el producto cruzado. Los productos de primos distintos de $`V^2`$ se mayoran en todo el intervalo por no negatividad. La cota superior para el cuadrado de (M6) es, por tanto, $`\beta^2-2\beta^2+\beta^2+o(1)`$. Para pasar al peso $`l`$ basta su acotación con $`\zeta`$ fijo. No se necesita un error $`o(L^{-2})`$ en este paso.

**Recorte y marcas.** En (M8) el error ponderado al centrar en los buenos es $`O_\zeta(\sigma+n^{2t-.9})=o(L^{-2})`$. Se recorta por el grado de la franja entera completada. Tras quitar las desviaciones de $`X`$, (8) de B-228 cuesta $`O(L^2s^2/n)=o(1)`$ en (M9). El lema 2, (7), se aplica con $`u=F`$, admisible por B-213, y las $`\binom{s_0}2`$ parejas. El error $`o(s^2\sqrt{sK})`$ es pequeño frente a $`q_Bs_0^2\sqrt{Kp_*g}`$ porque para $`b,\xi,\zeta`$ fijos se tiene $`s_0\asymp s`$, $`p_*g\asymp s`$ y $`q_B`$ separado de cero. Las clases completadas contribuyen en la cota superior, y en la inferior basta contar primos buenos. El factor dos vuelve a introducir los órdenes de cada pareja. En Cauchy, $`l_i^2=f_iB_i`$ y los factores de $`m_0`$ se cancelan por $`m_0^{-3}(m_0^2)^2(m/m_0)=m`$. Queda la constante de B-228 sin reducción.

**Control racional del redondeo final.** Con $`a_0=.36787944`$, $`a_1=.36787945`$ y $`x=3a_1J`$, comprobé con fracciones

```math
 (\alpha A Q^{3/2})^2
 \gt (1-.69314719)^2\,\frac{3a_0 Q^3}{8}
       \sum_{j=0}^5\frac{(-x)^j}{j!}
 \gt .0090633554 \gt .09520^2 .
```

Se usa $`a_0\lt\alpha\lt a_1`$ por la serie de $`e`$ hasta grado doce y resto menor que $`2/13!`$. Para $`\log 2\lt.69314719`$ bastan los diez primeros términos $`2/((2j+1)3^{2j+1})`$ y cola menor que $`3/(21\cdot3^{21})`$. El truncamiento cúbico de la exponencial quedaría ligeramente corto.

## 2. [Pruebas adaptativas de A](../recurrencia/informe.md)

Revisé la huella SHA-256 `6c4d102ade3d8792585555c7563f84c303d43ad3b20f90ccb05eea29ef0aad7b`. En (A3) cada auxiliar elimina todos los cambios fuera del conjunto $`T`$ de sitios conmutables. Una diferencia no nula tiene como máximo un divisor primo reservado. Los auxiliares y las lecturas consumen $`O(r+h(n^{.12}+1))\le n^{.858+o(1)}`$ primos, y las prohibiciones de cada paso otros $`\le h`$. Cabe todo con la reserva indicada.

En el lema de grupos, la suma telescópica de logaritmos de índices conserva las posiciones restantes en el subgrupo final. Tras ordenar por costes, (A4) acota el número de pasos retenidos por encima de cada umbral. La integración y el minimax dan las probabilidades de inclusión. La convexidad de la exponencial da Jensen en la dirección escrita, y la restricción a un generador distingue todos los caracteres. Las probabilidades malas de Markov para tamaño y masa de Fourier suman menos de uno. Por tanto basta un mismo conjunto de posiciones para todos los objetivos del subgrupo. La completación depende del procedimiento y el núcleo, como se requiere. Esto no anula todas las pruebas posibles de (C3).
