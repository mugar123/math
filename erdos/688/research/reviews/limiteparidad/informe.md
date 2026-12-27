# Revisión ciega · C-14 «El extremo del modelo con centro hasta n/4» (RC14)

Revisor: trabajador Orca `a4723009`, familia Claude (Opus). Fecha: 2026-12-26. Tiempo: unos 40 minutos.
Digest revisado (SHA-256 de `SHA256SUMS`): **f0a4418d563795b5358a4075375e36e857a8ce2a828717f098f82e56e00a2c81**. Coincide con el del encargo.

## Material leído

- `.jobs/revision_limiteparidad/SHA256SUMS`. `sha256sum -c` da 10 de 10 OK. El paquete no se ha modificado.
- `paquete/informe.md` completo, `paquete/verificar.py` y `paquete/gate0_receipt.json`.
- `enunciado.txt` (Erdős 688 en formal-conjectures). Leídos después del primer veredicto: `688.md`, `revision-2350.md` (consulta de antecedentes), `688_estado.txt`, `688_map.tsv` (solo las filas sobre el centro) y `195-serial.log` (solo el principio y el final).
- Gorodetsky, *Smooth integers and de Bruijn's approximation Λ*, PRSE A 155 (2025): `dec.pdf` y `dec.txt`. Sus huellas coinciden con `originales.txt` (067e3084… y 68568aed…). No he leído los demás ficheros de esa carpeta.
- No he leído Kanvas, el chat compartido, el historial del ítem ni ninguna otra revisión.

Primer veredicto, escrito antes de leer el resto del manifiesto: `primer_veredicto.md` (2026-12-26T03:27Z). Proponía «sin objeción matemática» con una nota de alcance sobre el centro, y la lectura posterior no lo ha cambiado.

## 1. Enunciado

El modelo es el siguiente. Hay clases para todos los primos de y<p≤n con y=n^{1/u} y ρ(u)=κ/L. Para y<p≤n/4 la clase es la de un mismo entero b∈[0,n], y los primos de (n/4,n] son libres. Los primos ≤y no se usan, igual que en Erdős 688 con n^ε=y. La afirmación (1) es una cota inferior uniforme para los huecos h en ese modelo. No dice nada sobre ε_n con clases arbitrarias, y el §1 lo reconoce de forma explícita. El enunciado no es vacuo: con κ=1, el lado derecho vale (A(a_*)+o(1))t/L>0.

Sobre el sentido de κ: si κ crece, también crecen ρ(u) e y y quedan menos primos libres, de modo que cubrir resulta más difícil. Por eso la obstrucción con κ=1 y con κ=1−θt/L es coherente. No contradice las construcciones del mapa con κ≈1,13 y centro solo hasta n/6, porque ese modelo es distinto y tiene más primos libres.

**Conclusión §1:** el enunciado es correcto y su alcance está bien delimitado. Hay una salvedad de redacción (hallazgo W1).

## 2. Escala de los lisos (ecuaciones 2, 3 y 4)

He comprobado las citas con dec.txt:
- (1.6) (Saias): Ψ=Λ(1+O_ε(exp(−(log y)^{a−ε}))) si log y ≥ (log log x)^{1/a+ε}, suponiendo π(x)=Li(x)(1+O(exp(−(log x)^a))). Aquí log y=L/u ≍ L·log t/t, así que el rango se cumple de sobra y el error es o(L^{-2}).
- Lema 2.1: ξ(u)=log u+log log u+O(log log u/log u). Lema A.4: r=ξ+O(1/u). La definición r=−ρ'/ρ=ρ(t−1)/(tρ(t)) (Apéndice A.2) coincide.
- Proposición A.5: Λ=xρ(u)K(−r(u)/log y)(1+O_ε(1/(log x log y)+y/(x log x))) para x≥y≥(log x)^{1+ε}. Coincide con lo citado.

