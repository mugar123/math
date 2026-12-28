# B-346 · Una sucesión de etiquetas para todos los perfiles

Acepto los §§1–10 de la [prueba de autor](informe.md) con los límites del [dictamen independiente de Codex](../../reviews/lectura_previas346/informe.md). Versión integrada cca53ab4f123f361269ab2370d2ceb0d8350b3a3. Se reprodujeron el [control de autor](verificar.py), el [contraste de la lectura](../../reviews/lectura_previas346/control.py) y las pruebas negativas en ambos modos. Los anexos A y B del dictamen requieren contraste aparte.

Para $1/3<u<v\le1/2$ fijos, $\gamma=(3v-1)/2$ y $L=\lceil\log_2 n\rceil$, se usan $O(n^\gamma L^3)$ etiquetas. La potencia ya figuraba en [B-190](../recuperacion/alcance.md).

* Fijado previamente el perfil, su lectura en la muestra da para B la pérdida de (12) con factor $39/25$ y error tendente a cero. La desviación se estima sobre el pago agregado. En §5.4 incluso se permiten $\lfloor m/5000\rfloor$ cambios tras ver la muestra.
* En §7 se pueden fijar de una sola vez las etiquetas para todos los perfiles. **Cada perfil puede necesitar una palabra distinta**, con restos auxiliares. Si hubiera perfiles de pérdida tendente a cero, la versión con lectura literal de §8 fallaría.
* En §9 bastaría obstruir todas las palabras coherentes en las muestras de (22). Para B y una franja por encima de $1/e$ basta cualquier pérdida fija positiva en esas salidas. En C los umbrales suficientes de $0{,}031542$ y $0{,}030693$ corresponden respectivamente a los extremos superiores $0{,}48$ y $0{,}4665$, con extremo inferior $0{,}36$ en ambos casos.

Falta probar esa obstrucción. Las cantidades de la tabla son requisitos suficientes sobre el procedimiento. La cota incondicional del #688 no cambia.
