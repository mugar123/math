# B-181 · Contraste de la criba y de la selección

Se utilizaron las seis fuentes del [informe de B-181](../../packets/criba_lean/informe.md) fijadas en el [manifiesto](fuentes.sha256). El orquestador envió a Claude Code el [recorte](tipos.txt) de definiciones y declaraciones sin las pruebas ni la aplicación que se pretendía. Se pidió Opus 5.6. El registro del servicio incluye también modelos auxiliares. La copia de origen es `cf8b1c41998d35c50e4108f1dfb024b0540859ec`, versiones 28/6/47.

1. [Lectura sin pruebas](lectura.md), fijada en `15554144079e39c1bc403117ed686c30dd5e4156`.
2. [Comparación con las pruebas](revision.md), incluido el tipo de la [premisa](premisas.txt) de B-177. Se fijó antes del anexo.
3. [Anexo](anexo.md) sobre las definiciones de los indicadores y el alcance de la condición $H<n$. Resuelve la reserva sobre el término centrado.

El orquestador cotejó las huellas y las siguientes interpretaciones. En [SieveQuadratic](../../../SieveQuadratic.lean) se suma sobre $0\le h<H$ y no se divide por $H$. Para cualquier lista de residuos en cada primo, cada densidad a lo sumo $b$ y $pq\le H$ para toda pareja **incluida la diagonal**, se obtiene la constante $(2+8\pi^2)Hb$. El indicador es precisamente el de $(a_p+h)\bmod p$ en la lista, como se ve en [success](../../../AnchorTranslation.lean) y [flag](../../../AnchorAverage.lean). La condición de primalidad y los restos se imponen sobre $P$.

[SieveConclusion](../../../SieveConclusion.lean) usa el [criterio de B-177](../lectura22b/contraste.md) sin añadir una cota cuadrática como hipótesis. La condición de margen y los parámetros de masa y tamaño siguen siendo necesarios. El límite $H<n$ describe el régimen informativo, no es una hipótesis nueva del enunciado. En la selección viene impuesto por la cota de pérdida y el margen. En la contraposición, para $W<0$ la conclusión $W<\operatorname{lost}$ es trivial y no se afirma que $H<n$. La elección final es de una clase por primo retenido, con el mismo traslado para todos. El paso al límite en la banda del problema corresponde a otro encargo.

El [extractor](extraer.py) reproduce los dos recortes. Las fuentes y sus huellas se pueden comprobar desde la raíz con los manifiestos [de la primera fase](lectura.sha256), [de la revisión](revision.sha256) y [del anexo](anexo.sha256). La lectura independiente y el control externo de axiomas son procedimientos distintos.
