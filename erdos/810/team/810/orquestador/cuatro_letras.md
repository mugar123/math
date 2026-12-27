# Dos huecos neutrales con perfiles de una sola capa

27-XII-2026. Observación parcial para [las cuatro palabras](../../../notes/ordered-words.md). Sean a,b plantillas binarias uniformes independientes entre sí y de la familia aleatoria E. Se representan las letras 0,1,C,D en cada posición por (b,b), (a,a), (a,b), (b,a), respectivamente. Para i<j se toma H la indicadora de la palabra con C antes del corte i, D después del corte j y 0 en el hueco. Sea H′ la versión con 1 en el hueco. La información exterior comprende E y las dos plantillas fuera del hueco. Condicionalmente a ella H y H′ son independientes de igual media h.

Sea F la información de perfiles de anclas de la primera capa, cuyas palabras usan todas 0 en el hueco, y W=E[H H′|F]. Dado que F sólo consulta la plantilla b en el hueco, se tiene W=E[H h|F]. Así

    Pr(H=1, W≤τ) ≤ Pr(H=1,h≤√τ) + E[H h 1_{W≤τ}]/√τ ≤ 2√τ.

La desigualdad permite controlar la versión del paso (2) de la nota de partida cuando se dispone de la identidad de borrado (1) para los perfiles de una sola capa. No se ha deducido la aproximación en norma de corte de H H′ a partir de tales perfiles. Al incluir anclas de la otra capa deja de valer la independencia indicada. El argumento métrico por Ramsey evita esta cuestión.
