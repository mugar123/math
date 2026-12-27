# B-309 · Alcance de los 32 tamaños adicionales

El [dictamen independiente de lectura_ramas309](../../reviews/lectura_ramas309/informe.md) es favorable al [informe](informe.md) del orquestador, integrado en 8c825a8372b64fafbc059bd71f50044e9bb9a2e9. Copia del lector da80e3eff82dac4771b8acecccf53265f3921904, integración del dictamen 1aa5319e08f3f624da479b1aed7b5ec06d084551.

* Las 2660 hojas excluyen el corte inclusivo 7 para $599\le n\le630$. El revisor comprobó las 36 209 extensiones de tuplas que aparecen al sumar los niveles de los seis árboles. En 17 207 hace falta usar la reflexión de la fase en ese nivel. Recalculó también los 281 125 máximos mediante acumulación directa.
* En 599 el prefijo formado por 7, 11 y 13 en el centro 300 sí se puede completar fraccionariamente. Ninguna de sus 17 extensiones con una sola clase del primo 17 admite continuación fraccionaria. El [control independiente](../../reviews/lectura_ramas309/control.py) reproduce las pruebas y rechaza 16 alteraciones.
* Al aplicar también las coberturas de [B-307](../tabla_fija/alcance.md) se obtiene $L(n)=5$ en los 392 tamaños consecutivos de 239 a 630. Son 330 tamaños adicionales a los del dictamen de [Beltran](https://erdosproblemaday.com/submission/33p8j8). Para el problema con extremo estricto se trata de un supremo $\log 5/\log n$ no alcanzado.

El resultado no afirma que el 7 sea posible en 631. El dictamen abarca la prueba escrita y los datos. La reconstrucción del código de búsqueda es de autor. La comprobación de las exclusiones en Lean es un trabajo distinto.
