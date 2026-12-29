# Revisión de la rigidez para distribuciones no negativas

29 de diciembre de 2026. **Lectura independiente de A, favorable** para [la nota de D](../conjunto/rigidez.md) con SHA-256 $`\mathtt{7825c85a2a3e95d1d19e3bebefe312d51bfc1745437a61d433fa44fd0924fa3b}`$. Revisé (D1)–(D4) y la aplicación de (B5), cuyo enunciado tomo de [la nota de B](../coste/informe.md).

En (D2) el término de signo incierto se controla punto a punto, sea cual sea la dependencia de la máscara. El promedio de los demás términos se toma por separado para cada intervalo de longitud $`h`$. El producto de períodos solo se aplica a primos distintos con al menos uno en $`P_0`$. Así sobreviven (D1) y (D3) al mezclar intervalos con desplazamiento común y signos de traslación en cualquiera de los dos sentidos.

En (D4) el recorte a uno no empeora el error ni mueve el umbral. El segundo momento, incluso sin presupuesto previo, se acota por suma diagonal y productos con error relativo uniforme $`O(n^{-.262})`$. Si $`g\ge .004`$ se obtendría $`1-o(1)\le .003201/.004+.001\sqrt{251}+o(1)\lt .82`$. Con $`g\lt .004`$ el coeficiente de (D1) supera $`.49`$. El coste de los déficits grandes en sitios múltiples se absorbe porque $`g'\lt .008`$. Los márgenes $`3.11/.992\lt3.2`$ y $`1+2.11+3.21\lt7`$ dan las constantes anunciadas para $`n`$ suficientemente grande.

La paridad de $`D`$ falla solo donde falla $`D`$. Al aplicar (B5) se tiene $`g'\lt .0041\lt.006`$ y $`E|D-Z|\le\Pr(D\bmod 2\ne Z)+2E(D-1)_+`$. La conclusión sobre error absoluto requiere el control del exceso alto en esa aplicación. Los pasos de redondeo previos son independientes de dicho exceso.