He rehecho las cuentas:
- K(s)=sζ(1+s)/(1+s)=1+(γ−1)s+O(s²), y con s=−D/L da 1+(1−γ)D/L.
- log ρ(v)−log ρ(u)=−r(u)(v−u)+O((v−u)²·sup|r'|), con v−u=u·log z/L. Como r(u)(v−u)=D·log z/L y D=u·r(u), los restos son O(t²/L²)=o(1/L).
- D−t=u·r(u)−∫r=u+o(u). Además u/ξ=o(u), lo que concuerda con la asintótica de ρ vía Ei(ξ).
- La resta Ψ(x)−Ψ(x/2) da exactamente los lisos impares porque 2≤y. La cuenta de (3) es correcta y en z=1/2 se cancelan los logaritmos.
- (4) sale de Li(x)=x/log x+x/log²x+O(x/log³x).
- Las versiones uniformes en [0,1], con error O(t/L), están bien tratadas en los dos tramos. Para z<1/(2L) bastan la monotonía y el valor en el extremo. Para z≥1/(2L) se tiene |log z|≤t+O(1), x≥n/(4L), y los restos cuadráticos son O(t⁴/L²) (comprobado). El término lineal se acota por z|log z|≤1/e.

**Conclusión §2:** sin objeción. Hay una nota cosmética (C1).

## 3. Posiciones obligatorias, paridad y las cotas (5), (6) y (7)

- Una distancia sin factores en (y,n/4] y que sea un liso impar o un primo q>n/4 no es divisible por ningún primo fijo, porque p|q exige p=q>n/4. Todas estas distancias son impares, así que las posiciones tienen la paridad opuesta a la de b.
- Capacidad. Si p∈(n/4,n/2], los aciertos de una misma paridad distan 2p>n/2, y como 4p>n hay como mucho 2. Si p>n/2 hay como mucho 1. Por tanto C=π(n)+π(n/2)−2π(n/4).
- (5). El lado derecho tiene longitud exactamente n−b. Del izquierdo se pierde como mucho la posición 0. La resta de π(n/4) en cada lado es correcta, y también con dos términos cuando a=1/2.
- (6). Con las versiones uniformes, 1/2+max(a,1/4)+(1−a)−3/2=(1/4−a)_+. Comprobado.
- (7). La suma da κ/2·[1+A(a)D/L], (1+H(a))/L y −(3/2+(log 2)/2)/L. Multiplicando por 2 salen A y B exactamente. Lo he comprobado numéricamente en `comprobacion_revisor.py`.
- La afirmación intermedia con A(1/4)=0,29197>0 es correcta.

Las posiciones 2q y 3q (con q>n/4) y los lisos pares tampoco las cubre el tramo fijo, pero quedan fuera de la cuenta. Omitirlas solo debilita la cota, así que es válido.

**Conclusión §3:** sin objeción.

## 4. Saturación de los pares y costes de los extremos

- **Reducción a h=O(nt/L²).** El lado derecho de (1) está acotado en valor absoluto por M·t/L, con M dependiente de la constante de κ−1=O(t/L). Es legítima.
- **Saturación.** Se asigna a cada posición obligatoria cubierta un solo primo. Las plazas libres son C−(T−h_T)≤C−T+h=O(en/L), por (6). Así, salvo una masa O(e), cada p∈J tiene dos posiciones asignadas a distancia exactamente 2p (misma paridad y 4p>n). De ahí x_p<1/2<y_p, porque 2p/n∈(1/2,1]. La identidad x_p+1−y_p=1−2p/n es exacta e invariante por reflexión, y (8)=∫_{1/4}^{1/2}(1−2s)ds=1/16. Comprobado.
- **Densidades.** La densidad es 1/2 (lisos impares) más 1 (primos a distancia >1/4). Con d=max(a−1/4,0), el corte izquierdo queda en d y el derecho en 1/2+d. Si a<1/4, la diferencia es O(e) porque a≥1/4−O(e).
- **Extremo derecho.** ∫_0^{1/6}(1/4−3r/2)dr=1/48. Hace falta 1−1/6≥1/2+d, es decir d≤1/3, que siempre se cumple.
- **Extremo izquierdo**, para d<1/6. ∫_0^d(1/4−3r/2)+∫_d^{1/2−2d}(1/4−d−r/2)=d/4−3d²/4+(1/4−3d/2)²=1/16−d/2+3d²/2. Comprobado a mano y con un empaquetamiento discretizado en racionales para d∈{0, 1/40, 1/20, 1/10, 3/20}.
- **Caso de igualdad en el segundo corte variable.** El corte superior 1/2−2d coincide con d exactamente en d=1/6. Ahí ambas expresiones valen 1/48 y la función es continua. El caso d≥1/6 se trata aparte y da directamente a≥1/4+1/6>a_*, así que no hay hueco en la frontera. Los dos empaquetamientos son independientes porque los x_p están en [0,1/2) y los y_p en (1/2,1].
- **Desigualdad final.** 1/48+1/16−d/2+3d²/2≤1/16+O(e) equivale a 72d²−24d+1≤O(e). Las raíces son (2±√2)/12. La menor es simple (derivada ≈−17), lo que da d≥(2−√2)/12−O(e). La mayor, 0,2845, queda fuera de [0,1/6). Así a_*=(5−√2)/12=0,298816 y A(a_*)=0,339494520 (comprobado).
- **Sustitución en (7).** A y B son crecientes en a∈[0,1/2], y a está en el compacto [a_*−O(e),1/2]. La pérdida es O(e)·D/L+O(e)/L=o(1/L).
- **Corolarios.** Con κ=1, h≥(A(a_*)/2−o(1))nt/L². Con θ<A(a_*) el coste sigue siendo del orden t/L. Con θ=A(a_*), los términos κ·A·D/L−A·t/L dejan A(u+o(u))/L, más O(t²/L²)+B/L=o(u/L), así que h≥(A/2−o(1))nu/L². En el centro medio, b=⌈n/2⌉ da a=1/2−O(1/n) y A(1/2)=1−γ. Todo comprobado.

**Conclusión §4:** sin objeción. He buscado contraejemplos en el empaquetamiento (puntos del lado izquierdo a la derecha del centro, el extremo 0, la reflexión y a<1/4) y no he encontrado ninguno.

## 5. Controles

- `python3 -I -B -O verificar.py --self-test`: termina con código 10 y `VIOLATION: endpoint 12 2 1 4 5`, como anuncia el informe.
- Ejecución ordinaria: `CONTROL_OK` y código 0, con stdout_sha256 `0a408ec2…b91a`.
- `packet_gate.py run --script <ruta absoluta>/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` da PASS. stdout_sha256 = 0a408ec2b8635621e909eef2763365520b449c765d7077edd4b6ca77b368b91a y script_sha256 = 3516c765…9244, ambos **idénticos** al recibo congelado.
- `packet_gate.py check --packet-dir … --strict-warnings` da PASS, con 0 errores y 0 avisos. Las constantes figuran como no aportadas.
- El verificador usa `require` y no `assert`, de modo que funciona bajo `-O`. Solo comprueba identidades combinatorias para n≤143 e y≤5, y la aritmética racional de la geometría. No comprueba la asintótica ni las citas, tal como el propio informe declara. Mi juicio no se apoya en él.

## Hallazgos

1. **[wording] W1, §1 «ni siquiera desplazando el centro».** El modelo fija b∈[0,n], así que la frase solo cubre centros dentro del intervalo. Un entero b arbitrario que fije las clases de p≤n/4, con b<0 o b>n, no está tratado. **Reparación:** restringir la frase a «cualquier centro b∈[0,n]» o añadir un argumento para b exterior. He comprobado un esbozo. Para n<b≤2n, las distancias están en [b−n,b−1], y los primos >n/4 junto con los lisos impares dan T≈(5/4 a 3/2)·n/L frente a C≈n/L. Para b muy lejano, la densidad de enteros sin factores en (y,n/4] es ≍1/u≫1/L, mientras que la capacidad es ≤4π(n). Esto sugiere que un centro exterior es peor, pero el esbozo no es una prueba completa para todo b. Basta con la corrección de redacción.
2. **[cosmetic] C1, §2, exponente a=1/2 en (1.6).** El error clásico es exp(−c√log x) con un c que no tiene por qué ser ≥1. Tomado literalmente, a=1/2 no encaja en la hipótesis de (1.6). El propio informe admite cualquier a∈(0,1/2), y Gorodetsky menciona a=3/5. **Reparación:** fijar, por ejemplo, a=2/5. Basta, porque log y es una potencia de L.
3. **[cosmetic] C2.** La uniformidad de o(1/L) en b y en la familia κ=1+O(t/L) es correcta, pero solo está implícita. Conviene decir que la constante de O(t/L) está fijada y que los o(1) dependen solo de ella. La cota d/dw log r=O(log u) es burda (en realidad es O(1)), pero basta.

## Veredicto final

**Sin objeción** a la propuesta C-14 en el modelo definido, con centro b∈[0,n] fijo para y<p≤n/4 y clases libres en (n/4,n]. Quedan una observación de redacción (W1) y dos cosméticas. No hay errores ni contraejemplos. «Sin objeción» no significa «correcto»: es una revisión de una sola familia de modelos.

Los cuatro planos, por separado:
- **Auditoría del proyecto:** manifiesto íntegro, con 10 de 10 huellas, el digest de SHA256SUMS correcto y las huellas de las dos copias del artículo coincidentes.
- **lean_gate:** no aplica. Esta propuesta no tiene declaración en Lean. El `195-serial.log` del manifiesto corresponde a otros módulos y no lo he valorado como evidencia de C-14.
- **Revisión entre familias:** esta revisión (familia Claude) no tiene objeciones. Falta la convergencia con otras familias sobre este mismo digest.
- **Problema original (Erdős 688 (i)/(ii)):** sigue abierto. C-14 solo obstruye un modelo restringido y no acota ε_n.

## Lo que no he comprobado

- Las demostraciones internas de Saias (1.6) y de la proposición A.5 de Gorodetsky. He cotejado el enunciado, las hipótesis y el rango, no la prueba.
- Las constantes implícitas de forma explícita. Todo el control es asintótico.
- El caso de un centro b fuera de [0,n] (véase W1).
- Ninguna formalización en Lean.
- Si la constante a_* es óptima. El informe no lo afirma.

Ficheros de esta revisión: `informe.md`, `primer_veredicto.md`, `comprobacion_revisor.py`, `stdout_ordinario.txt` y `recibo_revisor.json`.
