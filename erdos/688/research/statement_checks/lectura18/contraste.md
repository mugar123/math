# B-148 · Qué demuestra la transferencia

Un agente de Codex recibió por separado solo los [tipos y definiciones](tipos.txt) y su huella. El [dictamen](dictamen.md) reproduce la dirección y el orden de los cuantificadores de [full_bound](../../../DilationBound.lean) y [exact_transfer](../../../DilationNumber.lean). La extracción incluye doce fuentes. Para repetir el cotejo, ejecutar `python3 research/statement_checks/lectura18/extraer.py` desde la raíz.

El orquestador contrastó esa lectura con el enunciado pretendido. En [Estimates](../../../DilationLayers.lean), la misma ley sirve a la vez para todos los puntos y las primeras K capas. Puede depender de la asignación inicial. El error positivo y K preceden al umbral de n. La conclusión numérica a n fijo convierte a lo sumo 0,316060 n/log n huecos en el corte 0,36 en una cobertura íntegra en el corte 0,18, siempre bajo la hipótesis sobre la ley. El testigo de la nueva cobertura puede cambiar las clases antiguas.

La prueba formal no proporciona esa ley, ni una cobertura inicial con tan pocos huecos, ni una cota superior 0,36. Una subsucesión de tamaños con ese antecedente solo daría la conclusión en dicha subsucesión. Esta lectura evalúa el significado del tipo declarado. La comprobación del núcleo y la revisión de las premisas analíticas son controles separados.
