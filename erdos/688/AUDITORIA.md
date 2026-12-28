# Auditoría de Lean · Erdős 688

**2676 teoremas públicos en 550 módulos** con `leanprover/lean4:v4.36.0`.

El script [auditar.py](auditar.py) recompila cada fuente con los avisos tratados como errores y pide a Lean la lista de axiomas de cada teorema público. Rechaza dependencias distintas de `propext`, `Classical.choice` y `Quot.sound`. Cada módulo incluye el SHA-256 de la fuente comprobada.

Este informe comprueba las declaraciones escritas. Las implicaciones condicionales conservan sus hipótesis. Las conjeturas que solo se han definido como proposiciones no se cuentan entre los teoremas.

La ejecución completa se reproduce con `bash verificar.sh`. El resumen matemático está en [RONDA_33.md](RONDA_33.md).

## [APMass.lean](APMass.lean)

`97926984d52c1d6c52eeda651269e52c8ad0878dde0f310378f2aadf07a49943`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.eventual_mixed`](APMass.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.mass_mixed`](APMass.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_mass_bound`](APMass.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_outside`](APMass.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_cover_support`](APMass.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |

## [APModerate.lean](APModerate.lean)

`1289daac44af6ab42e4dfb0249ed2c8ba53f0d048f31e331219fd2fbb053cea3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.upper_card`](APModerate.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventually_high_small`](APModerate.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_pattern_middle`](APModerate.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.limsup_le_of_pattern_bound`](APModerate.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventually_cover_middle`](APModerate.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.limsup_le_of_middle_bound`](APModerate.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.pattern_1865`](APModerate.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |

## [APScales.lean](APScales.lean)

`96a880bf2526861f44e53c6cc2cc8581a1acd2ca465a3fb79f17d556abd870ad`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.scale_pow`](APScales.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.pattern_scale_pow`](APScales.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventually_scale`](APScales.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.short_sum_weight`](APScales.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventually_short_sum`](APScales.lean#L126) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.pattern_short_sum`](APScales.lean#L132) | `Classical.choice`, `Quot.sound`, `propext` |

## [AbelPrime.lean](AbelPrime.lean)

`1e25bd040239c37beaef7cbc8baa4a112bb3f8f5448dc8fbdfb52a1f8eec6cb0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AbelPrime.sum_inv_eq`](AbelPrime.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AbelPrime.abs_sum_inv_sub_log_log_le_of_bounds`](AbelPrime.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AbelPrime.abs_sum_inv_sub_log_log_le`](AbelPrime.lean#L124) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorAverage.lean](AnchorAverage.lean)

`55fc938de1dc1d64ef0d029f08dcce0fd9b07fd23f4ca6c17b2a7a74630d6f92`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.dual`](AnchorAverage.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.paired_sq`](AnchorAverage.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.err_eq`](AnchorAverage.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.total_tally`](AnchorAverage.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.total_retained`](AnchorAverage.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorCriterion.lean](AnchorCriterion.lean)

`ea7a4e650f695e2c34e80faab1a12a658fb98296d939ac4b7441c35a909526ff`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.finite_edges`](AnchorCriterion.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.finite_pair`](AnchorCriterion.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.target_le`](AnchorCriterion.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.finite_shift`](AnchorCriterion.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorFibers.lean](AnchorFibers.lean)

`432dbed9f0ec2ce135ed85eaf74565c77da52ebbb7b4fae206432f18c0fcd078`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.order_edges`](AnchorFibers.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.square_budget`](AnchorFibers.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorPair.lean](AnchorPair.lean)

`48e253f53aa00da76eed8be4b85bfdbcc3c60e36f509f2b9233e22ff08b66475`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.origin_iff`](AnchorPair.lean#L16) | `Quot.sound`, `propext` |
| [`Erdos688.Anchor.flag_assemble`](AnchorPair.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.two_classes`](AnchorPair.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.pair_round`](AnchorPair.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.diag_small`](AnchorPair.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorSelect.lean](AnchorSelect.lean)

`172792f0d40271d191e44aee54919f95ab736199b95c5b727e15e3fbee429964`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.flag_sum`](AnchorSelect.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.mass_square`](AnchorSelect.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.retained_le`](AnchorSelect.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.oversized`](AnchorSelect.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.capped_total`](AnchorSelect.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.select_shift`](AnchorSelect.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorTail.lean](AnchorTail.lean)

`668f0bd5d2b503c8eb27ec1611863b2710e0bc928e2d671234b0d6dc75fcea49`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.degree_round`](AnchorTail.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.pairs_round`](AnchorTail.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.edges_add_lost`](AnchorTail.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.edges_round`](AnchorTail.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.pairs_tail`](AnchorTail.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.edges_trim`](AnchorTail.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorTranslation.lean](AnchorTranslation.lean)

`658c550103f3a9a4160f290bf7fb9e6f8b5048ce484bec0c0859231a1b9b825f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.incident_translate`](AnchorTranslation.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.retained_card`](AnchorTranslation.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.surviving_edges`](AnchorTranslation.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.translation`](AnchorTranslation.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.mem_accepted`](AnchorTranslation.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.count_success`](AnchorTranslation.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.menu_translation`](AnchorTranslation.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.sum_translations`](AnchorTranslation.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [AnchorTriples.lean](AnchorTriples.lean)

`8c251bd9c0da9c21b005048c28b7e62d09e34245bd01251da626e8dabb21ba89`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Anchor.B_eq`](AnchorTriples.lean#L17) | `propext` |
| [`Erdos688.Anchor.B_add`](AnchorTriples.lean#L23) | `propext` |
| [`Erdos688.Anchor.B_mono`](AnchorTriples.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.mem_triples`](AnchorTriples.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.mem_triples_min`](AnchorTriples.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.triples_eq_image`](AnchorTriples.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.card_triples`](AnchorTriples.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.triples_filter`](AnchorTriples.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.position_unique`](AnchorTriples.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.edge_source`](AnchorTriples.lean#L113) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.edges_card_le`](AnchorTriples.lean#L123) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.edges_card`](AnchorTriples.lean#L130) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Anchor.edges_cut`](AnchorTriples.lean#L142) | `Classical.choice`, `Quot.sound`, `propext` |

## [ArcCounts.lean](ArcCounts.lean)

`e7b299c2be38abf6d2925387b3cc1dd9e117da5e0bc4cd8cfc09ad1de39dd387`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Arc.hit_center`](ArcCounts.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.triple_same`](ArcCounts.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.through_ok`](ArcCounts.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.mem_sites`](ArcCounts.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.triples_card`](ArcCounts.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.pairs_card`](ArcCounts.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.through_one_label`](ArcCounts.lean#L140) | `Quot.sound`, `propext` |
| [`Erdos688.Arc.singles_card`](ArcCounts.lean#L143) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.degree_center`](ArcCounts.lean#L178) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.degree_other`](ArcCounts.lean#L186) | `Classical.choice`, `Quot.sound`, `propext` |

## [ArcLine.lean](ArcLine.lean)

`2686590e7ea46a0fa7d7de4ec14e47f473b84b117c63a6215768c2eac5e4452e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Arc.signal_shape`](ArcLine.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.signal_sum`](ArcLine.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.shift_sum`](ArcLine.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.line_correlation`](ArcLine.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.equal_weight_correlation`](ArcLine.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |

## [ArcModel.lean](ArcModel.lean)

`8f3b845c4db73a322ab23a37860c93079099b589dab8e4066d92bedfb79ccbbb`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Arc.blocks_card`](ArcModel.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.sites_card`](ArcModel.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.loss_formula`](ArcModel.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.loss_bound`](ArcModel.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.degree_law`](ArcModel.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.laws_of_parameters`](ArcModel.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.finite_table`](ArcModel.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.finite_table_size`](ArcModel.lean#L97) | `Classical.choice`, `Quot.sound`, `propext` |

## [ArcParameters.lean](ArcParameters.lean)

`3dc52433e3dc8647aa033221bdf53157cda4c3a91c1cf87721c589cfe060696c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Arc.Regular.linear`](ArcParameters.lean#L38) | `Quot.sound`, `propext` |
| [`Erdos688.Arc.Regular.add_ne`](ArcParameters.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.Apart.flip`](ArcParameters.lean#L47) | `Quot.sound`, `propext` |
| [`Erdos688.Arc.Apart.different`](ArcParameters.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.exists_parameters`](ArcParameters.lean#L155) | `Classical.choice`, `Quot.sound`, `propext` |

## [ArcRigidity.lean](ArcRigidity.lean)

`2425ad5fe8aeea3244abab9d16fc9a7aa8e5e274e731d72159fa00785eceacaa`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Arc.curve_sub`](ArcRigidity.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.curve_inj`](ArcRigidity.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.label_inj`](ArcRigidity.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.label_sub`](ArcRigidity.lean#L42) | `Quot.sound`, `propext` |
| [`Erdos688.Arc.pair_rigid`](ArcRigidity.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Arc.triple_rigid`](ArcRigidity.lean#L122) | `Classical.choice`, `Quot.sound`, `propext` |

## [BandFusion.lean](BandFusion.lean)

`e49553a1fb869ce2ee3115c07c79d61b6c94af67b88a29b8a70a5f1ff0e9fb7a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.degree_partition`](BandFusion.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.dispersed_of_range`](BandFusion.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.dispersed_join`](BandFusion.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.dispersed_0388`](BandFusion.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [BandLimit.lean](BandLimit.lean)

`7d2f39e4ac4f54baca65244894dd1adf42fb5f8616b5029b6d3f5aa7b3969557`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.eventually_band_mass_lt`](BandLimit.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_mass`](BandLimit.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_length_pow`](BandLimit.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_length`](BandLimit.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_round`](BandLimit.lean#L101) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_floor`](BandLimit.lean#L136) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_ceil`](BandLimit.lean#L144) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_classes`](BandLimit.lean#L153) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.primes_eq_band`](BandLimit.lean#L161) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.smallPrimes_eq_band`](BandLimit.lean#L170) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_capacity`](BandLimit.lean#L174) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_incidences`](BandLimit.lean#L179) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_simpleSum`](BandLimit.lean#L184) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_length_product`](BandLimit.lean#L199) | `Classical.choice`, `Quot.sound`, `propext` |

## [BandLoss.lean](BandLoss.lean)

`2c8b583fa26212cb1434a818ecd0cd2644ec65fe27a56e1592c3e3e441ab4980`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Redundancy.lost_le`](BandLoss.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.finite_band_loss`](BandLoss.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.dyad_uniform`](BandLoss.lean#L135) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.uniform_lost`](BandLoss.lean#L212) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.uniform_capacity_loss`](BandLoss.lean#L245) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.uniform_cover_capacity`](BandLoss.lean#L254) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.uniform_cut_test`](BandLoss.lean#L272) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.critical_cover_capacity`](BandLoss.lean#L279) | `Classical.choice`, `Quot.sound`, `propext` |

## [BandPressure.lean](BandPressure.lean)

`7207ffdc26659fa045335ebecf4ab42c65a1729c392a66d7a7032bd3eb995f3c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.split_hits`](BandPressure.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.pressure_point`](BandPressure.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.pressure_facts`](BandPressure.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.upper_pairs`](BandPressure.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.pressure_margin`](BandPressure.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |

## [BandProducts.lean](BandProducts.lean)

`e1dddeeafac6733632dea9c4d7f3cf707d8f70621c428bbc02832b931d6b5bf6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.eventually_band_product`](BandProducts.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_small_product`](BandProducts.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_rect_product`](BandProducts.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_extra_rect_product`](BandProducts.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |

## [BandSparse.lean](BandSparse.lean)

`3167c40ca9d851dbd479deb8aa20d2e6915c85c5a8a09d57c29bc3797a7ecc4c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.demanded_hits`](BandSparse.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.sparse_pressure`](BandSparse.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.demanded_mass`](BandSparse.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.holes_of_sparse_demand`](BandSparse.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.support_036`](BandSparse.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.both_supports`](BandSparse.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |

## [Bands.lean](Bands.lean)

`8ae0a659fb62648b659794a73f9b72e959bd9439eed7545de294c5b72a847c8b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.mem_band`](Bands.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.count_small`](Bands.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_band_mass`](Bands.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_band_length`](Bands.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.floor_loss`](Bands.lean#L89) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_band_sum`](Bands.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.left_set_eq`](Bands.lean#L134) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.right_set_eq`](Bands.lean#L150) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_left`](Bands.lean#L171) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_right`](Bands.lean#L181) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_product`](Bands.lean#L191) | `Classical.choice`, `Quot.sound`, `propext` |

## [Baseline.lean](Baseline.lean)

`ed16fa3ce159906fc4459a4a3bb33abab0638d60f3c1bc40bd16d23d0a0b8c2b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Baseline.capacity_of_cover`](Baseline.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Baseline.eventual_no_cover`](Baseline.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Baseline.eventual_sup_le`](Baseline.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Baseline.limsup_le_exp_neg_one`](Baseline.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |

## [Blueprint.lean](Blueprint.lean)

`12674160fac212935bc5789853dfa612b9c9f90a65dc1235bd4c4a4c9f08ff0f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Blueprint.no_cover_iff`](Blueprint.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Blueprint.target_iff_no_counterexample`](Blueprint.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [Capacity.lean](Capacity.lean)

`51837bdb6752636882ea09e4b073e8abe127f3a1dccf9def8b34abcb2644b590`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeBridge.capacity_le_mass`](Capacity.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.primeIndicator_sum_eq`](Capacity.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.log_capacity_lt`](Capacity.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.primeCounting_ratio_upper`](Capacity.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.abel_upper`](Capacity.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_count_small`](Capacity.lean#L122) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_reciprocalMass_le`](Capacity.lean#L134) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_capacity_le`](Capacity.lean#L166) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterConstruction.lean](CenterConstruction.lean)

`9a2dc161db8d2255a6cd50115128e31d50dfac11ded202f078053c7ce4852199`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.smooth_gap_limit`](CenterConstruction.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.construction_margin`](CenterConstruction.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.construction_of_matchings`](CenterConstruction.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.conditional_8032`](CenterConstruction.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterCuts.lean](CenterCuts.lean)

`7d5a404c9a375bbf69b0f2bb2a49c3a9892ff58b79286d29a42ab7d35f3e716c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.cut_necessary`](CenterCuts.lean#L325) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.cut_tail_necessary`](CenterCuts.lean#L339) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.cutBudget_limit`](CenterCuts.lean#L386) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.cut_obstruction`](CenterCuts.lean#L400) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.cut_obstruction_of_tendsto`](CenterCuts.lean#L426) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.cutBound_six`](CenterCuts.lean#L433) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.sixth_obstruction`](CenterCuts.lean#L436) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterDistribution.lean](CenterDistribution.lean)

`7c76c6c1d8c6f45bdc3fb8464dfebe760f5720e85b501b285624eed20a5360e0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.ramp_limit`](CenterDistribution.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.radius_le`](CenterDistribution.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.demand_limit`](CenterDistribution.lean#L95) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterExample.lean](CenterExample.lean)

`2a8034735c71954856129e3f08b23c535073a86ba608d7cd3acda610ac5f8890`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.realize71`](CenterExample.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.cap71`](CenterExample.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.impossible71`](CenterExample.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.fixed71_iff`](CenterExample.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.cover71`](CenterExample.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterLimit.lean](CenterLimit.lean)

`9e6830f8cdd3f460115e8a2ee100b267e09c8b35c48185d816ab6914d6e9d05a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.critical_range`](CenterLimit.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.critical_eq`](CenterLimit.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.critical_bounds`](CenterLimit.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.eventual_obstruction`](CenterLimit.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.eventual_no_centered`](CenterLimit.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.smooth_obstruction`](CenterLimit.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterMatching.lean](CenterMatching.lean)

`2d5869b53d403a24a35d42d25557550271cfe97b302de58db46eea5ceb8c2bdf`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.paired_assignable`](CenterMatching.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.assignable_paired`](CenterMatching.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.assignable_iff_paired`](CenterMatching.lean#L139) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.centered_iff_paired`](CenterMatching.lean#L142) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.paired_cover`](CenterMatching.lean#L162) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.paired_exponent`](CenterMatching.lean#L166) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.paired_exponent_strict`](CenterMatching.lean#L170) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterMoves.lean](CenterMoves.lean)

`f1731b550369c8b6edaf6dd71360b58e2a1db5fff80430cf1f38909c7140a162`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.obligations_card`](CenterMoves.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.obligation_or_fixed`](CenterMoves.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Move.points_card`](CenterMoves.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Move.legal_points`](CenterMoves.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Packing.moved_card`](CenterMoves.lean#L125) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Packing.remaining`](CenterMoves.lean#L137) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Packing.cover`](CenterMoves.lean#L148) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.move_and_pair`](CenterMoves.lean#L175) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterParity.lean](CenterParity.lean)

`71264cb49df023d542c95e269d78a67350a7485ed9edda64f089df25dfe2de9b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.parity_necessary`](CenterParity.lean#L163) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.parity_obstruction`](CenterParity.lean#L195) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterPrimes.lean](CenterPrimes.lean)

`85c7f4edb8daa208ca93031e41eff56572165652e17e772ae7b527f3021336c0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.prime_fraction`](CenterPrimes.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.prime_cumulative`](CenterPrimes.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.free_count`](CenterPrimes.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.budget_limit`](CenterPrimes.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterSmooth.lean](CenterSmooth.lean)

`9eef9d7d8c89af0e61d4cca38d2b97f1c4bf25fbf2e643b9c435375ebf73d8a8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.mem_gap_off_mid`](CenterSmooth.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.mem_gap_mid`](CenterSmooth.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.smooth_gap_count`](CenterSmooth.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.smooth_central`](CenterSmooth.lean#L196) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterUniform.lean](CenterUniform.lean)

`0d53a452063c04c3681e0a418c6278a857fa7e6ac3bc2e4c2dc3f893ad87e7c9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.cutBound_le`](CenterUniform.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.variable_cut_obstruction`](CenterUniform.lean#L137) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.SmoothLaw.tendsto_atTop`](CenterUniform.lean#L215) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.fixed_cut_obstruction`](CenterUniform.lean#L251) | `Classical.choice`, `Quot.sound`, `propext` |

## [CenterWeights.lean](CenterWeights.lean)

`92345d591662314062d131a5bfde083e13bc5b4a697426b784aecb5ded6c3f45`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.demand_nonneg`](CenterWeights.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.class_budget`](CenterWeights.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.weighted_necessary`](CenterWeights.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.centered_assignable`](CenterWeights.lean#L116) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.centered_necessary`](CenterWeights.lean#L130) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.centered_cover`](CenterWeights.lean#L138) | `Classical.choice`, `Quot.sound`, `propext` |

## [ChainCount.lean](ChainCount.lean)

`59059d36793fbac9d9262db3fc57613c30a3f8ec5fd2528fdf4ee1320cb919b6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.mem_joined`](ChainCount.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.joined_lower`](ChainCount.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.chain_lower`](ChainCount.lean#L136) | `Classical.choice`, `Quot.sound`, `propext` |

## [ColorPairs.lean](ColorPairs.lean)

`eaef0ac45a17dfb67f7f633a33663ec57d762d83b0157b20eaec0c99b8d1a2c6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Color.colorHits_sum`](ColorPairs.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.same_bound`](ColorPairs.lean#L106) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.same_lower`](ColorPairs.lean#L118) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_same`](ColorPairs.lean#L140) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.same_lower_six`](ColorPairs.lean#L146) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_same_six`](ColorPairs.lean#L168) | `Classical.choice`, `Quot.sound`, `propext` |

## [ColorTight.lean](ColorTight.lean)

`737458dd6b5044619be913bc4d827314f965fb50677ec1ca976fbdc2562f0317`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Color.eventually_same_gt`](ColorTight.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_same_rat`](ColorTight.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.log_small_sq_precise`](ColorTight.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_same_precise`](ColorTight.lean#L97) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_same_tight`](ColorTight.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.log_capacity_precise`](ColorTight.lean#L109) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_capacity_precise`](ColorTight.lean#L114) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_capacity_tight`](ColorTight.lean#L122) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoreBound.lean](CoreBound.lean)

`22bd08d126c1e452b1ae198c797cbc9d2844b3cd5efe9e7fa5a5df45582b5dd4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.error_sum`](CoreBound.lean#L10) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.coherent_loss`](CoreBound.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.uniform_gap`](CoreBound.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.coherent_finite`](CoreBound.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoreEnergy.lean](CoreEnergy.lean)

`325444e87b35e4baaaa5fb231bd69c5e6423ff4c5b2fc356f7dce7ad1d0eba18`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.errors_nonneg`](CoreEnergy.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.degree_of_charge`](CoreEnergy.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.large_companion`](CoreEnergy.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.coherent_of_error`](CoreEnergy.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.coherent_point`](CoreEnergy.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoreLimit.lean](CoreLimit.lean)

`c14bf8d19bcc4b481104b820dc1b8a1fd5354e2cbf869ccb1c745996e2ebd450`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.energy_cap`](CoreLimit.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.eventual_core`](CoreLimit.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoreScale.lean](CoreScale.lean)

`90dc1d27c55bb68fe7ab55daf77f95a35d03e4f9890bb13b45b9f7d0a7a6720c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.cubic_scale`](CoreScale.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.budget_bound`](CoreScale.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.core_rate_zero`](CoreScale.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.count_from_core`](CoreScale.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoreThreshold.lean](CoreThreshold.lean)

`a42411442948823601c1789d216023664beb0ebb787c46d47aa966d110b43022`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.band_core`](CoreThreshold.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.core_threshold`](CoreThreshold.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoverCut.lean](CoverCut.lean)

`656bb7e407bf905ab78a126ba63d4674bc6191f172402f6d0d4294f105dd3f33`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CoverMask.log_cut_iff`](CoverCut.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.lower`](CoverCut.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.successor_iff`](CoverCut.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.exact_at`](CoverCut.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.exact_five`](CoverCut.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoverData.lean](CoverData.lean)

`1e6cd096f40174947fd15dea0abb83d347d0673eb103f09f4effcfcd4129966f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CoverMask.cover_239_682`](CoverData.lean#L1367) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.exponent_239_682`](CoverData.lean#L1512) | `Classical.choice`, `Quot.sound`, `propext` |

## [CoverMask.lean](CoverMask.lean)

`abfb8666c36a774344b850f1e864fff4c5a2de8413df9dd1bc74d64af80c970c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CoverMask.trial_ok`](CoverMask.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.prime_ok`](CoverMask.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.line_ok`](CoverMask.lean#L54) | `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.bits_ok`](CoverMask.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.check_ok`](CoverMask.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.boundary_tests`](CoverMask.lean#L123) | `propext` |

## [CoverRecords.lean](CoverRecords.lean)

`0b2fe9672d377bdf309ee4ccf6e51105803e3a31c2a540249b3a9c0d6759407f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CoverMask.cover_733`](CoverRecords.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.exponent_733`](CoverRecords.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.cover_1879`](CoverRecords.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CoverMask.exponent_1879`](CoverRecords.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |

## [CriticalLoad.lean](CriticalLoad.lean)

`c92deb8f8c6ed3f0a45410aa0ef025fd41f8566abb27bd25d209a820fe3025dc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.positive_forces`](CriticalLoad.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.load_vs_excess`](CriticalLoad.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.load_facts`](CriticalLoad.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_load`](CriticalLoad.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_low_load`](CriticalLoad.lean#L111) | `Classical.choice`, `Quot.sound`, `propext` |

## [CriticalMiddle.lean](CriticalMiddle.lean)

`0fdfaeb757ab3a7dd97f24c1ae272fedfe94da5687338af33c6429e3ea76d543`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.critical_subset`](CriticalMiddle.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_critical_load`](CriticalMiddle.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_critical_support`](CriticalMiddle.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_critical_mass`](CriticalMiddle.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.critical_141`](CriticalMiddle.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.critical_139`](CriticalMiddle.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.limsup_le_of_critical_bound`](CriticalMiddle.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |

## [CrossCut.lean](CrossCut.lean)

`1bcd7d04a2e4d292d77e107b96957eaa6f9a8740fd728f4f282f12ae442ecbd0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CrossCut.point`](CrossCut.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.low_le_lost`](CrossCut.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.lost_le_total`](CrossCut.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.low_le_budget`](CrossCut.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.eventual_cover_bound`](CrossCut.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.eventual_holes`](CrossCut.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.eventual_sup_of_low`](CrossCut.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.limsup_of_low`](CrossCut.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.split_disjoint`](CrossCut.lean#L104) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.split_subset`](CrossCut.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CrossCut.limsup_of_split`](CrossCut.lean#L123) | `Classical.choice`, `Quot.sound`, `propext` |

## [Crowded.lean](Crowded.lean)

`3936c938b964c7be76f5c6ff1a696599efbe461f6a04a3dd5b5494d5877d919b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Stair.eventual_eleven`](Crowded.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventual_cover_eleven`](Crowded.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.sum_charge`](Crowded.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventual_weighted_error`](Crowded.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventual_weighted_bound`](Crowded.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |

## [CutBridge.lean](CutBridge.lean)

`e67d711f00262730b771cdbafbd91a2e742e6e52ad144c879163e76b95342a1f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeBridge.cut_iff`](CutBridge.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.exists_covers_iff_prop`](CutBridge.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.exists_covers_iff_lt_sup`](CutBridge.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.sup_le_of_cover_estimates`](CutBridge.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_sup_le_of_cover_estimates`](CutBridge.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.limsup_le_of_cover_estimates`](CutBridge.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.limsup_le_of_estimates`](CutBridge.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |

## [CutEstimateFinite.lean](CutEstimateFinite.lean)

`3b794ad4b68ff52b828c6d8853751a9445d7cd90b4f5a9a1e8c6cff6848d6b76`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CutEstimate.covered_bound`](CutEstimateFinite.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.uniform_test`](CutEstimateFinite.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.upper`](CutEstimateFinite.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.lower`](CutEstimateFinite.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [CutEstimateLimit.lean](CutEstimateLimit.lean)

`fad8fe65a7f0589ac9d5ea1b53b8a8483a1d8443183f793342bb361e9d45c6e5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CutEstimate.eventually_upper`](CutEstimateLimit.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.eventually_lower`](CutEstimateLimit.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.eventually_power`](CutEstimateLimit.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [CutEstimateMass.lean](CutEstimateMass.lean)

`fa3b4dc3d41c69b57fd5db9cb24cdd823cab9498d5f75458e9861a19369bfb7a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CutEstimate.band_error`](CutEstimateMass.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.tail_error`](CutEstimateMass.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.mass_needed`](CutEstimateMass.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.count_cost`](CutEstimateMass.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [CutEstimatePower.lean](CutEstimatePower.lean)

`ea899dcd44e6bba2c54eb3ef63b9c4049d05790290f76cac00fad4020a69fb75`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CutEstimate.power_shift`](CutEstimatePower.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.power_upper_of`](CutEstimatePower.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.power_lower_of`](CutEstimatePower.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.power_upper`](CutEstimatePower.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.power_lower`](CutEstimatePower.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.explicit_bounds`](CutEstimatePower.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.upper24`](CutEstimatePower.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.lower24`](CutEstimatePower.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.power_upper24`](CutEstimatePower.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.power_lower24`](CutEstimatePower.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |

## [CutEstimateScale.lean](CutEstimateScale.lean)

`3caa52dc1b0b523f642e64c9e82cca956c262c899d69c0293cfcf024df412d52`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.CutEstimate.scale_of_power`](CutEstimateScale.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.finite_scale`](CutEstimateScale.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.eventually_scale`](CutEstimateScale.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.exp_fifteen_lt`](CutEstimateScale.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.CutEstimate.numerical_scale`](CutEstimateScale.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleBill.lean](CycleBill.lean)

`69ec2bda2daa4327a7f51a13de1281b0dd33901ea621cd773d4991d23222cd1f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.marks_nn`](CycleBill.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.marks_eq`](CycleBill.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.charge_nn`](CycleBill.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.charge_le`](CycleBill.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.pay_edge`](CycleBill.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.pay_symbol`](CycleBill.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleConflict.lean](CycleConflict.lean)

`9e6eb9ce88141d1bab009128a67aaabc17a4d15ca6d8a5197fa14fc7511e4c24`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.fee_eq`](CycleConflict.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.fee_nonneg`](CycleConflict.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.fee_le`](CycleConflict.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.edge_total`](CycleConflict.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.symbol_total`](CycleConflict.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.edge_conflict`](CycleConflict.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.symbol_conflict`](CycleConflict.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleFind.lean](CycleFind.lean)

`f9a5edbba80ec5590c97bcc49d008acc3996ded72a52ed306939d8432c919069`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.Paint.due`](CycleFind.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.no_clean`](CycleFind.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.exists_clean`](CycleFind.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Clean.separated`](CycleFind.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Clean.injective`](CycleFind.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleGraph.lean](CycleGraph.lean)

`1dfd8b00e41d8551502b466a38c14c0258ae83a97260fff8fc6e192aa9299312`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.LocalGraph.paint`](CycleGraph.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.LocalGraph.rainbow`](CycleGraph.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.LocalGraph.fourteen`](CycleGraph.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleMark.lean](CycleMark.lean)

`e67fce23f89fa59052d49a5b77590cd156def475e94e70ec7e3f0e725c4323a0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.word_split`](CycleMark.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.word_cut`](CycleMark.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.word_const`](CycleMark.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.word_mark`](CycleMark.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.lap_marks`](CycleMark.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.lap_marks_symbol`](CycleMark.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleMoment.lean](CycleMoment.lean)

`df6963c415fbe2d83573362dd9661a34d287718b9c99ae95bec897e160c1070d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.moment_zero`](CycleMoment.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.moment_gram`](CycleMoment.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.moment_nonneg`](CycleMoment.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.trace_scale`](CycleMoment.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.moment_scale`](CycleMoment.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.descend`](CycleMoment.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.moment_ratio`](CycleMoment.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleNormalize.lean](CycleNormalize.lean)

`e3f693c2d4c1908a492cfea2fbe865d0bfc1aa211bf1301c8c1ac3f32b3c5410`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.moment_one`](CycleNormalize.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.adj_sym`](CycleNormalize.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.adj_nn`](CycleNormalize.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.adj_mem`](CycleNormalize.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.adj_fixed`](CycleNormalize.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.adj_diag`](CycleNormalize.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.adj_moment`](CycleNormalize.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |

## [CyclePaint.lean](CyclePaint.lean)

`3eff9e9e49cdd246cde9146cac484837cf2259b0243e493d2f9984bdda5b2695`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.NonnegEntries.mul`](CyclePaint.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.NonnegEntries.pow`](CyclePaint.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.edge_sym`](CyclePaint.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.symbol_sym`](CyclePaint.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.edge_nn`](CyclePaint.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.symbol_nn`](CyclePaint.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.edge_off`](CyclePaint.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.sum_edge`](CyclePaint.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.symbol_zero`](CyclePaint.lean#L111) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.symbol_off`](CyclePaint.lean#L122) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.Paint.sum_symbol`](CyclePaint.lean#L136) | `Classical.choice`, `Quot.sound`, `propext` |

## [CyclePaths.lean](CyclePaths.lean)

`5fdf6824b9de9582545a27785118a70bfc48c404fedfab93f793da63e3101597`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.split_paths`](CyclePaths.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.chain_step`](CyclePaths.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.chain_total`](CyclePaths.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.lap_eq_chain`](CyclePaths.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.lap_total`](CyclePaths.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.lap_power`](CyclePaths.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.lap_nonneg`](CyclePaths.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |

## [CyclePeel.lean](CyclePeel.lean)

`2484329babdbac1cf94c7b1598b9dd5180c16d8ea78c35c0864a2a404bb858c3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.LocalGraph.loopless`](CyclePeel.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.LocalGraph.add_vertex`](CyclePeel.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.restrict_card`](CyclePeel.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.LocalGraph.restrict`](CyclePeel.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.LocalGraph.peel`](CyclePeel.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.LocalGraph.from_sum`](CyclePeel.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |

## [CycleTrace.lean](CycleTrace.lean)

`02543fe53e4851fa6f012d76f1d95b5fb8ad49c17b11ae9ddf0894fb645a40e5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Cycle.ins_comm`](CycleTrace.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.trace_squares`](CycleTrace.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.trace_mid`](CycleTrace.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.ins_frob`](CycleTrace.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.ins_mid`](CycleTrace.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.convex_end`](CycleTrace.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.ins_even`](CycleTrace.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Cycle.ins_interpolate`](CycleTrace.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |

## [DenseDivisor.lean](DenseDivisor.lean)

`d33bd08857d077597f6b17904ee6046ed95989673aed625add9984a94f24da2f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dense.spread_one`](DenseDivisor.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.spread_mul`](DenseDivisor.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.spread_divisor`](DenseDivisor.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.spread_lcm`](DenseDivisor.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |

## [DenseMargin.lean](DenseMargin.lean)

`d566e593f2a986c47397d059a290cc688127b87ae7b333f97511112401dda8f8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dense.admissible`](DenseMargin.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.tangent`](DenseMargin.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.loss`](DenseMargin.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.survival_margin`](DenseMargin.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |

## [DensePrime.lean](DensePrime.lean)

`a45da534e37a55a80b897d51cebd04c5adc41bf89980707a55ee0415760e7ebd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dense.prime_gap`](DensePrime.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.below`](DensePrime.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.dominant`](DensePrime.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [DenseRange.lean](DenseRange.lean)

`32b4c2bb50448ed260b82799df2d14f939716bba556b3ceeed7c04bc206a5080`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dense.downward`](DenseRange.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.upper`](DenseRange.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.above`](DenseRange.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.level`](DenseRange.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.ordered_support`](DenseRange.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.square_support`](DenseRange.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |

## [DenseResult.lean](DenseResult.lean)

`0f79701ad2466b1a0346975087502f0039b441ca8e4fb7cee85d8ff9271fa501`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dense.power_square`](DenseResult.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.Scale.normal`](DenseResult.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.Scale.last_factor`](DenseResult.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.Scale.separate`](DenseResult.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.strip_control`](DenseResult.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.strip_last`](DenseResult.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dense.unique_end`](DenseResult.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |

## [DilationBound.lean](DilationBound.lean)

`c361035b3b02b80f97986b78463ff33aecab02189bf852da6a881824919013c4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dilation.loss_nonneg`](DilationBound.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.loss_zero`](DilationBound.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.partial_bound`](DilationBound.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.few_mono`](DilationBound.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.full_bound`](DilationBound.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [DilationDeal.lean](DilationDeal.lean)

`637ed8bbd67bf5ac0ff37f894605fe58c4a29d2ec4f18a6adbb5a85c2a7e55c3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dilation.avg_sub`](DilationDeal.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.avg_sum`](DilationDeal.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.avg_choice`](DilationDeal.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.miss_sum`](DilationDeal.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.live_le`](DilationDeal.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.averaged_reassign`](DilationDeal.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [DilationLayers.lean](DilationLayers.lean)

`efece372f2ac13b06b5d579c6e9876ae7df65bf796303c12ec2ea9bd6c971d42`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dilation.free_union`](DilationLayers.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.free_sum`](DilationLayers.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.band_union`](DilationLayers.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.factor_pos`](DilationLayers.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |

## [DilationNumber.lean](DilationNumber.lean)

`95d51064893836fe692369b69b76fdf6398bf35d68969a324951c72d5a4892ba`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dilation.allowance_lower`](DilationNumber.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.exact_threshold`](DilationNumber.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.exact_transfer`](DilationNumber.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.log_four_thirds_lower`](DilationNumber.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.simple_rate_upper`](DilationNumber.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.simple_threshold`](DilationNumber.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.simple_transfer`](DilationNumber.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |

## [DilationPart.lean](DilationPart.lean)

`d91bd70d5ce4ca4c61bf67ddf427df7bd6cb87ca94c29b052df66d693f902a39`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dilation.release_mono`](DilationPart.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.drop_survivors`](DilationPart.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.partial_reassign`](DilationPart.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.cast_deficit`](DilationPart.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [DilationThreshold.lean](DilationThreshold.lean)

`65e14307b11ab0f0d1941a44b6240498fc70beff126313d1196f0aa619c0509a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dilation.law_transfer`](DilationThreshold.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.better_factor`](DilationThreshold.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.improved_transfer`](DilationThreshold.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dilation.monotone_law`](DilationThreshold.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [Dispersion.lean](Dispersion.lean)

`040f3238a4525a5f14c83917b7f4397acef16fe37fd9f4842260b655e24f2449`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Dispersion.holes_bound`](Dispersion.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dispersion.few_exceptions`](Dispersion.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Dispersion.stability`](Dispersion.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |

## [DualBox.lean](DualBox.lean)

`7083d649ffc67c1d2d75bbc973225e5cf1ab3c52f836b874c1671c6b8f64a24a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.loads_compact`](DualBox.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.loads_convex`](DualBox.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.separated`](DualBox.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |

## [DualCut.lean](DualCut.lean)

`a530e0d8b8c7fcb81b8fa8af2991b6677247731a22b9469a3821a38563630b57`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.critical_certificate`](DualCut.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.jump`](DualCut.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.exact_jump`](DualCut.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |

## [DualLevels.lean](DualLevels.lean)

`12ea6378ccfe240e05770c24943264afc452972f3f7643de731a3ddcab99aba0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.expand_axes`](DualLevels.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.evaluate`](DualLevels.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.coeff_nonneg`](DualLevels.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.coeff_mass`](DualLevels.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |

## [DualPrice.lean](DualPrice.lean)

`d67a5bb522e881ca2940b51b220aefec163201b0a14282e1eb01f564b27bfe07`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.normalized`](DualPrice.lean#L11) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.certificate_of_failure`](DualPrice.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |

## [DualRows.lean](DualRows.lean)

`158dd1cb078974513cc183df90c2ee2a5bc6e5ad2d020c3893b9093264f4d2af`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.maximizing`](DualRows.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.chosen_price`](DualRows.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.maximum_price`](DualRows.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |

## [DualSpace.lean](DualSpace.lean)

`0fdd45921dbbc0f0a8d30b12d3073cb414425338bb269b050761e6b6f3142fe0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.box_single`](DualSpace.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.box_valid`](DualSpace.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.box_compact`](DualSpace.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.box_convex`](DualSpace.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |

## [DualStrict.lean](DualStrict.lean)

`ebfac367e7dab076f144a48b6d243afa9b88906293e6251e132034c6ccdd71ad`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.failure_iff`](DualStrict.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.feasible_iff`](DualStrict.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.one_position`](DualStrict.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |

## [Dyadic.lean](Dyadic.lean)

`62cc3038f108f59f091f50131bf80c86b48d76105483f7198ce70e189d59760e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Redundancy.mem_S`](Dyadic.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.y_le`](Dyadic.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_y_lower`](Dyadic.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_square_le`](Dyadic.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_double_le`](Dyadic.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_admissible`](Dyadic.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_card_lower_real`](Dyadic.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_card_lower`](Dyadic.lean#L125) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_card_square`](Dyadic.lean#L131) | `Classical.choice`, `Quot.sound`, `propext` |

## [EdgeCoeff.lean](EdgeCoeff.lean)

`09793ce0a8ed00382ffd61aae255b64aec3c98850784f71bc342eb3ec8f01206`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Edge.coefficient_pos`](EdgeCoeff.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Edge.with_coefficient`](EdgeCoeff.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Edge.scaled`](EdgeCoeff.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [EdgePower.lean](EdgePower.lean)

`279731ea20a47d447f7447799a47c5a6790d4b7a403287992a284f0ccb2b608a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Edge.cost`](EdgePower.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Edge.endpoint`](EdgePower.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Edge.separation`](EdgePower.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |

## [EdgeResult.lean](EdgeResult.lean)

`ac9eb89180b11964ee7ac0fbbb0491b4e07487dc56ccd89482bb998986d1326e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Edge.positive`](EdgeResult.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Edge.witness`](EdgeResult.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |

## [EdgeTrim.lean](EdgeTrim.lean)

`ac9b82da436342e07dc39eed45da90d01fa35b2aa5397d64e1b1e2f17aa77930`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Edge.from_triples`](EdgeTrim.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |

## [EightAfter.lean](EightAfter.lean)

`315d900711b838aaed8e1ea2d159e02db6487a7339524fecf1792ef5049e1b2a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Eight.sum_after`](EightAfter.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.robust_eight`](EightAfter.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.abundant_eight`](EightAfter.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |

## [EightCost.lean](EightCost.lean)

`5d30457aa92c83c606b4a7f7f3aa040d43023659bf687f5b128a311f3bbf2b32`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Eight.pair_cost`](EightCost.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.fan_cost`](EightCost.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.band_budget`](EightCost.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.bill_cost`](EightCost.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.bill_small`](EightCost.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |

## [EightLinks.lean](EightLinks.lean)

`c5444662d07b2e905129d92f69ae0314a59274e7fc42fdddf7e9bf106425af29`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Eight.mem_labels`](EightLinks.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.stair_product`](EightLinks.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.stair_hit`](EightLinks.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.link_info`](EightLinks.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.links_card`](EightLinks.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.links_sum`](EightLinks.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |

## [EightMatching.lean](EightMatching.lean)

`424e0297a15b3f278f4087b8def8b24b78c20541e22b416821b32e216686c153`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Eight.used_bound`](EightMatching.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.insert_eight`](EightMatching.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.disjoint_eight`](EightMatching.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.cover_matching`](EightMatching.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |

## [EightRows.lean](EightRows.lean)

`6916b9312b895638679b943acbed0bd906f49553f3217c03ea935966d814dc58`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Eight.fan_bound`](EightRows.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.links_split`](EightRows.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.link_mate`](EightRows.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.fan_off`](EightRows.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |

## [EightSelect.lean](EightSelect.lean)

`c7109d89c99c19968e2546eec27c0ea604a117a8dc0154fb81277d445919c05c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Eight.union_weight`](EightSelect.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.reserved_mass`](EightSelect.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.target_square`](EightSelect.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Eight.next_eight`](EightSelect.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [Eleven.lean](Eleven.lean)

`a96aef645742e5e1862d8708c3d2edae3ddb81d0e544c89d33420905f702e47f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Stair.floor_crossing`](Eleven.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.floor_half`](Eleven.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.half_joint`](Eleven.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.zero_holes`](Eleven.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.short_hits_outside`](Eleven.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.move_short`](Eleven.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.mem_crowded`](Eleven.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.crowded_mass`](Eleven.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.crowded_of_cover`](Eleven.lean#L110) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventual_holes_ten`](Eleven.lean#L119) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventual_holes_five`](Eleven.lean#L133) | `Classical.choice`, `Quot.sound`, `propext` |

## [ElevenBandCost.lean](ElevenBandCost.lean)

`86e08a10ae22094a0dcc110a6f0f095b314ca27666e45a89be98234bad5770b3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.low_product`](ElevenBandCost.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.low_charge`](ElevenBandCost.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.pair_as_real`](ElevenBandCost.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.low_limit`](ElevenBandCost.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [ElevenColumns.lean](ElevenColumns.lean)

`299f936db8955ab5192c2b9233f1440dc4350cb9bee3b83cffec661b880d9be4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.late_one`](ElevenColumns.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.correction`](ElevenColumns.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.late_sum`](ElevenColumns.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |

## [ElevenCost.lean](ElevenCost.lean)

`3b8a983ac37c56d8ff4c8f3ec4d30eef86000cdbd95be3323ec91ac57f5f60d6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.rising_count`](ElevenCost.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.ten_rectangle`](ElevenCost.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.early_cost`](ElevenCost.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.late_pairs`](ElevenCost.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.weighted_cost`](ElevenCost.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |

## [ElevenMass.lean](ElevenMass.lean)

`89ba4e90377643d89213fbe5958f643aa520d19be45183883934716cfe51322a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.local_cost`](ElevenMass.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.cost_sum`](ElevenMass.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.margin`](ElevenMass.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.many`](ElevenMass.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |

## [ElevenNumber.lean](ElevenNumber.lean)

`c5fb2545d78525e3230aa64c84ce477a01193599ec1069386abacecff8306909`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.low_mass`](ElevenNumber.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.stair_mass_wide`](ElevenNumber.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.stair_mass_narrow`](ElevenNumber.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.stair_floor`](ElevenNumber.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |

## [ElevenPrefix.lean](ElevenPrefix.lean)

`8025420db671cfda2c3070a3e46a8d69816b2df45226eaa98bef0d6df0b6cc92`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.mem_groups`](ElevenPrefix.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.early_le`](ElevenPrefix.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.early_down`](ElevenPrefix.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.before_ten`](ElevenPrefix.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.rank_prior`](ElevenPrefix.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.adjacent_prior`](ElevenPrefix.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.six_free`](ElevenPrefix.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.choose_growth`](ElevenPrefix.lean#L124) | `Quot.sound`, `propext` |

## [ElevenSets.lean](ElevenSets.lean)

`ed0f39b05887a5d9aee5815b86bd3b0e579b87541b33445c6392761f58667745`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.found_disjoint`](ElevenSets.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.count_sets`](ElevenSets.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.eventual_patterns`](ElevenSets.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.eventual_sites`](ElevenSets.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.eventual_eleven_sets`](ElevenSets.lean#L101) | `Classical.choice`, `Quot.sound`, `propext` |

## [ElevenStair.lean](ElevenStair.lean)

`fdc7218c271fe5e8acb8daf19f0eca9f882315e6cfdb684ca6905e2edf0593c7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Prefix.stair_product`](ElevenStair.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.band_sub`](ElevenStair.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.band_primes`](ElevenStair.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.crossing_size`](ElevenStair.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.low_sub`](ElevenStair.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Prefix.upper_links`](ElevenStair.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [Energy.lean](Energy.lean)

`a86cc36d44d99608b67f7783e1da1274448024fb29ec8ee855f1539de27a8faf`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Energy.row_bound`](Energy.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.weighted_bound`](Energy.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.degree_le`](Energy.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.cross_bound`](Energy.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.energy_bound`](Energy.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |

## [EnergyColor.lean](EnergyColor.lean)

`5f758cf8e12da46172bb33db75f73c2799b3b3ac2dd551015c26af059fb9fcb5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Color.mem_triples`](EnergyColor.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.weighted_le_charge`](EnergyColor.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.sum_weighted_excess`](EnergyColor.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_weighted_excess`](EnergyColor.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_cover_excess`](EnergyColor.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_cover_weighted`](EnergyColor.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_residual_excess`](EnergyColor.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_cover_residual`](EnergyColor.lean#L113) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_triples`](EnergyColor.lean#L121) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventually_cover_triples`](EnergyColor.lean#L132) | `Classical.choice`, `Quot.sound`, `propext` |

## [EnergyPeak.lean](EnergyPeak.lean)

`5529529efcd37672c4e682d89a07fe5f3aa552e3a16d69f60d419ba69302878d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Energy.mem_seven`](EnergyPeak.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.degree_hits`](EnergyPeak.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.local_cross_bound`](EnergyPeak.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.local_cross_list`](EnergyPeak.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.sum_charge`](EnergyPeak.lean#L103) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.eventually_charge`](EnergyPeak.lean#L144) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.eventually_seven_strong`](EnergyPeak.lean#L164) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.eventually_seven`](EnergyPeak.lean#L178) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Energy.eventually_cover_seven`](EnergyPeak.lean#L184) | `Classical.choice`, `Quot.sound`, `propext` |

## [ErrorTerm.lean](ErrorTerm.lean)

`f07d20dbf73d08cf4d395077a1ed1b635c04f509b146f56723a6d114626c79be`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeBridge.small_quotient_bound`](ErrorTerm.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.simpleSum_le_capacity`](ErrorTerm.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.pairs_error_strong`](ErrorTerm.lean#L42) | `propext` |
| [`Erdos688.PrimeBridge.pairs_error_bound`](ErrorTerm.lean#L48) | `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.errorTerm_bound`](ErrorTerm.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.pairFloor_of_length_capacity`](ErrorTerm.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [Exact71.lean](Exact71.lean)

`c9b1b3c54dea2446964bb438195ff8afb776e9ec7589d3b41e8911a6da4b6a10`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.initial71`](Exact71.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.quota_bound71`](Exact71.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.no_cover71_from_five`](Exact71.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.admissible71_iff`](Exact71.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.exact71`](Exact71.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [ExtraBand.lean](ExtraBand.lean)

`8ee117201644ca7a6d6340cc7d1add5b6e75ad4d6a0fcac198b5a51e0150a84f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.extra_length`](ExtraBand.lean#L24) | `Quot.sound`, `propext` |
| [`Erdos688.Bands.extra_hits`](ExtraBand.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.extra_disjoint`](ExtraBand.lean#L33) | `propext` |
| [`Erdos688.Bands.primePair_extra`](ExtraBand.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.extraLeft_eq`](ExtraBand.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.extraRight_eq`](ExtraBand.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_extra_left`](ExtraBand.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_extra_right`](ExtraBand.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_extra_product`](ExtraBand.lean#L118) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_extra_strong`](ExtraBand.lean#L132) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_extra`](ExtraBand.lean#L154) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanDefinitions.lean](FanDefinitions.lean)

`4a0f98d65720ed120f72768790649e0ffef350448dffd5267e5f53f38de0b4d6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.mem_fanSteps`](FanDefinitions.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanEnergy.lean](FanEnergy.lean)

`995a8c93386620eff6d4a06cab17f6635e6bbf1eb5543a647c0cfef79e5f1df3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.fan_sum`](FanEnergy.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.fan_energy`](FanEnergy.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.fan_cut`](FanEnergy.lean#L104) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanFiber.lean](FanFiber.lean)

`f4667bcc5012394923ffd55f8b8ab209d25ec417b2f88f01e98366703ae38a74`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.fan_fiber`](FanFiber.lean#L116) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanLower.lean](FanLower.lean)

`83bd49e9210668a5c27c49049ca1c5d8a4a0d8155db055a55f3fcbf9912d408d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.fan_lower`](FanLower.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanMass.lean](FanMass.lean)

`de6ea178f32f725c8df4b356db71e9f6c0c7225a8bb90cfa0bdb678d6b18b816`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.eventual_fan_square`](FanMass.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_fan_mixed`](FanMass.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanRow.lean](FanRow.lean)

`11306428b996d083815dabcf21bba42d813fb856e86f68c8013dbff5afdff048`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.fan_row`](FanRow.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanScales.lean](FanScales.lean)

`44f6dee6e4c89e2c05484884d6e2ce53ce818ac648125218057236e035218c36`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.eventual_fan_sizes`](FanScales.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanSparse.lean](FanSparse.lean)

`ca244e117ff6e8bb307934cc0068dc6118a539514f824a0e0d7c80fd3ee587a0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.fan_sparse`](FanSparse.lean#L100) | `Classical.choice`, `Quot.sound`, `propext` |

## [FanTotals.lean](FanTotals.lean)

`77530bbeba04e2559ce575c28de83b5ce48a87f2c1852586d46342a394c27051`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.fan_total`](FanTotals.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.fan_absorb`](FanTotals.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [FewColors.lean](FewColors.lean)

`aa5ad05a93c0d5e2a320f7c9b6cca41b2c3eb959b13cb0f3932281c0a1cba57b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.FewColors.monoAt_le`](FewColors.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.monoAt_cost`](FewColors.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.local_cost`](FewColors.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.weight_global`](FewColors.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.weight_local`](FewColors.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.weight_sum`](FewColors.lean#L95) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventually_pairCount_precise`](FewColors.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_holes_colors`](FewColors.lean#L135) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.choose_colors`](FewColors.lean#L154) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_holes_centers`](FewColors.lean#L189) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_cost_centers`](FewColors.lean#L198) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_one_color`](FewColors.lean#L207) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_one_center`](FewColors.lean#L214) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_two_colors`](FewColors.lean#L219) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_two_centers`](FewColors.lean#L226) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_three_colors`](FewColors.lean#L231) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_three_centers`](FewColors.lean#L238) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_four_colors`](FewColors.lean#L243) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.FewColors.eventual_four_centers`](FewColors.lean#L250) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstBands.lean](FirstBands.lean)

`1bb26ee1177cd7f73d4d90cad52536936cc2f2d36e3ce1bcdb4974a6b6e46331`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.holes_eventually`](FirstBands.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.exclude_eventually`](FirstBands.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.upper_limit`](FirstBands.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstBound.lean](FirstBound.lean)

`077ae8cff3093a1bc665f65543338d27234924d5a91462bfdf4ae4f28a2a3437`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.weighted_loss`](FirstBound.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.integer_gap`](FirstBound.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.extra_le`](FirstBound.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.twice_loss`](FirstBound.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.sharp_loss`](FirstBound.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstChoice.lean](FirstChoice.lean)

`bec0e947bdc023aeb0ac457fc3f43e649bde93520c8c6d2cf8aa709053c4abfd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.fee_split`](FirstChoice.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.occupied_congr`](FirstChoice.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.cheaper`](FirstChoice.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.choose_min`](FirstChoice.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.all_iff_cheapest`](FirstChoice.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstCost.lean](FirstCost.lean)

`bc1c2969f7dac82a16e546f990bf487d3f5ba003b0a19d577c3c5c90380f2b53`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.rule_site`](FirstCost.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.rule_sum`](FirstCost.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.rule_loss`](FirstCost.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstFinite.lean](FirstFinite.lean)

`cf040616c3706ced4ab70872463c100038befe9697dc31682fc904a4cbf072e8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.barrier_waste`](FirstFinite.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.waste_mono`](FirstFinite.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.waste_barrier`](FirstFinite.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.sharp_barrier`](FirstFinite.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.choices_from_small`](FirstFinite.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstIdentity.lean](FirstIdentity.lean)

`00b391ec51755987dfcdacf038c91ca24f92a8469a9fdd845640a5060ac3cec1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.point_balance`](FirstIdentity.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.balance`](FirstIdentity.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstInteger.lean](FirstInteger.lean)

`09d43d4f8fc3a808a35f1283f75d22e25bb303e998e64297fceac45ad4047a71`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.small_gap`](FirstInteger.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.mid_gap`](FirstInteger.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstLimit.lean](FirstLimit.lean)

`c0728eb47d631f65f38c70201e875c4445db51084db95bef8de6a22b5be77981`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.first_to_loss`](FirstLimit.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.scale_pos`](FirstLimit.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.loss_margin_back`](FirstLimit.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.positive_iff`](FirstLimit.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstLoss.lean](FirstLoss.lean)

`bb5a4c445a18418489fc8732f6767110a8e97bdeb54cf66965452c770da1b651`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.ratio_pos`](FirstLoss.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.prime_mem`](FirstLoss.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.separate`](FirstLoss.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.append_bands`](FirstLoss.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.mass_gap`](FirstLoss.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.toll_limit`](FirstLoss.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstRatio.lean](FirstRatio.lean)

`94b9785701fa97172dfd48abe55bd066ac78e4bc4fa6fae2016d41cc5b7f0756`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.factor_pos`](FirstRatio.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.low_rule`](FirstRatio.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.mid_rule`](FirstRatio.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.compare_loss`](FirstRatio.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.compare_barrier`](FirstRatio.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstRound.lean](FirstRound.lean)

`1780c41255883ed13239aae09c11e1f800e4d39d365b2a5159fa7a64d6b669a8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.toll_nonneg`](FirstRound.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.remainder_le`](FirstRound.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.balance_le`](FirstRound.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.lost_le_partial`](FirstRound.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstSite.lean](FirstSite.lean)

`b67802f205ab481acf368489c5f13bbb65cc713e617f314b35637170f0175903`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.degree_disjoint`](FirstSite.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.extra_sum`](FirstSite.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.fee_nonneg`](FirstSite.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.touch_le_extra`](FirstSite.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.fee_le`](FirstSite.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.extra_nonneg`](FirstSite.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [FirstTarget.lean](FirstTarget.lean)

`5dbe6d201cfcc4be8988ccd3ebb435fa3c54a34bd00774b850643fa932eacb5a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.First.below_baseline`](FirstTarget.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.cut_lt`](FirstTarget.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.spare`](FirstTarget.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.below36`](FirstTarget.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.First.holes36`](FirstTarget.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedBlocks.lean](FixedBlocks.lean)

`4fdad9455fe7f3e1a760affdac93ee9cecae3254e6339772682e896bc1cb7f38`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.all_steps`](FixedBlocks.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.block_card`](FixedBlocks.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.sum_blocks`](FixedBlocks.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.union_blocks`](FixedBlocks.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedCost.lean](FixedCost.lean)

`875435c4377f071d435082710caa69b4133e1cc29a88b312feb918cc4e7f417d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.order_zero_of_miss`](FixedCost.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.minimum_le_cost`](FixedCost.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.orderSum_sites`](FixedCost.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.cost_sites`](FixedCost.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.minimum_isLeast`](FixedCost.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.minimum_eq`](FixedCost.lean#L88) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedCriterion.lean](FixedCriterion.lean)

`a46d5da4956b144c0a62381b9676ecabc7e03ab46f5c44f9a1cb29165b2f7043`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.budget_of_uniform`](FixedCriterion.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.uniform_of_budget`](FixedCriterion.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.le_density_of_budget`](FixedCriterion.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.density_iff`](FixedCriterion.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.positive_iff`](FixedCriterion.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.strict_of_budget`](FixedCriterion.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.shifted_of_budget`](FixedCriterion.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.below36_of_budget`](FixedCriterion.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedDivisor.lean](FixedDivisor.lean)

`9b213b3873dc4092eb4b6245f811b08617fa7df35c3f75611cecac0723bbc701`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.at_neg_one`](FixedDivisor.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.divisor_dvd`](FixedDivisor.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.dvd_divisor`](FixedDivisor.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.divisor_ne_zero`](FixedDivisor.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.divisor_spec`](FixedDivisor.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.least_le`](FixedDivisor.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.least_attained`](FixedDivisor.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.least_pow_dvd`](FixedDivisor.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.least_le_order`](FixedDivisor.lean#L101) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedExample.lean](FixedExample.lean)

`093f8d9d3a1ff14d191bf098c4e79620cc965d0740cc27ccdfb4773a01977617`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.example_positions`](FixedExample.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.example_small`](FixedExample.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedFactorial.lean](FixedFactorial.lean)

`4c13582f3eadc5f3caa71b4125331cf0bc5effdf86eb175d48bfeb3c4d3fa2bc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.dvd_difference`](FixedFactorial.lean#L16) | `Quot.sound`, `propext` |
| [`Erdos688.Fixed.divisor_dvd_card_factorial`](FixedFactorial.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedHead.lean](FixedHead.lean)

`2030bd9a1e01c50507dd48d649611856f5788efd8b770aaf686208264202dc72`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.divisor_dvd_factorial`](FixedHead.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.head_upper`](FixedHead.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.log_divisor`](FixedHead.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.total_card_upper`](FixedHead.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.total_upper`](FixedHead.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedLift.lean](FixedLift.lean)

`6ae0d46885fe6da54121288da4513fd2eb45e18dcb1fccde7c687f3dce238e0e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.count_bound`](FixedLift.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.lift_missing`](FixedLift.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.pair_order`](FixedLift.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.value_order`](FixedLift.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.order_eq`](FixedLift.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedLog.lean](FixedLog.lean)

`9fd234caf8dd47361da656017c03a93b2acb1c9932db49a243843d2f5397e6c4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.part_pos`](FixedLog.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.log_part`](FixedLog.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.log_bounds`](FixedLog.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.part_subsites`](FixedLog.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.part_sites`](FixedLog.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.log_lower`](FixedLog.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedLower.lean](FixedLower.lean)

`410ff3f48e8a2519dc2db86e32688c92e4abac5b502d0eda8b7e05c81055cc49`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.eventually_blocks`](FixedLower.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_union_explicit`](FixedLower.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_union_power`](FixedLower.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_union_065`](FixedLower.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedScale.lean](FixedScale.lean)

`712854ce9588d7ab80f9fc9e4819e57b64d85c52cea2f2357b6b5efe1ce4d56c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.scale_le`](FixedScale.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventually_scale_subset`](FixedScale.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventually_scale_real`](FixedScale.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventually_scale_lower`](FixedScale.lean#L97) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedSlice.lean](FixedSlice.lean)

`ee6074a736e4ce0d4a34bfbf1760faa26c0eca90ff4e143e4891bdf656e5df4d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.witness_of_small`](FixedSlice.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.uniform_of_slice`](FixedSlice.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.density_of_slice`](FixedSlice.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.strict_of_slice`](FixedSlice.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.below36_of_slice`](FixedSlice.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedTotal.lean](FixedTotal.lean)

`5b0bd49940916c677682cb571236595942f1156e144b7e4c45fbf5e2c5ea6fcf`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fixed.budget_of_total`](FixedTotal.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.density_of_total`](FixedTotal.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.strict_of_total`](FixedTotal.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.strict_of_total_classical`](FixedTotal.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fixed.below36_of_total`](FixedTotal.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [FixedUnion.lean](FixedUnion.lean)

`7e4d82f348964412d850c84c6d84d2e9f969b32eabd4513a083beeccef504c95`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.fixedRows_subset`](FixedUnion.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.fixed_mods`](FixedUnion.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.fixed_transfer`](FixedUnion.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.fixed_mass`](FixedUnion.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.holes_of_eighth`](FixedUnion.lean#L110) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.limsup_le_of_eighth`](FixedUnion.lean#L127) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastBalance.lean](ForecastBalance.lean)

`fa2fb5531cffccec1aa0722f988f29a0fa4283fae8a20f5aa2a9d36b258f1a03`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Play.M_row`](ForecastBalance.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_repeats`](ForecastBalance.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_charge`](ForecastBalance.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.errors_new`](ForecastBalance.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.error_from_totals`](ForecastBalance.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastChoice.lean](ForecastChoice.lean)

`d8e981550ba1972dc8b7f974f30d3f539062effab831a23d561eca99e7b96d14`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.pick_spec`](ForecastChoice.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.propose_same`](ForecastChoice.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.at_turn`](ForecastChoice.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.past_only`](ForecastChoice.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.actual`](ForecastChoice.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.forecast`](ForecastChoice.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastHistory.lean](ForecastHistory.lean)

`a4b575afdd7c217086517257fedbf652d6ddbd2562d009710ca2a11a2d47e9f0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Play.Agrees.earlier`](ForecastHistory.lean#L22) | `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.Agrees.free`](ForecastHistory.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.Agrees.first`](ForecastHistory.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.Agrees.second`](ForecastHistory.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.Agrees.coins`](ForecastHistory.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.const_past`](ForecastHistory.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastLedger.lean](ForecastLedger.lean)

`862d8553ee626e2b4e9eb0b4f543f7a241404221f687fb388d0074c56736deb7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Book.signed`](ForecastLedger.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.price_zero`](ForecastLedger.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.price_succ`](ForecastLedger.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.price_pos`](ForecastLedger.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.deletion`](ForecastLedger.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.price_diff`](ForecastLedger.lean#L101) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.comparison`](ForecastLedger.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.no_increase`](ForecastLedger.lean#L114) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.budget`](ForecastLedger.lean#L124) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastLog.lean](ForecastLog.lean)

`b8d3adca815faa1b650f9bcbd4020704b28d3beb7487e120617e1a19ced436c2`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.log_lower`](ForecastLog.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.signed_lower`](ForecastLog.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.signed_quadratic`](ForecastLog.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.factor_lower`](ForecastLog.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.gain_log`](ForecastLog.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.finish_fee`](ForecastLog.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.net_fee`](ForecastLog.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastMenu.lean](ForecastMenu.lean)

`7141aa675943d195e682e4ba4549582590b41257a0a69759a173e6e51c2a3995`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Menu.ok`](ForecastMenu.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.cell_iff`](ForecastMenu.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.cards`](ForecastMenu.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.sub_guess`](ForecastMenu.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.sub_truth`](ForecastMenu.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.peak_bound`](ForecastMenu.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.test_bound`](ForecastMenu.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.n_pos`](ForecastMenu.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.n_sq`](ForecastMenu.lean#L88) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastPlain.lean](ForecastPlain.lean)

`46c166d8d110941921744d2cfefea2abb5fc165ab8bf8e2d191426279a4883b1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Menu.plain_init`](ForecastPlain.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.plain_funded`](ForecastPlain.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.plain_admissible`](ForecastPlain.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastPlay.lean](ForecastPlay.lean)

`a6abe720b3adc63a738245859e69e25024ece59f2ed2a9179d3872221cc9aaf7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.marked`](ForecastPlay.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.V_zero`](ForecastPlay.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.V_sub`](ForecastPlay.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.V_succ`](ForecastPlay.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.V_decr`](ForecastPlay.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.sub_A`](ForecastPlay.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.sub_B`](ForecastPlay.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.A_future`](ForecastPlay.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.new_eq`](ForecastPlay.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.B_pairwise`](ForecastPlay.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.B_total`](ForecastPlay.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_zero`](ForecastPlay.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_succ`](ForecastPlay.lean#L104) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_stays`](ForecastPlay.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_active`](ForecastPlay.lean#L117) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_le`](ForecastPlay.lean#L126) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.M_sum`](ForecastPlay.lean#L137) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastRent.lean](ForecastRent.lean)

`26179dc6d9cad2cc6c8664023adf952ecb758852807a98d0004da6d4bda72115`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.log_cost`](ForecastRent.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.rent_zero`](ForecastRent.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.coin_step`](ForecastRent.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.sum_after`](ForecastRent.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.rent_step`](ForecastRent.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.hole_charge`](ForecastRent.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastResult.lean](ForecastResult.lean)

`0b3c55a50fa3b671c7cfa9468b6855bd84703666b00f632c9ddbe1f59e92ea20`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Menu.row_le`](ForecastResult.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.global_le`](ForecastResult.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.bound`](ForecastResult.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |

## [ForecastTest.lean](ForecastTest.lean)

`4644aff0d46bfc4f748ec20f2d777a726cf6b7ee81ba829418917a2b775fdf9f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Book.rent_le`](ForecastTest.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.price_end`](ForecastTest.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Book.gain_le`](ForecastTest.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |

## [FourCenters.lean](FourCenters.lean)

`1c612fb5c092560a5398a7d702add767e61c4f4f563df0cb9ba9026d13b3c2df`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Color.eventual_weighted_pairs`](FourCenters.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventual_small_error`](FourCenters.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventual_holes_four_colors`](FourCenters.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventual_holes_four_centers`](FourCenters.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventual_cost_four_centers`](FourCenters.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [FourFinite.lean](FourFinite.lean)

`8096b8672943b97b07144b44045690d32d6952acf1932c5a5ca802a9539456f8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Color.color_centers`](FourFinite.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.sameAt_le`](FourFinite.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.sameAt_cost`](FourFinite.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.weighted_local`](FourFinite.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.weighted_max`](FourFinite.lean#L100) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.weighted_sum`](FourFinite.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.weighted_bound`](FourFinite.lean#L115) | `Classical.choice`, `Quot.sound`, `propext` |

## [Fractional.lean](Fractional.lean)

`e71b6981e0567960eecdea624b54c67f6a85949d512c71eac1b95d56a8b53d25`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.upper_price`](Fractional.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.excludes`](Fractional.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.load_nonneg`](Fractional.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.enlarge`](Fractional.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.no_positions`](Fractional.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.no_modules`](Fractional.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |

## [FractionalBand.lean](FractionalBand.lean)

`50456dbcd856c05cbdf8073b2ff4a2eeebe0f1efacfcac3b85719d78f393ef57`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.mem_primes`](FractionalBand.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.modules_pos`](FractionalBand.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.of_integer`](FractionalBand.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.lower_cut`](FractionalBand.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.at_zero`](FractionalBand.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.at_one`](FractionalBand.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.bounded`](FractionalBand.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.le_exponent`](FractionalBand.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.nonneg`](FractionalBand.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.integer_le`](FractionalBand.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |

## [FractionalCut.lean](FractionalCut.lean)

`fdb1f9d709142f4b9ec5f418b873f7f8512e7bb4c56171647ae6928e96b3d561`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.upper_of_failure`](FractionalCut.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.below`](FractionalCut.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.criterion`](FractionalCut.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.strict_endpoint`](FractionalCut.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.positive_sup`](FractionalCut.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [FractionalStep.lean](FractionalStep.lean)

`30bfe83c263013b595a18a50db41acba70dbec4947342d2210a6becd9a64066d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Fractional.preceding_power`](FractionalStep.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Fractional.endpoint_prime`](FractionalStep.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapBand.lean](GapBand.lean)

`a8bb43f7b9299396a973f78b2a736ae30da393b1fa9562f8f7252881baa92c5f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.band_admissible`](GapBand.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.band_max`](GapBand.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.pairs_limit`](GapBand.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.room_pairs`](GapBand.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapBound.lean](GapBound.lean)

`19375a37af9dd5235fa9e88185fb3be86c976b275d6de76e2ec0ff434f5d923b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.band_holes`](GapBound.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.choose_band`](GapBound.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.endpoint_holes`](GapBound.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapBudget.lean](GapBudget.lean)

`96e3c49fb20315bc2bdc78ee91200442e575e3b4d7c691e1df3cdd4ab142c4a5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.old_holes`](GapBudget.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.slice_card`](GapBudget.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.slice_class`](GapBudget.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.slice_cost`](GapBudget.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapCost.lean](GapCost.lean)

`496c6edac53273f7121fad6a422cbfd58ab4f72f6df31f165ba49b0ebf1cb5bf`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.smaller_scale`](GapCost.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.exp_linear`](GapCost.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.small_increment`](GapCost.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapFinite.lean](GapFinite.lean)

`abf41d7c60623ef4ee422078e8ea71e26e377f2972cce0f94ee69c4290e4a1c0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.weight_cap`](GapFinite.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.critical_holes`](GapFinite.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.pass_holes`](GapFinite.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.integer_upper`](GapFinite.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapHoles.lean](GapHoles.lean)

`fbe68f3b650632a0d6e7c519569e104c9d771b15e20e07c8770a5bc2015c2e7d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.mem_holes`](GapHoles.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.subset_holes`](GapHoles.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.shift_subset`](GapHoles.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.shift_card`](GapHoles.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.integer_empty`](GapHoles.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapMoment.lean](GapMoment.lean)

`9ab1f31d3f410e92f85a9eca9677a746c81daa5d454ed44682d4253a1da43884`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.GapMoment.force_charge`](GapMoment.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapPowers.lean](GapPowers.lean)

`ba66eacda44c6856dd16a7dce655d64b4db8b235747b9e21902c37dab77461b1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.cost_identity`](GapPowers.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.power_cost`](GapPowers.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapPrices.lean](GapPrices.lean)

`a7bc4b9550f2472de02001146e9ab18368cc20a50dead7e5221fa71239a43df5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.single_site`](GapPrices.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.cap_by_size`](GapPrices.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.charge_bounded`](GapPrices.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapProof.lean](GapProof.lean)

`1062a254f21e9477ec2252cbb985e49323bc7b23a09de8f7c160617afad18bec`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.near_holes`](GapProof.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.separation`](GapProof.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.integer_positive_sup`](GapProof.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapRange.lean](GapRange.lean)

`ff3d29b268888d516ee7425fe7de49238e4d10430c941075971ad50b66e31208`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.exp_range`](GapRange.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.above`](GapRange.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.at_most`](GapRange.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.tendsto_fractional`](GapRange.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapRepetitions.lean](GapRepetitions.lean)

`a45e2dc2b43e8d93d6e8e2deb3b42860a8718c69337a421d2d043ba524225f23`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.point_balance`](GapRepetitions.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.balance`](GapRepetitions.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.charge_le_holes`](GapRepetitions.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapResult.lean](GapResult.lean)

`0c0b8b2c1a3d52b0047ba60c1b2345e7b0a762d6d02ca0beb4dbe7344a7cabab`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.separation_positive`](GapResult.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.separated_cut`](GapResult.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.witness`](GapResult.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.numerical`](GapResult.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapScales.lean](GapScales.lean)

`42af9f31d3afba06c009d9ab7b45592fa9f485e82f581783a5efe329c3d4adf6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.cost_scale`](GapScales.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.reduce_scale`](GapScales.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapShift.lean](GapShift.lean)

`b8ad6f639f8244a0e2cbc825367d56dce53dae6dc68ef29a8966133ce2fc9568`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.finite_shift`](GapShift.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapTail.lean](GapTail.lean)

`b25448c139bf6318c3447ec0394b5c3e0a1cc49ca8da3d64a9d6266d3cf7eb93`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.power_small`](GapTail.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.band_mass_card`](GapTail.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.tail_size`](GapTail.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapTranslate.lean](GapTranslate.lean)

`d5e82a1637725aa014d849b97e5565b0e39faf4f142fbf92c36b068b43b42d4d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.GapTranslate.pick`](GapTranslate.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapUniform.lean](GapUniform.lean)

`1088cc4b02f81fce0a82998d2c9728487393f3201769db506afdb47e44e1a253`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.uniform_cover`](GapUniform.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.constant_price`](GapUniform.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.nominal_price`](GapUniform.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |

## [GapWindow.lean](GapWindow.lean)

`66bb194f1481068c66daa1f8085761a1aa1fe4c20b55c45b895ec7f71dc63405`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Gap.window_bound`](GapWindow.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.square_size`](GapWindow.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Gap.window_pairs`](GapWindow.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridAugment.lean](GridAugment.lean)

`e1b7d9403c674979d82f33234b6706e102c063f1ca54394ce644b76dd22de0dd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.mem_near`](GridAugment.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.near_tags`](GridAugment.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.augment`](GridAugment.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.same_neighbor`](GridAugment.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.near_bound`](GridAugment.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridBase.lean](GridBase.lean)

`70305e36a82cfa610350088d16b65295d7f7e686b6d11cde5109f82c77e31d13`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.mem_kept`](GridBase.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.kept_sub`](GridBase.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.kept_mono`](GridBase.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.kept_closed`](GridBase.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.no_tile`](GridBase.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.line_in`](GridBase.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.tile_in`](GridBase.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridBudget.lean](GridBudget.lean)

`d39d3f12c384176fcecf596269b6ac595ec9f2cadb9cbb319065ca7f4f896f0e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.piece_cost`](GridBudget.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.grid_cost`](GridBudget.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.grid_peel`](GridBudget.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridContact.lean](GridContact.lean)

`4468f7c03728cbf0d5fb84da3c5f856e5e089344ab677094a73d7017547abeb4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.coherent_exists`](GridContact.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.Contact.symm`](GridContact.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.Contact.compatible`](GridContact.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.Contact.diff`](GridContact.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.Contact.unique`](GridContact.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.switches_count`](GridContact.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridCore.lean](GridCore.lean)

`da8c6d50ed6ad79b6e02529c7ed9d3a9d7f6173efaf91db8bc2bde10855f81fd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.network`](GridCore.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.long_scale`](GridCore.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.long_network`](GridCore.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridCycle.lean](GridCycle.lean)

`3af7112ee6af83513fe97a98cf77fb15fe9dde1d086e43568b3d0f17e1a7300f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.resilient_of_mass`](GridCycle.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.cyclic_of_network`](GridCycle.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.robust_network`](GridCycle.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.robust_cover`](GridCycle.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridFour.lean](GridFour.lean)

`b000c99c4666566c9228ccc6bad6fa2928fb1837b7d55c426e21f52ceb0a148b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.cross_in`](GridFour.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.cross_bound`](GridFour.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.split_edges`](GridFour.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.few_edges`](GridFour.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.four_pairs`](GridFour.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridGraph.lean](GridGraph.lean)

`b731fad43056ac2f2cc71189671eaf13c4917b74769e885bb52ac293295fa2d1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.mem_switch`](GridGraph.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.ends_adj`](GridGraph.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.ends_injective`](GridGraph.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.contacts_mass`](GridGraph.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridMass.lean](GridMass.lean)

`9b229d170666427463bb770d99ba63415532c781fa9f324318f5543ea1cc6f1d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.col_count`](GridMass.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.col_fibre`](GridMass.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.paid_lower`](GridMass.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.paid_mass`](GridMass.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridMatch.lean](GridMatch.lean)

`d1a09a8d4efe9e9717053bd716916f87b930d5096dacf8da9b6e33477771a3a0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.best_exists`](GridMatch.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.tags_in`](GridMatch.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.used_mono`](GridMatch.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.used_sub`](GridMatch.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.used_card`](GridMatch.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.fresh_insert`](GridMatch.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.best_covers`](GridMatch.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.erased_disjoint`](GridMatch.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridNeighbor.lean](GridNeighbor.lean)

`d46599eed058e820514f55bd73fb13f6b486c5bc6a93fea5bf5b92bc91996605`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.tags_in_hits`](GridNeighbor.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.Contact.separate`](GridNeighbor.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.local_labels`](GridNeighbor.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.contact_colors`](GridNeighbor.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridPeel.lean](GridPeel.lean)

`9083add2a4cdab1a9870cce998dfc8f951b23e67f5436190e92d99d2c6a3787b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.mem_col`](GridPeel.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.col_mono`](GridPeel.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.take_sub`](GridPeel.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.take_eq`](GridPeel.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.take_other`](GridPeel.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.take_budget`](GridPeel.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.peel`](GridPeel.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridResult.lean](GridResult.lean)

`7593744d0968487aa12751d1d57bdbdf7acdeb24423cfe08c5dea1cb242b5fcc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.rich_network`](GridResult.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.rich_cover`](GridResult.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.without_core`](GridResult.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridShape.lean](GridShape.lean)

`b75d0100bbacd08a3fa145879b05aba5de61d67ed4adb42b4986452c139dd7a4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.line_card`](GridShape.lean#L9) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.tile_card`](GridShape.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.long_gap`](GridShape.lean#L23) | `Quot.sound`, `propext` |
| [`Erdos688.Grid.shape`](GridShape.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.common`](GridShape.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridSparse.lean](GridSparse.lean)

`3108c244e2dbdc8714108525d5504e8295fe5844f017ca3a37e0cde40cc3c60b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.mem_rows`](GridSparse.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.rows_sum`](GridSparse.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.sparse_grid`](GridSparse.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.discarded_grid`](GridSparse.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridStar.lean](GridStar.lean)

`0c39a41e512f1a101fcbac6ff0cbc465b73067efa4c26e5a1d310d71d6a16b16`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.block_at`](GridStar.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.block_count`](GridStar.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.four_grids`](GridStar.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridSupport.lean](GridSupport.lean)

`24459462b7c0e26e78fd8a150dca8238e2bfa1ceac5eb45a2c07c2c4104b44c0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.mem_points`](GridSupport.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.points_in`](GridSupport.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.site_labels`](GridSupport.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.col_hit`](GridSupport.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.alternatives`](GridSupport.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.points_mass`](GridSupport.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.points_bound`](GridSupport.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [GridSwitch.lean](GridSwitch.lean)

`dac78162d94866a8f103d1d799c563db15b38d734c77863db5318430b833d352`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Grid.Compatible.symm`](GridSwitch.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.Compatible.ne`](GridSwitch.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.swaps_exist`](GridSwitch.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Grid.swaps_mass`](GridSwitch.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyBands.lean](HarmonyBands.lean)

`05032a70660ab0db641ea03a6186a6e5904bceab1a2d96e16d0f1870ee70ffda`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.mass_limit`](HarmonyBands.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.edge_limit`](HarmonyBands.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.low_limit`](HarmonyBands.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.high_limit`](HarmonyBands.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyBarrier.lean](HarmonyBarrier.lean)

`5a900179bc6b079e0926e84eb0977a42730c5d5644d7b051584f343c3b1f0159`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.amplitude`](HarmonyBarrier.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.width`](HarmonyBarrier.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.exp_floor`](HarmonyBarrier.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.cut_floor`](HarmonyBarrier.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyCut.lean](HarmonyCut.lean)

`ed8fe44e3755827dd7c555f034f2a02604796812fdbd7c8f53f0d8a9c9a268b5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.loss_holes`](HarmonyCut.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.loss_exclude`](HarmonyCut.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.loss_upper`](HarmonyCut.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyFrame.lean](HarmonyFrame.lean)

`5bd1b6e5ac4a45a29075ad937161bb4cf28bc0592a397292c6b5d3dbcf9c0c21`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.separate_top`](HarmonyFrame.lean#L10) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.lower_estimate`](HarmonyFrame.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.upper_estimate`](HarmonyFrame.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyGreedy.lean](HarmonyGreedy.lean)

`7f656ad4d2346398322965d72c3d67a1557b9c00c50a0f93b26385a3ed784241`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.missed_eq`](HarmonyGreedy.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.greedy_bound`](HarmonyGreedy.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.loss_cap`](HarmonyGreedy.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyLimit.lean](HarmonyLimit.lean)

`9e292e4179903e72d5887822dcd2d5304ad882e121e05d059558c2b2c3b10aa1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.margin_to_loss`](HarmonyLimit.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.first_to_margin`](HarmonyLimit.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.loss_to_margin`](HarmonyLimit.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.positive_iff`](HarmonyLimit.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyPick.lean](HarmonyPick.lean)

`12caf8aca18b99d11f4c570d9dd4c38862be9a07ad9b6b8cf0d1e5c68d2067f4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.profile_eq`](HarmonyPick.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.extend`](HarmonyPick.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.ceiling_iff`](HarmonyPick.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyRange.lean](HarmonyRange.lean)

`132e503041a47dd96204555a4859c7fb1ab74367e45b2f30e4b7ff08cedf8a4b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.value_nonneg`](HarmonyRange.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.margin_cap`](HarmonyRange.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.span_cap`](HarmonyRange.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.cut_above36`](HarmonyRange.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyReach.lean](HarmonyReach.lean)

`d02e465dd5c25d6cd67f2d495aa5ace5055800bfb19a7471ef3093e78561c6f4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.reach`](HarmonyReach.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.ratio_floor`](HarmonyReach.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.loss_floor`](HarmonyReach.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyScore.lean](HarmonyScore.lean)

`19ba42211b5c7ec392147d9881362ff9df1cedde95cfbb498ffb5029c06b23d4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.split_value`](HarmonyScore.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.value_add_defect`](HarmonyScore.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.value_estimate`](HarmonyScore.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.value_up`](HarmonyScore.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonySharp.lean](HarmonySharp.lean)

`e52c632c62198123c98b21796e66d58789c950a66c27cbc683488c22fdbdc429`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.attained`](HarmonySharp.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.total_coeff`](HarmonySharp.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.best`](HarmonySharp.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonySite.lean](HarmonySite.lean)

`254f68fab455e90f8a9cf1af97ff93a31e69285227fdc362b5e2cbc260b1dec7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.gap_zero`](HarmonySite.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.gap_low`](HarmonySite.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.gap_high`](HarmonySite.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.gap_eq`](HarmonySite.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.square_bound`](HarmonySite.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonySum.lean](HarmonySum.lean)

`ea5c422c03ed45ac07f3cd05aae23304665bc2c4858018b2341223abbfb41a7e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.fee_le_defect`](HarmonySum.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.pair_sum`](HarmonySum.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.defect_le`](HarmonySum.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.defect_round`](HarmonySum.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyTarget.lean](HarmonyTarget.lean)

`de88af5057ab64f60130c1d72a5c1b2c40490ce32f9d836acd8a8b4fe992c3ed`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.upper_limit`](HarmonyTarget.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.below_baseline`](HarmonyTarget.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.ratio_geo`](HarmonyTarget.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.geometric`](HarmonyTarget.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.example_span`](HarmonyTarget.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |

## [HarmonyUpper.lean](HarmonyUpper.lean)

`7d2c4c13112347b7fc84f371146a76677efc7ad18a9ac0dc061ef09e6d32dcc7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Harmony.tilted`](HarmonyUpper.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.large`](HarmonyUpper.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Harmony.local_bound`](HarmonyUpper.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |

## [JointBands.lean](JointBands.lean)

`540373c72a3a0feeef2d45f517faf409f2bd1a6f9d45f49704786e76419d0141`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.absorb_scale`](JointBands.lean#L10) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.shared_bands`](JointBands.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.exp_36788`](JointBands.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.shared_0702`](JointBands.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.shared_07927`](JointBands.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [JointLimit.lean](JointLimit.lean)

`6d9a02af220b666923a76584060a48c23cef09cdde28b5fa4cdf98967d66b82f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.power_dominates`](JointLimit.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.scale_inputs`](JointLimit.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.adaptive_shared`](JointLimit.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.eventual_shared`](JointLimit.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |

## [JointPower.lean](JointPower.lean)

`35a04ca9003e15c2314d790293d34ad9d915f3f549d71c17d603f85cd5aa14ea`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.finite_three`](JointPower.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.sixth_power`](JointPower.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.cube_identity`](JointPower.lean#L47) | `Quot.sound`, `propext` |
| [`Erdos688.Sync.cube_charge`](JointPower.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.square_charge`](JointPower.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [JointScale.lean](JointScale.lean)

`8ba30d31191b7ea34bc871020d0f58a4c926729847e9a83e006fb656a75a2eda`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.band_card_power`](JointScale.lean#L11) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.weight_two`](JointScale.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.diag_small`](JointScale.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.product_small`](JointScale.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.scale_support`](JointScale.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [JointSupport.lean](JointSupport.lean)

`87f2d1d54bba330e65cd44551a070201380cb73ba7d1a2eb4aefc9e32b6c6d58`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.charge_nonneg`](JointSupport.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.shared_cost`](JointSupport.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.shared_lower`](JointSupport.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.joint_power_bound`](JointSupport.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.finite_shared`](JointSupport.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [JumpPrice.lean](JumpPrice.lean)

`ec7eca6eaaab7f14bcacd82ea7c5d5d3db7f29dcbb8bc7bb02ee4341a45b0c94`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.JumpPrice.eventually_lt`](JumpPrice.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.JumpPrice.eventually_le_eight`](JumpPrice.lean#L120) | `Classical.choice`, `Quot.sound`, `propext` |

## [JumpPriceFinite.lean](JumpPriceFinite.lean)

`c630a7ca269a6fe6e75c6edcc111c7149ebc7c9d2c72a0e3470af8442f81f07a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.JumpPrice.mean_le_price`](JumpPriceFinite.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.JumpPrice.length_le`](JumpPriceFinite.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.JumpPrice.finite_discount`](JumpPriceFinite.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |

## [KatzFive.lean](KatzFive.lean)

`a0892b918375311fcb55fa1e5d9774ee9ebf466b95c59b25c5867e1347ba1e8d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.projection_five_sets`](KatzFive.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.projection_five`](KatzFive.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [KatzTao.lean](KatzTao.lean)

`b852a051e45118e862de0b1086d6c35d15476af1fc7f111b87923e1725b4c0e5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.projection_edges`](KatzTao.lean#L88) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.projection_exact`](KatzTao.lean#L113) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.projection`](KatzTao.lean#L152) | `Classical.choice`, `Quot.sound`, `propext` |

## [KatzTen.lean](KatzTen.lean)

`ee930c28f7b23e30bec20180b6e7764df4343de7671f26657cb78ed0e3df4ef0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.projection_ten`](KatzTen.lean#L171) | `Classical.choice`, `Quot.sound`, `propext` |

## [LocalFloor.lean](LocalFloor.lean)

`61fcb0dd999aa9f21c25281a1b687f345cc92a254e4876d433b49f8127ebc933`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.floor_sum_lower`](LocalFloor.lean#L107) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_floor_sum`](LocalFloor.lean#L129) | `Classical.choice`, `Quot.sound`, `propext` |

## [LocalProblem.lean](LocalProblem.lean)

`612098870b66a114b4510252a80c57903c25767c740cf4267e4495179fa7c50a`

| Declaración | Axiomas |
|---|---|

## [LocalReduction.lean](LocalReduction.lean)

`9e2c571e345e20b738fdc6bb9db33b67ad8cfde8e1de4beee91d579da6d3a3bd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.row_parameters`](LocalReduction.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.row_length`](LocalReduction.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.row_transfer`](LocalReduction.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_local_obstruction`](LocalReduction.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventually_bad_mass`](LocalReduction.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.no_counter_of_union`](LocalReduction.lean#L89) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.holes_of_union`](LocalReduction.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.limsup_le_of_few_failures`](LocalReduction.lean#L110) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.limsup_le_of_union`](LocalReduction.lean#L119) | `Classical.choice`, `Quot.sound`, `propext` |

## [LocalRow.lean](LocalRow.lean)

`592bde5857e86f26d9c28ce41404f5f6e160a6fe4b455377138950e0793863af`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.transfer`](LocalRow.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.active_at`](LocalRow.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.sum_active`](LocalRow.lean#L106) | `Classical.choice`, `Quot.sound`, `propext` |

## [LocalThreshold.lean](LocalThreshold.lean)

`2b694f2c91e248acff7f266a4177bbce14c7c1ef661b820ef46e394f13190224`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.central_union`](LocalThreshold.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.central_floors`](LocalThreshold.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.central_parameters`](LocalThreshold.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.finite_failure`](LocalThreshold.lean#L143) | `Classical.choice`, `Quot.sound`, `propext` |

## [LongUnion.lean](LongUnion.lean)

`ee2c68e5d4660af3edaf78d37a84429feb68ec306a0df33282b0f7cfac2228e5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.five_terms`](LongUnion.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_five_explicit`](LongUnion.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_five_power`](LongUnion.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.ten_terms`](LongUnion.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_ten_explicit`](LongUnion.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_ten_power`](LongUnion.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [LossDyad.lean](LossDyad.lean)

`590835f21c28a3747099f197358d73b7bed2aeaaabaada3d5f91c89d4eea2de1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.dyad_pairs`](LossDyad.lean#L13) | `Quot.sound`, `propext` |
| [`Erdos688.Pack.dyad_data`](LossDyad.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.dyad_scales`](LossDyad.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |

## [LossEndpoint.lean](LossEndpoint.lean)

`e1e9683055f8f34d71de67984d0352781cf7dd69b3a72b4e1d3b9eafc1d7757f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.endpoint_scale`](LossEndpoint.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.endpoint_budget`](LossEndpoint.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.tail_coefficient`](LossEndpoint.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [LossSlice.lean](LossSlice.lean)

`f35db8e69975781f7aba8b6931be4fc2f758ffd31bde5c7e99e330dacb54344e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.uniform_pairs_gt`](LossSlice.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.slice_loss`](LossSlice.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.loss_from_high`](LossSlice.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.fixed_loss`](LossSlice.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |

## [LossTail.lean](LossTail.lean)

`06b4b0935bb1ecc1dec3c4dcc762b90c04cfed1835065638639d937333a07b72`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.endpoint_high`](LossTail.lean#L10) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.endpoint_loss`](LossTail.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [LossTest.lean](LossTest.lean)

`3407850cc0f0562e52a3e4f1b22f4f56c1d0b1ea9b15f8545d74adbfad9a1cd0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.loss_convert`](LossTest.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.uniform_certified_loss`](LossTest.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.loss_036`](LossTest.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.loss_exp`](LossTest.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.certified_capacity`](LossTest.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.cover_no_missing`](LossTest.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.certified_cover_capacity`](LossTest.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.certified_cut_test`](LossTest.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [LossUniform.lean](LossUniform.lean)

`af3160addb25cee330951b765d292ab73781b1839002bba52af543f63093a3a7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.loss_scale`](LossUniform.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.compact_eventually`](LossUniform.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.uniform_power`](LossUniform.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [MassLower.lean](MassLower.lean)

`3ee8d27879047614bd5f191e4aa58346ff9d4139827d836ce8d011a382fa3585`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeBridge.primeCounting_ratio_lower`](MassLower.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.abel_lower`](MassLower.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.log_lower`](MassLower.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_count_small_real`](MassLower.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_small_mass`](MassLower.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.smallPrimes_nodup`](MassLower.lean#L116) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.smallPrimes_eq`](MassLower.lean#L119) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.smallPrimes_length_le`](MassLower.lean#L134) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_smallPrimes_length_real`](MassLower.lean#L143) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_smallPrimes_length_sq`](MassLower.lean#L154) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.mass_le_simpleSum`](MassLower.lean#L166) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_simpleSum_lower`](MassLower.lean#L180) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_pairFloor_lower`](MassLower.lean#L197) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.eventually_pairCount_lower`](MassLower.lean#L204) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuCapacity.lean](MenuCapacity.lean)

`b020656bac6539b6322403d475818fb8b73a139bc6e96e61a708dc9b2c7f8166`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.holes_eventually`](MenuCapacity.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.no_cover_eventually`](MenuCapacity.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.sup_eventually`](MenuCapacity.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.limsup_le_threshold`](MenuCapacity.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuData.lean](MenuData.lean)

`7eaf3cb50b17e0e5ead122b68ab3e65510a4d07fd891717090019f32cadd88dd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.alpha_pos`](MenuData.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.height_pos`](MenuData.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.cap_identity`](MenuData.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.y_identity`](MenuData.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.height_lower`](MenuData.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.Q_bound`](MenuData.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.product_bound`](MenuData.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.admissible`](MenuData.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.density_range`](MenuData.lean#L88) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuLimits.lean](MenuLimits.lean)

`9a972f1e32a2faa53d79481db6b2075b95bed0fb61abba3842e49de0ac3bdc62`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.tendsto_neg`](MenuLimits.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_s`](MenuLimits.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_alpha`](MenuLimits.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_r`](MenuLimits.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_y`](MenuLimits.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_z`](MenuLimits.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_t`](MenuLimits.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_diag`](MenuLimits.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuLoss.lean](MenuLoss.lean)

`a8d63f1a8d4b8394544d18c55b730f9816002b9fe4d404c47869d8be267a3f07`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.loss_eventually`](MenuLoss.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.subband`](MenuLoss.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.extended_loss_eventually`](MenuLoss.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.missing_empty`](MenuLoss.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuMargin.lean](MenuMargin.lean)

`4e2aa77ddb20b1520984ec7338922ebfc34151f6f73625eb67e79681cedbf95f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.tendsto_left`](MenuMargin.lean#L9) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.tendsto_right`](MenuMargin.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.margin_eventually`](MenuMargin.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.pair_lower_eventually`](MenuMargin.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.mass_upper`](MenuMargin.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.mass_gap_eventually`](MenuMargin.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuNumber.lean](MenuNumber.lean)

`a110d9913916e659bc3e2901b581ec32be7c35a0cbc4f94cba6276f67e5a6cb8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.mass_lower`](MenuNumber.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.gain24`](MenuNumber.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.gain49`](MenuNumber.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.threshold24_lt`](MenuNumber.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.threshold49_lt`](MenuNumber.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.room49`](MenuNumber.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuScale.lean](MenuScale.lean)

`dc95c3d9eb98d231c09afd3ff15abc9fa41edd6fdec3f458851f6a6c79fe8482`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.scale_root`](MenuScale.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.scale_margin`](MenuScale.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |

## [MenuTarget.lean](MenuTarget.lean)

`0f9f3e5034643b72892b09a48552485209a2601329a4a9fbda088caab9605be8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.MenuBound.bound24`](MenuTarget.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.bound49`](MenuTarget.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.holes49`](MenuTarget.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.budget_eventually`](MenuTarget.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.translated_necessary`](MenuTarget.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.MenuBound.translated49`](MenuTarget.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixCharges.lean](MixCharges.lean)

`97ab7715957ce717ef3f06e4ad0f72bfdbc6c7b0afe9545d6398d98fb0cd9507`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.kept_le`](MixCharges.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.kept_square`](MixCharges.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.mixed`](MixCharges.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixCubic.lean](MixCubic.lean)

`106e81ec61b88748c88e962464f09673c3f349b60e6b587f59265e6836e09e72`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.cube_count`](MixCubic.lean#L15) | `Quot.sound`, `propext` |
| [`Erdos688.Mix.cube_of_count`](MixCubic.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.cube_total`](MixCubic.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixDiscard.lean](MixDiscard.lean)

`7d5b9a24b28da80555a0a90e32f9f7229b8e9dfc780e83d696bdf731f6c14196`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.support_square`](MixDiscard.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.removed_cross`](MixDiscard.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.kept_cross`](MixDiscard.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixFinite.lean](MixFinite.lean)

`f6a9cb53db71ed37eb39ffcc903829f19527dd3226de5c7b48febf0fa60fe575`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.cost_mono`](MixFinite.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.critical`](MixFinite.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.by_size`](MixFinite.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixHolder.lean](MixHolder.lean)

`8c97510c1705cd126f2f501f2b8804510060cf19673c18fef9efb734845e6df3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.product_cube`](MixHolder.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixLarge.lean](MixLarge.lean)

`aa85bb8228d1e72f40ddd504956e4b270527e71eeb22fdacb8086f6c7f192eb5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.cut_le`](MixLarge.lean#L19) | `Quot.sound`, `propext` |
| [`Erdos688.Mix.parts`](MixLarge.lean#L24) | `Quot.sound`, `propext` |
| [`Erdos688.Mix.removed_squares`](MixLarge.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.removed_mass`](MixLarge.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixPower.lean](MixPower.lean)

`b97244a93afbfbaaaa3c4098f48de0488174f403849476c23e8f297cb224fedc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.cube_scale`](MixPower.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.cost_scale`](MixPower.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.power_scale`](MixPower.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixScale.lean](MixScale.lean)

`cd7e8d91490396c8785f59cb3647a34af59f1fe4d039815dd4b71dfafebafc6c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.mass_floor`](MixScale.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.round_scale`](MixScale.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.side_cost`](MixScale.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.trim_scale`](MixScale.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixShift.lean](MixShift.lean)

`844651ce6b19c65f6a734ae913a5dead67cea6b62ac96430e050dc2e2415b47e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.charge_shift`](MixShift.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.shift_bound`](MixShift.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixSupport.lean](MixSupport.lean)

`4b4ca091f50bd554aee479912382e50107b25b7ca181fe8424dc10e1521ffb93`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.positions`](MixSupport.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.support_pairs`](MixSupport.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.of_moments`](MixSupport.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixTest.lean](MixTest.lean)

`842bbb973ea2304437c5b2d0079e9391c28d47fc7e3a75d3e5dd2051713eb733`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.trimmed_eq`](MixTest.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.trimmed_cost_mono`](MixTest.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.trimmed_critical`](MixTest.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixTransfer.lean](MixTransfer.lean)

`cf7f07a05b769f0240b06662a523d2b71d97fef955cdfb398e61084fac775fd8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.quantitative`](MixTransfer.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.quantitative_trimmed`](MixTransfer.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixTranslate.lean](MixTranslate.lean)

`68d29511c7a22c309c93cad104b5386886393f9690a09f08669bd670dbeb3f46`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.at_site`](MixTranslate.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mix.pick`](MixTranslate.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |

## [MixTrim.lean](MixTrim.lean)

`499554bbc09fbf155053ba57f828d4c54f8b9c97abf1d829e47cec7697f204a8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mix.trimmed_bound`](MixTrim.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |

## [MobileBounds.lean](MobileBounds.lean)

`31271af03bd9df7ff65d094b8458363e893e9f689044eeaacad067322635e709`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mobile.power_eventually`](MobileBounds.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.base_bounds`](MobileBounds.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.base_atTop`](MobileBounds.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.cube_size`](MobileBounds.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |

## [MobileCount.lean](MobileCount.lean)

`f850ed23a212700d0c583eeddc18d4b2482fa98219c4318b349158c8787805cc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mobile.mem_dyadic`](MobileCount.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.dyadic_card`](MobileCount.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.dyadic_lower`](MobileCount.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |

## [MobileHoles.lean](MobileHoles.lean)

`1aaf0dac22412cbe03353b07bbcbe9ca6dd4fd5bbe3df32b029bfb7eeb74edbd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mobile.holes_at_endpoint`](MobileHoles.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |

## [MobileInput.lean](MobileInput.lean)

`b78424705659b59812d09899dfcd31819771020d0c71b1c2c718daf6e3b74a2e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mobile.prepared`](MobileInput.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |

## [MobileSupport.lean](MobileSupport.lean)

`8014324792806716e254e58a48a7e491d12b62bce467d9842b87e659694dea0a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mobile.upper_weight`](MobileSupport.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.upper_square`](MobileSupport.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.split_bands`](MobileSupport.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [MobileTrim.lean](MobileTrim.lean)

`26b95c86fbe2bbb8de9e50ee152275f6511913612aeb76aae990d58082931016`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mobile.holes_with_triples`](MobileTrim.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |

## [MobileWindow.lean](MobileWindow.lean)

`3262952da79b7eba8285d1d06457119d3d81a69d1daf819e9ef5df5444d2e88b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Mobile.enough_width`](MobileWindow.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.width_le`](MobileWindow.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.allowance_le`](MobileWindow.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Mobile.small_square`](MobileWindow.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |

## [Moderate.lean](Moderate.lean)

`6f2172cc63f4ddc44da47c40f068f9df929969f28f537a2ddd17a3fc26c8029d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Window.extreme_size`](Moderate.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.mass_moderate`](Moderate.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventual_moderate`](Moderate.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventual_cover_moderate`](Moderate.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.limsup_le_of_moderate_bound`](Moderate.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |

## [MomentBarrier.lean](MomentBarrier.lean)

`8ed6d6f0ca340a493fb11b1fbddb332a0793d79ccea44d6fb95f3dab492b71e5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Moment.necessary`](MomentBarrier.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.low_profile`](MomentBarrier.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.atoms_sum`](MomentBarrier.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.high_profile`](MomentBarrier.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.interpolate`](MomentBarrier.lean#L149) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.possible_iff`](MomentBarrier.lean#L180) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.eventual_possible`](MomentBarrier.lean#L193) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.eventual_possible_cut`](MomentBarrier.lean#L199) | `Classical.choice`, `Quot.sound`, `propext` |

## [MomentLaw.lean](MomentLaw.lean)

`8624697a28b8a4e63d939889996252c8c40bc08b153517e2dfa26e8cb8d25578`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Moment.W_nonneg`](MomentLaw.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.W_inclusion`](MomentLaw.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.W_sum`](MomentLaw.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.W_single`](MomentLaw.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.W_pair`](MomentLaw.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.W_empty`](MomentLaw.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.W_empty_zero`](MomentLaw.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |

## [MomentPrimes.lean](MomentPrimes.lean)

`44a4a42835c95d788def846f7db8dfa9b28c7613d556175ead9e0e304b123283`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Moment.eventually_prime_weights`](MomentPrimes.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.cut_lt_exp_neg_one`](MomentPrimes.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Moment.eventually_prime_weights_cut`](MomentPrimes.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [OutsideBalance.lean](OutsideBalance.lean)

`ea4b325840335157c738c80685291a9bbeb81d7e961745abdde2ec608a79c495`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Outside.balance`](OutsideBalance.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.hole_of_surplus`](OutsideBalance.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |

## [OutsideCharge.lean](OutsideCharge.lean)

`8d7b140bf4bac137acbe4317c2c69a1305bd38dba8e2a7984d0995d72376f9f4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Outside.finite_price`](OutsideCharge.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.one_price`](OutsideCharge.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.price_bound`](OutsideCharge.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [OutsideProducts.lean](OutsideProducts.lean)

`37246e987536819bf29ea6f0c5cce7220175720c935af6b8fa6c587b95f0a606`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Outside.point_in`](OutsideProducts.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.point_unique`](OutsideProducts.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.active_large`](OutsideProducts.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [OutsideResidue.lean](OutsideResidue.lean)

`85412f735cef0a2692671b4b70b0729131d1a58b2a1b1953b535aaf379755396`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Outside.residue_surj`](OutsideResidue.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.mark_lift`](OutsideResidue.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.one_residue`](OutsideResidue.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |

## [OutsideRows.lean](OutsideRows.lean)

`c8866ff22e53da10713e37d64491e787ad6b4f7dec3320c92995fb0602d5c25c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Outside.place_in`](OutsideRows.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.place_inj`](OutsideRows.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.place_bij`](OutsideRows.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.mark_iff`](OutsideRows.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.mark_move`](OutsideRows.lean#L74) | `propext` |
| [`Erdos688.Outside.mark_same`](OutsideRows.lean#L81) | `propext` |
| [`Erdos688.Outside.mark_at_center`](OutsideRows.lean#L93) | `propext` |

## [OutsideSieve.lean](OutsideSieve.lean)

`8c451ad0e3269c9e466645b34eb4a452840b7b9abf273f51ad4ecb9a75dd804b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Outside.family_count`](OutsideSieve.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.authorized`](OutsideSieve.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Outside.reach`](OutsideSieve.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |

## [Overlap.lean](Overlap.lean)

`ce96172bde5ceea5dd3075fd1f66f217644a1e884145373cb3140e56f5ad2adb`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.local_bound`](Overlap.lean#L14) | `Quot.sound`, `propext` |
| [`Erdos688.cover_bound`](Overlap.lean#L28) | `Quot.sound`, `propext` |
| [`Erdos688.exists_hole`](Overlap.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.interval_bound`](Overlap.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.certificate43`](Overlap.lean#L95) | Ninguno |

## [OverlapAgreement.lean](OverlapAgreement.lean)

`bc49995e6afe4eb231f328fcf0aec38cf1b7ce6a1123ab6a96ee6f860370f47c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.mismatch_le`](OverlapAgreement.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.redundancy_agreement`](OverlapAgreement.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [OverlapKernel.lean](OverlapKernel.lean)

`36aa7bb772db01d891e517a128f228075a8e679164a5eb3c07f8b16f5a15a119`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.off_sum`](OverlapKernel.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.hit_sum`](OverlapKernel.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.off_hit`](OverlapKernel.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.off_weight`](OverlapKernel.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.off_row`](OverlapKernel.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.together_round`](OverlapKernel.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |

## [OverlapLimit.lean](OverlapLimit.lean)

`0b456f8e93712470fda65e7701186c30358b29a881336141a8a9acf6ae46fd50`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.nominal_subset`](OverlapLimit.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.band_inside`](OverlapLimit.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.near_capacity`](OverlapLimit.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.loss_tends_zero`](OverlapLimit.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.small_card_sq`](OverlapLimit.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |

## [OverlapMoment.lean](OverlapMoment.lean)

`b4ae4c060783c86e3dbf94d35a0525049e65bdcfeaeed2875e5a7874a99c88e7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.degree_mono`](OverlapMoment.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.charge_mono`](OverlapMoment.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.degree_add`](OverlapMoment.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.point_cross`](OverlapMoment.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.together_cross`](OverlapMoment.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.cross_upper`](OverlapMoment.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.cross_lower`](OverlapMoment.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |

## [OverlapSync.lean](OverlapSync.lean)

`c8262c0ec2773d8fd12481985f78515b6e98302a25e8684a3ce9864a7ea3d321`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sync.weight_nonneg`](OverlapSync.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.weight_mono`](OverlapSync.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.diag_mono`](OverlapSync.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.diag_cost`](OverlapSync.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.gap_expand`](OverlapSync.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.finite_sync`](OverlapSync.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sync.normalized_sync`](OverlapSync.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackApart.lean](PackApart.lean)

`f9ec9d414bc3346644c1d05fd0a7ab2d362626a482fde4ca40a2ce66c6db3aad`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.apart_lower`](PackApart.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.ticket_upper`](PackApart.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackBase.lean](PackBase.lean)

`2d414e28ddbbd5b02bace1157741150a3b8d92a7ba9cd2532de4f9398917e5fd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.mem_through`](PackBase.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.mem_edges`](PackBase.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.card_through`](PackBase.lean#L35) | `Quot.sound`, `propext` |
| [`Erdos688.Pack.neighbors_subset`](PackBase.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackCollision.lean](PackCollision.lean)

`c62bd1b5e3fcafe32023a7a31c54687d20bccaad9644e1a3076e342a120e8dfe`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.defects_mono`](PackCollision.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.sum_defects`](PackCollision.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.collision_count`](PackCollision.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.scoring_bound`](PackCollision.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackDiagonal.lean](PackDiagonal.lean)

`b2f8020991d7a1a7fe2dd9e7336d6ee1b6082dda57b9b275c32fc766d27aecbf`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.vertices_card`](PackDiagonal.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.vertices_prime`](PackDiagonal.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.vertex_iff_dvd`](PackDiagonal.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.same_vertices`](PackDiagonal.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.diagonal_fiber`](PackDiagonal.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackDivisors.lean](PackDivisors.lean)

`bb129a6c5473f918668c0cb31862d01495b7c050ed92a835d3dad48149e8e2cf`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.many_divisors`](PackDivisors.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.rare_congruence`](PackDivisors.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.ticket_size`](PackDivisors.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.off_diagonal_fiber`](PackDivisors.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackEnergy.lean](PackEnergy.lean)

`8ada97b48bb0c23a5887ad2198beb52f2dfdd4e4c8eb0c5b8772179630b87229`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.mass_algebra`](PackEnergy.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.eventual_high`](PackEnergy.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.sparse_energy`](PackEnergy.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackFourth.lean](PackFourth.lean)

`2f811e39fa1d138a4af85a21a83f6193b52522cefe5cb2ab439e0aa8997235de`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.absorb`](PackFourth.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.fourth_point`](PackFourth.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.fourth_sum`](PackFourth.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.fourth_neighbors`](PackFourth.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackLower.lean](PackLower.lean)

`801e4b0c674b425dfe27d0b963c884d809e07e7ec51784286037bded154e2fca`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.pair_walk_lower`](PackLower.lean#L139) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackReal.lean](PackReal.lean)

`fa85b0780f1d1d8748173c4ab6db81436e745c6e9ccc2211f8fab25db7c09d0c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.walk_budget`](PackReal.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.walk_bound`](PackReal.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.round_two`](PackReal.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.smaller_scale`](PackReal.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackResult.lean](PackResult.lean)

`0fc584a8c209951bd78d2609cfb4dcc82672547fc8f5aa5324558d2ae3868a01`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.concrete_range`](PackResult.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.sparse_08435`](PackResult.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.common_08435`](PackResult.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.pack_limit`](PackResult.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackScale.lean](PackScale.lean)

`8720a3db3fb537f67bfab2e8213384dd8baf151974196cdc3e37e80c56578639`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.scale_budget`](PackScale.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.band_admissible`](PackScale.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.step_ceiling`](PackScale.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.eventual_walk_bound`](PackScale.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackStep.lean](PackStep.lean)

`2a921201e879fcd9a60781f73086d5e11b9c13f604a346a86efde215f4f85cc4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.neighbor_scores`](PackStep.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackThreshold.lean](PackThreshold.lean)

`70aa73e6a6c60f04dc50cf937a2403c403a6339718146ed2d9e2b18983b3086d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.energy_le_degree`](PackThreshold.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.dense_core`](PackThreshold.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.band_dense_core`](PackThreshold.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.choose_pack_band`](PackThreshold.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackWalk.lean](PackWalk.lean)

`c51cbac0ca282060ae25a4eca67573212dff8de729e4107d63fcddc5a224d7d1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.walks_fourth`](PackWalk.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.square_on_high`](PackWalk.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.walks_to_mass`](PackWalk.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [PackWeights.lean](PackWeights.lean)

`ac1b984118010cb39a1d456e08e5cf5aa3bf64937f5e0ea9fc5326a1996ab87b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pack.mem_tickets`](PackWeights.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.card_tickets`](PackWeights.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.ticket_mono`](PackWeights.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.side_gt`](PackWeights.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.side_weight`](PackWeights.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.reduced`](PackWeights.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.same_den`](PackWeights.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pack.ticket_unique`](PackWeights.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [PairCount.lean](PairCount.lean)

`0cff126990dd193d9b85f84174ecb3ab08f0abbde6010837bb952cba2e2e7cb1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeBridge.coprime_of_distinct_primes`](PairCount.lean#L23) | `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.crt_exists`](PairCount.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.pair_as_class`](PairCount.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.pair_bounds`](PairCount.lean#L100) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.jointCount_eq`](PairCount.lean#L114) | `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.joint_bounds`](PairCount.lean#L118) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.pairFloor_le`](PairCount.lean#L131) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.offDiag_length`](PairCount.lean#L148) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.filter_offDiag_aux`](PairCount.lean#L158) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.smallHits_eq`](PairCount.lean#L174) | `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.square_eq`](PairCount.lean#L178) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.primePair_square`](PairCount.lean#L188) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.square_bounds`](PairCount.lean#L201) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.no_cover_of_arithmetic_bounds`](PairCount.lean#L209) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.rows_bound`](PairCount.lean#L259) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.simpleSum_square_bound`](PairCount.lean#L284) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.pairFloor_of_simpleSum`](PairCount.lean#L300) | `Classical.choice`, `Quot.sound`, `propext` |

## [PairLimit.lean](PairLimit.lean)

`9316c715cadaada3670516fd96a89f56c3489469fe9a61dbe5b5d5fccf7ff72c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.pairMass_offDiag`](PairLimit.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_pairMass_offDiag`](PairLimit.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_pair_round`](PairLimit.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_band_pairs`](PairLimit.lean#L146) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_pairCount`](PairLimit.lean#L156) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_pairFloor`](PairLimit.lean#L163) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_pairCount_mem`](PairLimit.lean#L176) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.tendsto_pair_gap`](PairLimit.lean#L190) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.pair_gap_lower`](PairLimit.lean#L207) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_pair_gap`](PairLimit.lean#L212) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_excess_holes`](PairLimit.lean#L225) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_excess_of_cover`](PairLimit.lean#L233) | `Classical.choice`, `Quot.sound`, `propext` |

## [ParityCapacity.lean](ParityCapacity.lean)

`9f1edc4a16940eacd6e3389f2a371ab18e58eb264c4d250cfeda3e27e38e9080`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Side.one_row`](ParityCapacity.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.half_filter`](ParityCapacity.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.capacity`](ParityCapacity.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.parity_cost`](ParityCapacity.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [ParityEntropy.lean](ParityEntropy.lean)

`4eeca4083197b97a739958d6f3da6da68cd065a3c8685510fb120725324aa236`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Side.shape_half`](ParityEntropy.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.shape_two`](ParityEntropy.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.offset_half`](ParityEntropy.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.offset_quarter`](ParityEntropy.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.offset_lower`](ParityEntropy.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.entropy_chord`](ParityEntropy.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.offset_one`](ParityEntropy.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.offset_all`](ParityEntropy.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |

## [ParityLimit.lean](ParityLimit.lean)

`afc78ef2aa259174b7142812a422bfc16032722415384b740cb3e67ee9788594`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Side.eventually_small`](ParityLimit.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.critical_holes`](ParityLimit.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.critical_obstruction`](ParityLimit.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |

## [ParityMargin.lean](ParityMargin.lean)

`3492a9d8db514d5d38866dca2b27afd3ae387cea3b76d322f63300d8aa63ac2f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Side.loc_range`](ParityMargin.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.loc_right`](ParityMargin.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.Estimates.clipped`](ParityMargin.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.scaled_cost`](ParityMargin.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.uniform_cost`](ParityMargin.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.endpoint_gap`](ParityMargin.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |

## [ParityPopulation.lean](ParityPopulation.lean)

`068225804c0c9363f574f8daaa85cd875813f6c988dcf2762560401aad6cad66`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Side.exposed_count`](ParityPopulation.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.exposed_spec`](ParityPopulation.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.exposed_high`](ParityPopulation.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.cover_iff`](ParityPopulation.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |

## [ParitySide.lean](ParitySide.lean)

`b6d812032f09c5b5ff501ef878c710369026647c5a38f62b2307321cd0941a2f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Side.mem_high`](ParitySide.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.high_count`](ParitySide.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.mem_smoothOdd`](ParitySide.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.forced_spec`](ParitySide.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.avoids`](ParitySide.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.forced_card`](ParitySide.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.odd_lower`](ParitySide.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Side.side_count`](ParitySide.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |

## [PassRange.lean](PassRange.lean)

`b96f1464c64b29e801eea4a1471a7450077e79874cfbfd1b798dc220ef064864`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pass.positive_range`](PassRange.lean#L11) | `Classical.choice`, `Quot.sound`, `propext` |

## [PassScale.lean](PassScale.lean)

`3544c81eeb1a7bdb3eb660f8a9b027bc3266f16c1989df6f2decfc0c9c504e8d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pass.power_scale`](PassScale.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pass.exponent_range`](PassScale.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |

## [PassStep.lean](PassStep.lean)

`e79084be24874559702e3e76c43b2dc3135b4b072bb7c19877edac2ad7706cac`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pass.transfer`](PassStep.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pass.at_endpoint`](PassStep.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |

## [PassWindow.lean](PassWindow.lean)

`87b0f03a743a17159b39e7e24b4ceddf75133907795fc5ed3ee2e9eca734829b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Pass.window`](PassWindow.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Pass.power_admits`](PassWindow.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [PatternCost.lean](PatternCost.lean)

`6f4ed9a4446ca6534bc6cc01349381ec1ae0b48417a0dc615226b9fd270b8baa`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.pattern_interpolate`](PatternCost.lean#L19) | `propext` |
| [`Erdos688.AP.pattern_block`](PatternCost.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.pattern_bound`](PatternCost.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_pattern_mixed`](PatternCost.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |

## [Peak.lean](Peak.lean)

`21d57e57bb760c8443ea65276ce9cb9e2222e04ae41400034091a19f9b019369`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Peak.size_bound`](Peak.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Peak.local_bound`](Peak.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Peak.with_holes`](Peak.lean#L110) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Peak.oriented_bound`](Peak.lean#L123) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Peak.holes_or_peaks`](Peak.lean#L134) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Peak.many_eightfold`](Peak.lean#L146) | `Classical.choice`, `Quot.sound`, `propext` |

## [Perturbation.lean](Perturbation.lean)

`850d28e28fd38dd5c51c5041104c1aae1fe3c8a6cbe184a7b8b6607b5bf4d67f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Peak.holes_le_exceptionCost`](Perturbation.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Peak.perturb_two_centers`](Perturbation.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceBlocks.lean](PriceBlocks.lean)

`e39dc31c41fc035ba8371682e131ba7864528342816e2785a5e296bd739607ec`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.exclude_7_10`](PriceBlocks.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_11_30`](PriceBlocks.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_31_72`](PriceBlocks.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_73_138`](PriceBlocks.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_139_226`](PriceBlocks.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_227_310`](PriceBlocks.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_293_358`](PriceBlocks.lean#L107) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_359_400`](PriceBlocks.lean#L121) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_401_430`](PriceBlocks.lean#L135) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_431_438`](PriceBlocks.lean#L149) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_439_442`](PriceBlocks.lean#L163) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_443_448`](PriceBlocks.lean#L177) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_449_462`](PriceBlocks.lean#L193) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_463_478`](PriceBlocks.lean#L209) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_479_490`](PriceBlocks.lean#L229) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_491_498`](PriceBlocks.lean#L249) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_499_502`](PriceBlocks.lean#L275) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_503_508`](PriceBlocks.lean#L301) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_509_520`](PriceBlocks.lean#L327) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_521_540`](PriceBlocks.lean#L372) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_541_556`](PriceBlocks.lean#L436) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_557_562`](PriceBlocks.lean#L495) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_563_568`](PriceBlocks.lean#L564) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_569_570`](PriceBlocks.lean#L633) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_571_576`](PriceBlocks.lean#L709) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_577_586`](PriceBlocks.lean#L794) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_587_592`](PriceBlocks.lean#L908) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_593_598`](PriceBlocks.lean#L1047) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceBound.lean](PriceBound.lean)

`e4b9bcceb5ba584997ec724a5439dbcdced3c78183ca801134fec7b24794262d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.slope_four`](PriceBound.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slope_step`](PriceBound.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slope_anti`](PriceBound.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.curve_between`](PriceBound.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.tangent`](PriceBound.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceBranch.lean](PriceBranch.lean)

`5969fdb6b303298a17c48fe3bb6b20d6ee3366fc7bfb33007381824169a59c83`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.exclude_599_600`](PriceBranch.lean#L162) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_601_606`](PriceBranch.lean#L439) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_607_612`](PriceBranch.lean#L757) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_613_616`](PriceBranch.lean#L1173) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_617_618`](PriceBranch.lean#L1784) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_619_630`](PriceBranch.lean#L2848) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceCRT.lean](PriceCRT.lean)

`d535548edda6a12188010e37b4126aa769db137f1552413d56899a38c73ada34`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.pair_diff_row`](PriceCRT.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.pair_diff_bound`](PriceCRT.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceCover.lean](PriceCover.lean)

`2cfe94fda578ec28aecd2d33c0dacc5fb675beab1ab0624277fe1907994cb1b9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.struck_ok`](PriceCover.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.strikes_ok`](PriceCover.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.local_of_feasible`](PriceCover.lean#L61) | `propext` |
| [`Erdos688.Price.exclude`](PriceCover.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceCyclic.lean](PriceCyclic.lean)

`e6fae9f28aa7a32f453807cf0fbb7415c016101a040de5b4d2d1a6b5ba252f89`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.load_le`](PriceCyclic.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.load_pack`](PriceCyclic.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.pow_mod`](PriceCyclic.lean#L36) | `propext` |
| [`Erdos688.Price.pack_modEq`](PriceCyclic.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.strong_pack_bound`](PriceCyclic.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.cyc_eq`](PriceCyclic.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.cyc_digit`](PriceCyclic.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.cyc_total`](PriceCyclic.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceExact.lean](PriceExact.lean)

`6da254cf5bd88c4c613b414b43deded4243118c08878c683ce3e007907097171`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.no_seven`](PriceExact.lean#L11) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exact_239_598`](PriceExact.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.split_239_598`](PriceExact.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceFactor.lean](PriceFactor.lean)

`009eb576b0dee63387fb98784c8164da0251342f3e182ba33857e6d2578da850`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.rounded_bound`](PriceFactor.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.recover_price`](PriceFactor.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.dictionary`](PriceFactor.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceFamily.lean](PriceFamily.lean)

`625a6bbe66f1405048ab6d9a0f66ff9ef96350d372613697243202876d3026f9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.select_all`](PriceFamily.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.from_outputs`](PriceFamily.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.tested_loss`](PriceFamily.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceLeaf.lean](PriceLeaf.lean)

`5aebc343cbbd6acf163ce23133196266ed710c57a0ce92c8d98856e01ec7ba94`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.single_pay`](PriceLeaf.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.one_charge`](PriceLeaf.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.pay_le`](PriceLeaf.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.prices_ok`](PriceLeaf.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceLift.lean](PriceLift.lean)

`b2fccb98e5bc1ac2c33346326dcec7d6c7ada99ed53626d3c02d7f65b8c3ccb9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.spread_ok`](PriceLift.lean#L17) | `Quot.sound`, `propext` |
| [`Erdos688.Price.ban_rows`](PriceLift.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.ban_parent`](PriceLift.lean#L43) | `Quot.sound`, `propext` |
| [`Erdos688.Price.ban_union`](PriceLift.lean#L53) | `Quot.sound`, `propext` |
| [`Erdos688.Price.ban_close`](PriceLift.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceLimit.lean](PriceLimit.lean)

`c3c6be5ec39a66ed5fb6915886bc1526530415d93f93222de2e5c2900f17d842`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.holes_eventually`](PriceLimit.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exclude_eventually`](PriceLimit.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.upper_limit`](PriceLimit.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceMean.lean](PriceMean.lean)

`30a658ab4f64e3944788e3a1eef1ec8e39e02ad8cf89b04c09da95b518185058`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.lost_sum`](PriceMean.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.vertex_bound`](PriceMean.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.average_bound`](PriceMean.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.query_mean`](PriceMean.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceMore.lean](PriceMore.lean)

`9d479db4e04278f7135449a9af9f5266551ec965427c26035de96f6b245f7cb4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.no_seven_630`](PriceMore.lean#L9) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.exact_239_630`](PriceMore.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.split_239_630`](PriceMore.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceOrder.lean](PriceOrder.lean)

`a228a6d36a674ca7279945863b484e6783e1352f5a2db1eeebec764bd3ff1b88`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.pack_complement`](PriceOrder.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.permits_ok`](PriceOrder.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.avoids_ok`](PriceOrder.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [PricePack.lean](PricePack.lean)

`12621de5224aa3a5031b99e66f93f72890eae873d21a8cc9aa43bfaccae14736`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.base_one`](PricePack.lean#L19) | `propext` |
| [`Erdos688.Price.base_pos`](PricePack.lean#L20) | `propext` |
| [`Erdos688.Price.power_pos`](PricePack.lean#L21) | `propext` |
| [`Erdos688.Price.pack_next`](PricePack.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.pack_lt`](PricePack.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.unpack`](PricePack.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.pack_mod`](PricePack.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.dig_pack`](PricePack.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.dig_and`](PricePack.lean#L63) | `Quot.sound`, `propext` |
| [`Erdos688.Price.ones_pow`](PricePack.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.ones_pack`](PricePack.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.ones_mul`](PricePack.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.const_pack`](PricePack.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.dig_const`](PricePack.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.masked_eq`](PricePack.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.dig_masked`](PricePack.lean#L105) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.total_small`](PricePack.lean#L110) | `Classical.choice`, `Quot.sound`, `propext` |

## [PricePenalty.lean](PricePenalty.lean)

`1eff6e8e2d0170b71106b134314e196fb736e6bcc7b387197094b99444b960b2`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.fee_hit`](PricePenalty.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.motion_eq`](PricePenalty.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.tariff_hit`](PricePenalty.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.lead_eq`](PricePenalty.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |

## [PricePoint.lean](PricePoint.lean)

`0c54ee7dd10ba8879dc65466aefa5d5e9ad648950a597ea2dae497e43281765b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.slack_zero`](PricePoint.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slack_one`](PricePoint.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slack_mono`](PricePoint.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slack_expand`](PricePoint.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slack_early`](PricePoint.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |

## [PricePrime.lean](PricePrime.lean)

`8be045b7798edb09353330c7186c78c86138c8d6a7d78667b106adf52bff7301`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.trial_prime`](PricePrime.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.candidates_mem`](PricePrime.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.complete_of_check`](PricePrime.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.Prefix.phase`](PricePrime.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceQuery.lean](PriceQuery.lean)

`2344dd14c1753958e2c02bc6ea92b4ecd33cb84b872d0b8b63e0449181e2a88c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.estimated_sum`](PriceQuery.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.reference_sum`](PriceQuery.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.probe_bound`](PriceQuery.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.probe_mean`](PriceQuery.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceSites.lean](PriceSites.lean)

`9e46dd8fc6409965e36a5bb8751edfb2fc397f31e9d49f5dda9782046818b744`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.shared_left`](PriceSites.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.shared_right`](PriceSites.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.shared_hits`](PriceSites.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.off_both_sum`](PriceSites.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.pair_diff_sum`](PriceSites.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceSquare.lean](PriceSquare.lean)

`473a63ec9ccefdbe1659274af32b05e9a2aa52c53237143ce974de8bff697234`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.square_nonneg`](PriceSquare.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slack_square`](PriceSquare.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.offset_nonneg`](PriceSquare.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.square_two`](PriceSquare.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.square_five`](PriceSquare.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slack_late`](PriceSquare.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.point`](PriceSquare.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceStop.lean](PriceStop.lean)

`b1c6029261cc3b977c2c557d4f909670239355411db6cbf9988917bd4000e97c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.direction_bound`](PriceStop.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.true_test`](PriceStop.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.stopped_mean`](PriceStop.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceTarget.lean](PriceTarget.lean)

`69ce1ed25caf2ae08a0318eda6ecee09a45c105ade3dd25093df1233e2b9e8bd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.cut_lt`](PriceTarget.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.spare`](PriceTarget.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.below36`](PriceTarget.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.holes36`](PriceTarget.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceWeights.lean](PriceWeights.lean)

`9530384b94a8d37321995d21994b928a8be02011e2337d170f5f6e3bbbe2a14a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.rise_next`](PriceWeights.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.rise_cost`](PriceWeights.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.rise_small`](PriceWeights.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.rise_half`](PriceWeights.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.rise_step`](PriceWeights.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slope_mul`](PriceWeights.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.slope_nonneg`](PriceWeights.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.twice_step`](PriceWeights.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |

## [PriceWindow.lean](PriceWindow.lean)

`962e75d8e39a9492cdba138f76a29b85e08601b65f58c5f4324938ebb96f833e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Price.strip_ok`](PriceWindow.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.translate`](PriceWindow.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Price.reflect_sep`](PriceWindow.lean#L60) | `Quot.sound`, `propext` |
| [`Erdos688.Price.reflect`](PriceWindow.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [PrimeBridge.lean](PrimeBridge.lean)

`e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeBridge.testPrime_iff`](PrimeBridge.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.mem_primes`](PrimeBridge.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.primes_nodup`](PrimeBridge.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.mem_hits`](PrimeBridge.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.mem_smallHits`](PrimeBridge.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.hits_nodup`](PrimeBridge.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.smallHits_nodup`](PrimeBridge.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.covers_iff_list`](PrimeBridge.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.covers_iff_total`](PrimeBridge.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.prime_interval_bound`](PrimeBridge.lean#L88) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.mem_classMembers`](PrimeBridge.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.class_upper`](PrimeBridge.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.class_lower`](PrimeBridge.lean#L132) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.double_count`](PrimeBridge.lean#L158) | `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.incidences_eq`](PrimeBridge.lean#L175) | `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.incidences_le_capacity`](PrimeBridge.lean#L183) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.excess_required`](PrimeBridge.lean#L202) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.no_cover_of_estimates`](PrimeBridge.lean#L210) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeBridge.no_cover_of_capacity_estimates`](PrimeBridge.lean#L220) | `Classical.choice`, `Quot.sound`, `propext` |

## [PrimeMass.lean](PrimeMass.lean)

`389d4c65acec0f02af72b5dc96e4b6cf5a5852fb725441ba04e6406e7ca812ef`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeMass.mertens_upper`](PrimeMass.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeMass.mertens_lower`](PrimeMass.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeMass.mertens_bounds`](PrimeMass.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeMass.mertens_explicit`](PrimeMass.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeMass.mertens`](PrimeMass.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |

## [PrimeMassFactorial.lean](PrimeMassFactorial.lean)

`b958e10caf32d35af34078abb49bb2eb1ef2a890f5e0099ed91417d737498815`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.PrimeMass.log_factorial_bounds`](PrimeMassFactorial.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeMass.log_factorial_eq`](PrimeMassFactorial.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeMass.valuation_bounds`](PrimeMassFactorial.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.PrimeMass.power_remainder_le`](PrimeMassFactorial.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProgressionBlocks.lean](ProgressionBlocks.lean)

`591ccdd0ee8bff8e07e00f0cddd7118bcf8c54bd7b53bad606d9632fc4879f73`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.full_in_slice`](ProgressionBlocks.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.union_of_projection`](ProgressionBlocks.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventually_slices`](ProgressionBlocks.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.projected_explicit`](ProgressionBlocks.lean#L113) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.projected_power`](ProgressionBlocks.lean#L132) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProjectionCost.lean](ProjectionCost.lean)

`ed244db261b39162725cd79104cf11e43cefea683edb4e3b5f8be181ec707572`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.interpolate`](ProjectionCost.lean#L18) | `propext` |
| [`Erdos688.AP.projection_block`](ProjectionCost.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.projection_bound`](ProjectionCost.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProposalBudget.lean](ProposalBudget.lean)

`127f456ebec4c1afe287f54ad6167fe4c65b42942bcb330521dfb59792f54bdb`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Proposal.strip`](ProposalBudget.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.joint_identity`](ProposalBudget.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.joint`](ProposalBudget.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.sample_sub`](ProposalBudget.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.budget`](ProposalBudget.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProposalFalse.lean](ProposalFalse.lean)

`c166bfc11b31d533da3869ee832cc01b27cae593f4276748acf53c484890d786`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Proposal.visits_eq`](ProposalFalse.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.hits_sq`](ProposalFalse.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.visits_pair`](ProposalFalse.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.visits_cauchy`](ProposalFalse.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.false_cap`](ProposalFalse.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProposalFirst.lean](ProposalFirst.lean)

`5ca33b507034f23dc3f781d6b80a70dad1e4930648925e361f210d8cfdc1b261`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Proposal.fresh_sub`](ProposalFirst.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fresh_skip`](ProposalFirst.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fresh_disjoint`](ProposalFirst.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fresh_partition`](ProposalFirst.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fresh_total`](ProposalFirst.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fresh_cost`](ProposalFirst.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fresh_lower`](ProposalFirst.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.waste_nonneg`](ProposalFirst.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.subfamily`](ProposalFirst.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProposalMass.lean](ProposalMass.lean)

`3c485c69a29b0025e8a89e257c5e14b11f33179ffb10f0d464320f1e7082b0ca`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Proposal.split`](ProposalMass.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fee_eq`](ProposalMass.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.surface_eq`](ProposalMass.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fee_bound`](ProposalMass.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.fee_total`](ProposalMass.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProposalRounds.lean](ProposalRounds.lean)

`2506f30b0336d9fa018654a32b90e2cdca77e3444818243bc92c857ca58261f7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Proposal.slow_step`](ProposalRounds.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.Rounds.sub`](ProposalRounds.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.Rounds.mono`](ProposalRounds.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.Rounds.low`](ProposalRounds.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.Rounds.bound`](ProposalRounds.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.numerical`](ProposalRounds.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |

## [ProposalScore.lean](ProposalScore.lean)

`dc31c3650db1838c930c2cf28815b1d1c12100856f8c2a0deca7df2df7bc43a4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Proposal.Stage.rows`](ProposalScore.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.Stage.charge`](ProposalScore.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.Stage.low`](ProposalScore.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Proposal.low_cap`](ProposalScore.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampBands.lean](RampBands.lean)

`64d17a6a581f3e95170f97b338ee155c50f43a9f382236a8d656468453efccb9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.limits`](RampBands.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.band_tendsto`](RampBands.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.rect_mass`](RampBands.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.row_tendsto`](RampBands.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.rows_disjoint`](RampBands.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.board_tendsto`](RampBands.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.band_sub`](RampBands.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.board_info`](RampBands.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampBudget.lean](RampBudget.lean)

`3cbbad531aef3cdd92e7ed7ce62e54f3aae3d088acfb3056981a43d9df6e2c4a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.overlap_budget`](RampBudget.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.moved_lower`](RampBudget.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.many_swaps`](RampBudget.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampCircuit.lean](RampCircuit.lean)

`fbffde71a36b8c91d0e27bdf19f02e4a00134972b5931b1f27be7cb8b97ffb48`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.Circuit.twentyeight`](RampCircuit.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.Circuit.distinct_primes`](RampCircuit.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.Circuit.period_bound`](RampCircuit.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.of_contacts`](RampCircuit.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampContact.lean](RampContact.lean)

`46860f3174933d4c8281b324196dcb5a0e57af8b4dc226980d2511ec587a2c74`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.tag_hits`](RampContact.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.common_tags`](RampContact.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.separate`](RampContact.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.unique`](RampContact.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.ends_inj`](RampContact.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampGraph.lean](RampGraph.lean)

`461d2394c76849f7eb0f3e21be3abb3ed1759cc69a37d45d37e26d1df24a45bd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.mem_links`](RampGraph.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.links_size`](RampGraph.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.links_colored`](RampGraph.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampLoss.lean](RampLoss.lean)

`0548df7ee5e7f76dd5324107afb3b386144cfda37db33e546a1d13dd1f5ed62a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.mass_nn`](RampLoss.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.mass_join`](RampLoss.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.diag_mass`](RampLoss.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.discard`](RampLoss.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.zone_upper`](RampLoss.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.diag_small`](RampLoss.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.eligible_lower`](RampLoss.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampNumber.lean](RampNumber.lean)

`18ea04a7dee595d29bb9b721d68aa3045c9b65e4bdaa695de99e64308416abf0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.log_minor`](RampNumber.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.three_factors`](RampNumber.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.cell_cost`](RampNumber.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.fifty`](RampNumber.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampResult.lean](RampResult.lean)

`f609e9869acb06d8f34d8d867ed699a490baf221a22cea3f3acae1b67339882f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.fourteen`](RampResult.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.fourteen_cover`](RampResult.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampSize.lean](RampSize.lean)

`3753ba01d7938b2fe2c7a66456fdd4ae556b41490633d4350d75e8dc79eec4ae`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.rows_size`](RampSize.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.eligible_size`](RampSize.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.rounding`](RampSize.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.scale_size`](RampSize.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.prune_cost`](RampSize.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampSource.lean](RampSource.lean)

`51446a885c54e203f5f1b5c835ffef92ae4854e71997833b8a15087225021327`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.in_primes`](RampSource.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.col_hit`](RampSource.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.length_lower`](RampSource.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.column_total`](RampSource.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.enough_columns`](RampSource.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |

## [RampSwap.lean](RampSwap.lean)

`fea23a0cfad3fb8ada267405329486b5fdea7822e84af14fbc41f7f5fe54aa88`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ramp.swap_sense`](RampSwap.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.idle_bound`](RampSwap.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ramp.swaps_three`](RampSwap.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [RealBridge.lean](RealBridge.lean)

`61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.rational_cut_iff`](RealBridge.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.reciprocal_cut_iff`](RealBridge.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.prime_iff_isPrime`](RealBridge.lean#L45) | `propext` |
| [`Erdos688.reciprocal_cover_iff`](RealBridge.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.cover_of_exponent_le`](RealBridge.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.admissible_bounded`](RealBridge.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.exponent_le_sup`](RealBridge.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.sup_nonneg`](RealBridge.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.sup_le_of_no_cover`](RealBridge.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.admissible_lt_sup`](RealBridge.lean#L100) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.admissible_iff_lt_sup`](RealBridge.lean#L121) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.targetII_iff_littleO`](RealBridge.lean#L127) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverBound.lean](RecoverBound.lean)

`824ba01346bb71cd5a5e634bd5db41575136105edb61f26784c3ce5092b1bbb3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.charge_nonneg`](RecoverBound.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.score_charge`](RecoverBound.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_score`](RecoverBound.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.recover_mean`](RecoverBound.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.recover_member`](RecoverBound.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.recover_five`](RecoverBound.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverCeiling.lean](RecoverCeiling.lean)

`ce46b4e7dd7255384cf6ca956dc163f231a82f1b791ca5eebc3d5ca65637c35f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.charge_erase`](RecoverCeiling.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.gain_ceiling`](RecoverCeiling.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.deficit_nonneg`](RecoverCeiling.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.deficit_sum`](RecoverCeiling.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverChoice.lean](RecoverChoice.lean)

`d60bcf41b62b35168cb2a97302a2407234fc1f6e218db958f50aea466b9847cb`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.gain_reduce`](RecoverChoice.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.pay_split`](RecoverChoice.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.best_exists`](RecoverChoice.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.best_score`](RecoverChoice.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.best_certificate`](RecoverChoice.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverCriterion.lean](RecoverCriterion.lean)

`dce24e31b154304f0d61b8ba40a26193cada729e4b535410e4884f94d4fc3e59`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.dist_zero`](RecoverCriterion.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.field_energy`](RecoverCriterion.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.deficit_reverse`](RecoverCriterion.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.deficit_certificate`](RecoverCriterion.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.deficit_criterion`](RecoverCriterion.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverDeficit.lean](RecoverDeficit.lean)

`b8efb75516cffcf21d47b47e021fe6cd8e099b490b863a0b78692b728c3eee23`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.dist_mean`](RecoverDeficit.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.charge_le_degree`](RecoverDeficit.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.vertex_polar`](RecoverDeficit.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.pay_mean`](RecoverDeficit.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.deficit_bound`](RecoverDeficit.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.subfamily_bound`](RecoverDeficit.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverExtend.lean](RecoverExtend.lean)

`e020a26852047aef56aa4286ca20c062a976c91aa90af0dfc9ed32dfad5fa32d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.field_bound`](RecoverExtend.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.recover_extension`](RecoverExtend.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.recover_prefix`](RecoverExtend.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverField.lean](RecoverField.lean)

`cba04973f435445225ff874bd95ab3e91caeb5e9c70f6484523401cd1550d2ba`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.field_nonneg`](RecoverField.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.cost_nonneg`](RecoverField.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.field_sum`](RecoverField.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.square_split`](RecoverField.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.dist_split`](RecoverField.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.field_fit`](RecoverField.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.field_scaled`](RecoverField.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverMix.lean](RecoverMix.lean)

`fc35de8dc3d4c4c20f0c887b27a424006a9aa2ff209ff9cfd1d0391b0ff3d6b5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.mean_const`](RecoverMix.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_add`](RecoverMix.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_sub`](RecoverMix.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_mul`](RecoverMix.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_sum`](RecoverMix.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_mono`](RecoverMix.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_nonneg`](RecoverMix.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.member_le_mean`](RecoverMix.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.erase_one`](RecoverMix.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.omit_two`](RecoverMix.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mixed_nonneg`](RecoverMix.lean#L101) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverRows.lean](RecoverRows.lean)

`e6264244600c62b86be47cb14c3b6e29736339a044ed5292f6f99611c57f8b2a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.query_reduce`](RecoverRows.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.unmarked_sum`](RecoverRows.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.query_sum`](RecoverRows.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.test_upper`](RecoverRows.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.mean_pay_lower`](RecoverRows.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverScore.lean](RecoverScore.lean)

`3fad50787eb71b9f93a73a79990f687a71b910419350c2dab978290b158d8bb2`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.charge_sum`](RecoverScore.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.center_error`](RecoverScore.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.charge_sq`](RecoverScore.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.dist_nonneg`](RecoverScore.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.point_score`](RecoverScore.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.score_identity`](RecoverScore.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.score_bounds`](RecoverScore.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverStop.lean](RecoverStop.lean)

`d4f6414e9eae4ce336bc1ed4fb5f8a4eb43e9d1f756347cc960000462f0033bc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.mean_test`](RecoverStop.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.two_anchors`](RecoverStop.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.test_lower`](RecoverStop.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecoverTransfer.lean](RecoverTransfer.lean)

`93e3aec4f63ccffa42c4a62499bcdf53b7b678f0e6fe49fa5b3d24ab5f7e76c5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Recover.dist_expand`](RecoverTransfer.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.dist_scale`](RecoverTransfer.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.dist_ratio`](RecoverTransfer.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Recover.dist_chain`](RecoverTransfer.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |

## [Rectangle.lean](Rectangle.lean)

`4d4e09ae77d40583839c4793667e772c2c4a4bab845b8245a28d0e0b17b5bb2a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.cross_length`](Rectangle.lean#L21) | `Quot.sound`, `propext` |
| [`Erdos688.Bands.cross_hits`](Rectangle.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.rect_length`](Rectangle.lean#L40) | `Quot.sound`, `propext` |
| [`Erdos688.Bands.rect_hits`](Rectangle.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.primePair_rect`](Rectangle.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.floor_rect`](Rectangle.lean#L78) | `Quot.sound`, `propext` |
| [`Erdos688.Bands.rectangle_lower`](Rectangle.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecycleBands.lean](RecycleBands.lean)

`09c100015ef9c21a9a04496ac17af3a00d02beaffd3c255a6f4384a11830a62b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.mem_lower`](RecycleBands.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.lower_sub`](RecycleBands.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.lower_anti`](RecycleBands.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.layers_succ`](RecycleBands.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.layers_disjoint`](RecycleBands.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.layer_cap`](RecycleBands.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.layers_eventual`](RecycleBands.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.layer_limit`](RecycleBands.lean#L89) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecycleFinish.lean](RecycleFinish.lean)

`39306c1a698edb245161f42b64a7577c26c048fb4cb33ef7e912a0490721d73a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.single_map`](RecycleFinish.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.reassign`](RecycleFinish.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.recover`](RecycleFinish.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.recover_band`](RecycleFinish.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecycleLimit.lean](RecycleLimit.lean)

`40452261f45e80e397e1c7517d6f335f9b36e6949778408576ea165cdf681fbd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.series_limit`](RecycleLimit.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.allowance_mul`](RecycleLimit.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.allowance_pos`](RecycleLimit.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.transfer`](RecycleLimit.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.small_loss`](RecycleLimit.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.lower_sup`](RecycleLimit.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecyclePlay.lean](RecyclePlay.lean)

`a01893d37f63dd669ea6e88b6ebcbcefe5af310a10010d02b3dc5b43938df53d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.missed_update`](RecyclePlay.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.gain_empty`](RecyclePlay.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.play`](RecyclePlay.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.play_of_nonpos`](RecyclePlay.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecycleScore.lean](RecycleScore.lean)

`81843fe5607168b5a9fb0971d4c93b44b943838c5feba18dda283225ce32c401`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.rate_le_one`](RecycleScore.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.rate_insert`](RecycleScore.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.sum_gain`](RecycleScore.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.sum_rest`](RecycleScore.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.sum_survivors`](RecycleScore.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.choose_score`](RecycleScore.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecycleStep.lean](RecycleStep.lean)

`5533fe95d9ac60182c6b266e82fd8ad0169495c466d687337ea8feb5144c33ee`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.power_change`](RecycleStep.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.step_algebra`](RecycleStep.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.insert_power`](RecycleStep.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.sum_powers`](RecycleStep.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecycleThreshold.lean](RecycleThreshold.lean)

`782d70da6d991df747c7e604f3973b214bff46ea7528f3c49311842624f788db`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.half_allowance`](RecycleThreshold.lean#L11) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.half_cover`](RecycleThreshold.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.necessary_loss`](RecycleThreshold.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.fixed_barrier_iff`](RecycleThreshold.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |

## [RecycleTotals.lean](RecycleTotals.lean)

`04521aa5dd36b8bf5b9acdbe7ab813dd04681c9c93d54da403d20ec466ae1c74`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.fee_limit`](RecycleTotals.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.lowerSum_bound`](RecycleTotals.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.lowerSum_limit`](RecycleTotals.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.truncate_patch`](RecycleTotals.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |

## [Redundancy.lean](Redundancy.lean)

`81e833f2411438fe3aafb04725c217fc5aea79aa47153490623ad34a05b889ea`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Redundancy.triple_count`](Redundancy.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.triple_moment`](Redundancy.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.cs_repeated`](Redundancy.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.second_identity`](Redundancy.lean#L74) | `propext` |
| [`Erdos688.Redundancy.T_sq_le`](Redundancy.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.T_eq_jointCount`](Redundancy.lean#L97) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.T_lower`](Redundancy.lean#L110) | `Classical.choice`, `Quot.sound`, `propext` |

## [RedundancyBound.lean](RedundancyBound.lean)

`54e5e77e707a00ac0a4d26535791382e7f15291a41a9f0beb6c9664a02ef250e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Redundancy.min_square`](RedundancyBound.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.finite_loss`](RedundancyBound.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.real_loss`](RedundancyBound.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventually_lost`](RedundancyBound.lean#L97) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventual_capacity_loss`](RedundancyBound.lean#L111) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Redundancy.eventual_cover_capacity`](RedundancyBound.lean#L120) | `Classical.choice`, `Quot.sound`, `propext` |

## [RepairGreedy.lean](RepairGreedy.lean)

`10acbddbfd440d520621d2c68b12b71beff6cf83b14eea0c7569174b72c8f984`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.mem_missed`](RepairGreedy.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.rate_pos`](RepairGreedy.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.one_step`](RepairGreedy.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.greedy`](RepairGreedy.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |

## [RepairLimit.lean](RepairLimit.lean)

`ef2e447dff201ea5c05a95eaee8fd4c19c5a2fa2dc1b1dcf8d5aafa748d749e6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.few_of_cover`](RepairLimit.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.robust_of_target`](RepairLimit.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.target_of_robust`](RepairLimit.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.targetII_iff_robust`](RepairLimit.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.robust_iff_littleO`](RepairLimit.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |

## [RepairReserve.lean](RepairReserve.lean)

`6eddd3ad06e022518d15fff1f65b296d10c7a6ae0fe057296ca2b79e12cc2a90`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.top_card`](RepairReserve.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.erase_top`](RepairReserve.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.singles`](RepairReserve.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.patch`](RepairReserve.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [RepairScale.lean](RepairScale.lean)

`c89324b674de6c7a8ce92c0a19bb7c399594fb52d939e08c6eca5eb44280800d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Repair.rate_limit`](RepairScale.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.below_half`](RepairScale.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.budget_limit`](RepairScale.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.bands_patch`](RepairScale.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Repair.eventual_patch`](RepairScale.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |

## [Results.lean](Results.lean)

`1e00c4b9b1e1f32301d58f1d973ae605ac8ade69a34e5f01de094691955205ef`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.eventual_stability`](Results.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.eventual_excess`](Results.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.eventual_holes_of_two_exceptions`](Results.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.eventual_holes_two_centers`](Results.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.eventual_cost_away_from_centers`](Results.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.limsup_le_of_excess`](Results.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnBlock.lean](ReturnBlock.lean)

`7a7ed2af8e8dd140ccb6e7c053e601579d52a277e421af729fc80a66a5d1abaf`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.block_exists`](ReturnBlock.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.offset_free`](ReturnBlock.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.one_block`](ReturnBlock.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnBudget.lean](ReturnBudget.lean)

`3fb615a2e130571225e3c0cda063b884b4daaf5ea7e52f182958703e5b1ff2c1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.pool_subset`](ReturnBudget.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.pool_length`](ReturnBudget.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.scales`](ReturnBudget.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.spread_length`](ReturnBudget.lean#L67) | `propext` |

## [ReturnCover.lean](ReturnCover.lean)

`7ca1dd86bc1182ae1f0f1e091ba6418881657938191c485ea95b37c6cce14d23`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.power_four_seven`](ReturnCover.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.spread_eight`](ReturnCover.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.return_cover`](ReturnCover.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.holes_few_eight`](ReturnCover.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnFive.lean](ReturnFive.lean)

`95abc6ec40e00143890e756e3241e63bc1f489f675b2e63a91358153c59bf6b0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.five_card`](ReturnFive.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.at_start`](ReturnFive.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.five_points`](ReturnFive.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnLaunch.lean](ReturnLaunch.lean)

`931978a9146112481439aa3bb9e8cc9d7d07d0c8ff14ff61a89209981a6568b7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.mem_launch`](ReturnLaunch.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.site_in`](ReturnLaunch.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.fibre_mass`](ReturnLaunch.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.miss_period`](ReturnLaunch.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.launch_bound`](ReturnLaunch.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnMany.lean](ReturnMany.lean)

`250666549bd9da9911bbfd61e39f165f1f4959571aa8f0de75e79856f21d6afb`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.one_scale`](ReturnMany.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.many_scales`](ReturnMany.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.simultaneous`](ReturnMany.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnMass.lean](ReturnMass.lean)

`31b88331c75eba87434e75eb23ae8bdc7ee9d6dc1516ee8cb7532c69ca035b9f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.available_split`](ReturnMass.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.available_lower`](ReturnMass.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.available_mass`](ReturnMass.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnPairs.lean](ReturnPairs.lean)

`25ecdd181e40f62d13088b0d7b60b4783be0581a4d4a9ff6cd0705a65599f09d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.label_small`](ReturnPairs.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.pool_card`](ReturnPairs.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.few_pairs`](ReturnPairs.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.period_info`](ReturnPairs.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.link_class`](ReturnPairs.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnProjection.lean](ReturnProjection.lean)

`9130ffe3806d3d04c40cbfc9cdef0e9a7593b9d02b5d1cf4b337770091923c9e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.flip_links`](ReturnProjection.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.links_to_steps`](ReturnProjection.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.project_mass`](ReturnProjection.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnScale.lean](ReturnScale.lean)

`7e7555f430730002d5ab1734713c6009f5a3563648645246df70822f0b2e802d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.single_class`](ReturnScale.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.dilate_class`](ReturnScale.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnShape.lean](ReturnShape.lean)

`90e124e7671ddfa4b50e00b8be566139ee27d49e63cbcc54bda75271ac2c0621`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.both_card`](ReturnShape.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.both_scale`](ReturnShape.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.fibre_data`](ReturnShape.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.only_pair`](ReturnShape.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnSix.lean](ReturnSix.lean)

`ea5c402b78b5eb6076004a21f7465a2a9a12a73098e38210f55d4e6a4d84b3dd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.subcharges`](ReturnSix.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.mass_six`](ReturnSix.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.six_starts`](ReturnSix.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnStarts.lean](ReturnStarts.lean)

`c9e5cb4076272ad04a651381e547ac673d52c057258631d99f18e78d104334ad`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.mem_returns`](ReturnStarts.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.starts_subset`](ReturnStarts.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.starts_links`](ReturnStarts.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.many_starts`](ReturnStarts.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |

## [ReturnSteps.lean](ReturnSteps.lean)

`cb6a489fa0e8be869a406ffb6eae1b733dbfe77b69b27d8658af1696a0c3250f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Return.point_bounds`](ReturnSteps.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.step_bound`](ReturnSteps.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.two_orders`](ReturnSteps.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Return.charges`](ReturnSteps.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [RothPattern.lean](RothPattern.lean)

`be914935a1127daef76df6ff25e4fc0c380b52ffc65efc0dd421895dda5dd105`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.pattern_count`](RothPattern.lean#L109) | `Classical.choice`, `Quot.sound`, `propext` |

## [RothTwice.lean](RothTwice.lean)

`2419cb08066967812b0bf5d5ed071e397335996f94ced9063cf2d3e0dfae034f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.six_length`](RothTwice.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowBlock.lean](RowBlock.lean)

`0f094f18bf2d333f9647a7acf0735096d964181d5dc7a7dc830291bbb4f23bb4`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.row_aux`](RowBlock.lean#L100) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.row_block`](RowBlock.lean#L135) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.row_block_trivial`](RowBlock.lean#L151) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowCost.lean](RowCost.lean)

`e52f1f8307f08597f3bc3a99e14844fb0b300e80ab9c3868eb31bec31f065d96`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Rows.row_cost`](RowCost.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFraction.lean](RowFraction.lean)

`d5768c053f28afaf5c854318f354918aaf8992559b310890ff25129370d9304d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.combined_loss`](RowFraction.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.combined_holes`](RowFraction.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.tail_positive`](RowFraction.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.improved`](RowFraction.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.strict`](RowFraction.lean#L121) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.shifted`](RowFraction.lean#L129) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionBands.lean](RowFractionBands.lean)

`9109cdd5893aa03419186717f94dd08df71e117c33f649578edea7334e8f5b7b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.attained`](RowFractionBands.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.minimum_le`](RowFractionBands.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.fraction_bounds`](RowFractionBands.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.le_density_of_uniform`](RowFractionBands.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.le_density_iff`](RowFractionBands.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionCut.lean](RowFractionCut.lean)

`52e9fc0f6b188f7010703026faddb2fcd6fb19b595f7064b4b1f9c6fc7a8a8e1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.holes_of_margin`](RowFractionCut.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.holes`](RowFractionCut.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.exclude_of_holes`](RowFractionCut.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.exclude`](RowFractionCut.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.limit_of_exclusion`](RowFractionCut.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.limit_of_liminf`](RowFractionCut.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.limit`](RowFractionCut.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.critical`](RowFractionCut.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.below_baseline_of_liminf`](RowFractionCut.lean#L110) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.below_baseline`](RowFractionCut.lean#L119) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionLoss.lean](RowFractionLoss.lean)

`33767f9a45b339de66648e231fd148b1f5fb091c1dd085994cc2426f912f67d1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.finite_charged`](RowFractionLoss.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.tendsto_lower`](RowFractionLoss.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.charged_lower`](RowFractionLoss.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.loss`](RowFractionLoss.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionNumbers.lean](RowFractionNumbers.lean)

`87198a7eb589309eadf797ee847c934885f114f8aaf65e6c8ed48b5d922ca681`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.cut_10504`](RowFractionNumbers.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.cut_eighth`](RowFractionNumbers.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.cut_seventh`](RowFractionNumbers.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.below36`](RowFractionNumbers.lean#L100) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.limit_of_eighth`](RowFractionNumbers.lean#L104) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.limit_of_cubes`](RowFractionNumbers.lean#L118) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionPowers.lean](RowFractionPowers.lean)

`58fde8c4d0f5d080cd45408847150b509e5cd8f05716b735a17d83b460d3c552`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.trim`](RowFractionPowers.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.blocks`](RowFractionPowers.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.powers_iff`](RowFractionPowers.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.cubes_iff`](RowFractionPowers.lean#L175) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionProfile.lean](RowFractionProfile.lean)

`157746684343672c9bc0a26ef6d574f526e2e3e76450ad77fd2e1ffd425cca40`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.product_bound`](RowFractionProfile.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.completed`](RowFractionProfile.lean#L72) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.density_le`](RowFractionProfile.lean#L107) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionRows.lean](RowFractionRows.lean)

`a3b1070d5a593833e0fb9e5e757ace7728e744ee077624fdd358d313ee14caaa`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.sum_charged`](RowFractionRows.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.length_bounds`](RowFractionRows.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.scale`](RowFractionRows.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowFraction.transfer`](RowFractionRows.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowFractionTail.lean](RowFractionTail.lean)

`38fbc01cea65dfe159f04ec35445e68098e28269af8b4236500555fcd89b786e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowFraction.tail_charged`](RowFractionTail.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowMass.lean](RowMass.lean)

`c81dc1a77b996c655462831db4fc883a9024deb9c228feea1679582cd8d792ee`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.RowMass.coefficient_pos`](RowMass.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.coefficient_le`](RowMass.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.low_degree`](RowMass.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.balanced_even`](RowMass.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.point`](RowMass.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.cost_swap`](RowMass.lean#L85) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.tested_bound`](RowMass.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.truncation`](RowMass.lean#L112) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.crossings`](RowMass.lean#L127) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.sharp_bound`](RowMass.lean#L138) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.row_mass`](RowMass.lean#L147) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.length_bound`](RowMass.lean#L160) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.linear_loss`](RowMass.lean#L178) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.indicator_cost`](RowMass.lean#L197) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.indicator_residual`](RowMass.lean#L213) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.RowMass.indicator_discrepancy`](RowMass.lean#L219) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowOrder.lean](RowOrder.lean)

`69e7b6fe02c11ef6a011044969c5a715efdf76d77578b495167eea3beb2cec98`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Rows.pointWedges_sum`](RowOrder.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.largePartners_antitone`](RowOrder.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.point_tangent`](RowOrder.lean#L116) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowPartition.lean](RowPartition.lean)

`0c566e2016d99f5613e4355e90633e83b0458944794f61805f4d74b031c9b557`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.chunk_inside`](RowPartition.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.chunk_property`](RowPartition.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.chunk_sum`](RowPartition.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.row_sum`](RowPartition.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.row_bound`](RowPartition.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.countChunks_le`](RowPartition.lean#L69) | `propext` |
| [`Erdos688.AP.total_chunks_le`](RowPartition.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.all_rows_bound`](RowPartition.lean#L93) | `Classical.choice`, `Quot.sound`, `propext` |

## [RowTriples.lean](RowTriples.lean)

`77df1fea0c615d14252f89ee379f53e208cd8c961b3342add95c00c10b167fa0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Rows.row_properties`](RowTriples.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.atRow_card`](RowTriples.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.atPosition_card`](RowTriples.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.position_unique`](RowTriples.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.eligibleTriples_card`](RowTriples.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.eventually_distinct_triples`](RowTriples.lean#L91) | `Classical.choice`, `Quot.sound`, `propext` |

## [Rows.lean](Rows.lean)

`9f4ab307ad36ecbdffdd54758efafa640776721ef97a238244b27ecb45297458`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Rows.mem_followers`](Rows.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.w_zero`](Rows.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.row_identity`](Rows.lean#L118) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.rows_identity`](Rows.lean#L139) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.active_point_le`](Rows.lean#L145) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.active_le`](Rows.lean#L173) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.redundancy_le`](Rows.lean#L177) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.choose_cost`](Rows.lean#L196) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.wedge_bound`](Rows.lean#L208) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.eventual_wedges_with_holes`](Rows.lean#L217) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.eventually_wedges`](Rows.lean#L230) | `Classical.choice`, `Quot.sound`, `propext` |

## [SampleChain.lean](SampleChain.lean)

`9bc98ce1a5d34935a1eb8abea569fc8efc87e8e880adc3f2f0082233bb182f59`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sample.iterate`](SampleChain.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.Tests.total`](SampleChain.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.split_count`](SampleChain.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.Tests.holes_lower`](SampleChain.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |

## [SampleMass.lean](SampleMass.lean)

`88dd1c3a3c42f7aa83e2ea0a5d980acebd7ca0a5472a9623c14280d9bf5ab6b9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sample.prob_nonneg`](SampleMass.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.norm`](SampleMass.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.no_hit`](SampleMass.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.val_mul`](SampleMass.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.hit`](SampleMass.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.val_nonneg`](SampleMass.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.val_ge`](SampleMass.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.val_anti`](SampleMass.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.val_le`](SampleMass.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |

## [SampleMean.lean](SampleMean.lean)

`4f9f3ea4cdfcc2195efdd884a604569a50558dbf866890969d7dfd095e8c8e67`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sample.count_card`](SampleMean.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.count_bounds`](SampleMean.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.lower`](SampleMean.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.upper`](SampleMean.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.decreasing`](SampleMean.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.mean`](SampleMean.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.moment`](SampleMean.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.tail_bound`](SampleMean.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [SampleStep.lean](SampleStep.lean)

`cbb884b0443162105de0e6e278c8621909f1ab3166a12ec146c9a8ee3dc8ca4f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sample.cost_nonneg`](SampleStep.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.LocalBound.extend`](SampleStep.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.LocalBound.transfer`](SampleStep.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sample.LocalBound.next`](SampleStep.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [ScaleDensity.lean](ScaleDensity.lean)

`01fbc03fced7ab265e6335db1601138b69e53d6911cde345f0551d07c0b7a49f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Scale.frequency_eq`](ScaleDensity.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.frequency_spike`](ScaleDensity.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.density_iff_target`](ScaleDensity.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |

## [ScaleDrop.lean](ScaleDrop.lean)

`9892bd4c0ddcc059ee99f3f07f819c86366e49b4cff9e581440907f533ec6970`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Scale.mem_deleted`](ScaleDrop.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.restrict_image`](ScaleDrop.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.restrict_few`](ScaleDrop.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.deletion_limit`](ScaleDrop.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.local_few`](ScaleDrop.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [ScaleFrequency.lean](ScaleFrequency.lean)

`51001b01eec0df2a5806a9a1f0d04bf29d93bcf0f3e8ba9d59ec813aa931b73e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Scale.small_index`](ScaleFrequency.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.sparse_iff_target`](ScaleFrequency.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.sparse_iff_littleO`](ScaleFrequency.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [ScaleLocal.lean](ScaleLocal.lean)

`1d1ae8242a1d74bcb746434a276101726d9f2025f76bf5e47c77ae9543b412ef`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Scale.shrink`](ScaleLocal.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.shrink_half_interval`](ScaleLocal.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.shrink_exists`](ScaleLocal.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.tendsto_iff_target`](ScaleLocal.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.target_of_local`](ScaleLocal.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.local_iff_target`](ScaleLocal.lean#L88) | `Classical.choice`, `Quot.sound`, `propext` |

## [ScaleMean.lean](ScaleMean.lean)

`55e471e9b628a00eb9719e7e91a71af8f0c88006efaf462d3196d12e54d1c8d5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Scale.mean_tendsto`](ScaleMean.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.mean_lower_half`](ScaleMean.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.mean_spike`](ScaleMean.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.mean_iff_target`](ScaleMean.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.mean_iff_littleO`](ScaleMean.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |

## [ScaleSequence.lean](ScaleSequence.lean)

`4e1bc37c05c904b078fc92f71b0b096ee27124c1dc281108a8781376e26d5163`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Scale.crossing`](ScaleSequence.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.sequence_iff_target`](ScaleSequence.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.powers_iff_target`](ScaleSequence.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.dyadic_iff_target`](ScaleSequence.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Scale.dyadic_iff_littleO`](ScaleSequence.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [SevenCovers.lean](SevenCovers.lean)

`08fcb2377d296e126fa30f0aba74d0202383793b25f8c951696345ee2fe1fa20`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seven.cover_683_738`](SevenCovers.lean#L190) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.cover_733_734`](SevenCovers.lean#L230) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.cover_739_906`](SevenCovers.lean#L866) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.cover_239_738`](SevenCovers.lean#L915) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.cover_734`](SevenCovers.lean#L918) | `Classical.choice`, `Quot.sound`, `propext` |

## [SevenExact.lean](SevenExact.lean)

`ad49cb9df026e0773ec9c48508d292e4ccc5773909a751735132a74f6e49a3b3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seven.cover_lower`](SevenExact.lean#L9) | `propext` |
| [`Erdos688.Seven.split_at`](SevenExact.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.seven`](SevenExact.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.no_eight`](SevenExact.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.exact_seven`](SevenExact.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.split_seven`](SevenExact.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.exact_734`](SevenExact.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.split_734`](SevenExact.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [SevenPrices.lean](SevenPrices.lean)

`79396f312fe6a07a0171a0c479f47d39dfb1972af43e64bf9466eff100cc8273`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seven.exclude_733_838`](SevenPrices.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.exclude_839_886`](SevenPrices.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.exclude_887_906`](SevenPrices.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seven.no_eleven`](SevenPrices.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |

## [SeventhBlocks.lean](SeventhBlocks.lean)

`095412f7d1e74d384c6cca2a1bf6a62103230eaa48d28781c7c818e845f960ba`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seventh.tile`](SeventhBlocks.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.blocks`](SeventhBlocks.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |

## [SeventhCompletion.lean](SeventhCompletion.lean)

`3514dd2bc693f2ad8a42fe72733fee93cb3cefacafcdc073dbad7f3f6f82f466`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seventh.conserve`](SeventhCompletion.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.missed_card`](SeventhCompletion.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.complete`](SeventhCompletion.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |

## [SeventhCubes.lean](SeventhCubes.lean)

`0ed0fcbe4d86ed15e51599ab07146c86d291977a1e9709a0bb93a0a53d0a5d2e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seventh.row`](SeventhCubes.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |

## [SeventhLoss.lean](SeventhLoss.lean)

`508fb50ae8b4fff07c34b2ad16e550aadc8293258ab7f511a61b27f8f913f329`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seventh.gain_le`](SeventhLoss.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.loss_for_cut`](SeventhLoss.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |

## [SeventhProduct.lean](SeventhProduct.lean)

`aead8b1b320362343f49fa09d7aea2f199311506eab43910d36881e3ad9d8571`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seventh.toll_upper`](SeventhProduct.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.eta_pos`](SeventhProduct.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.cap_pos`](SeventhProduct.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.ratio_one`](SeventhProduct.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.inverse_product`](SeventhProduct.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [SeventhResult.lean](SeventhResult.lean)

`57d7482c223a85dcf6f4916086c51753e385007fc0250ce2ef576a8ce547446b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seventh.gain_lower`](SeventhResult.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.holes`](SeventhResult.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.exclude`](SeventhResult.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Seventh.limit`](SeventhResult.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |

## [SeventhTail.lean](SeventhTail.lean)

`4860f3812b2bb911f5960e2f2b8c800738c4f4c0e606b646a62fe708eadffc39`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Seventh.kernel_eventually`](SeventhTail.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShiftCapacity.lean](ShiftCapacity.lean)

`18229f4671d499b22ea86782e7f85fcb13a14d981e90ac541f0980fb5be60915`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Shift.first_high`](ShiftCapacity.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.charge`](ShiftCapacity.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.two_lists`](ShiftCapacity.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShiftChoice.lean](ShiftChoice.lean)

`c32c044a138b3627d2bc3f59e2837937dea7a15efa51bb0ce6389777fe573b66`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Shift.mem_moved`](ShiftChoice.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.plan_changed`](ShiftChoice.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.hit_dvd`](ShiftChoice.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.cover_iff`](ShiftChoice.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.no_release`](ShiftChoice.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShiftLimit.lean](ShiftLimit.lean)

`3d0e3359a4a09a5eb158c78f0385d44990d3bfcf73f40487ccee094793b3965e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Shift.small_error`](ShiftLimit.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.critical_balance`](ShiftLimit.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.critical_obstruction`](ShiftLimit.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.mass_limit`](ShiftLimit.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShiftList.lean](ShiftList.lean)

`e1998a5b88fed4668cfe18b2177024cb622948222906e9aa6755722578a88140`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Shift.position_spec`](ShiftList.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.position_injective`](ShiftList.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.entries_spec`](ShiftList.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.image_card`](ShiftList.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.separate`](ShiftList.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShiftMargin.lean](ShiftMargin.lean)

`203614f2589a73c42d8e31f4b8df224e292303fb554b7526456b14bf1ca726c1`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Shift.mass_pos`](ShiftMargin.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.close_mass`](ShiftMargin.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.net_gain`](ShiftMargin.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.scaled_lists`](ShiftMargin.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.critical_net`](ShiftMargin.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShiftProduct.lean](ShiftProduct.lean)

`9091e26c38ef11fc3c7a90da9d5d799bb366dcf55e742c1906420e8b9a443c3a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.Shift.large_coprime`](ShiftProduct.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.product_unique`](ShiftProduct.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.product_new`](ShiftProduct.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.product_divisor`](ShiftProduct.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.product_disjoint`](ShiftProduct.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.Shift.product_high`](ShiftProduct.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShortSieve.lean](ShortSieve.lean)

`a70999c751e14f52dff35420c5f8644513750f4e9aa4947cc2ffabe3d6dfec88`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.ShortSieve.prime_sum`](ShortSieve.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.primes_le_square`](ShortSieve.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.weight_cost`](ShortSieve.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.prime_bound`](ShortSieve.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShortSieveInterval.lean](ShortSieveInterval.lean)

`94396acf0d73eedc4c242af3dea9f4149bed2715044e8ca015bb6cd54278aef6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.ShortSieve.multiples_card`](ShortSieveInterval.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.discrepancy`](ShortSieveInterval.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.signed_count`](ShortSieveInterval.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.interval_square`](ShortSieveInterval.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShortSieveKernel.lean](ShortSieveKernel.lean)

`9bd5d6027c119368dfe7d55b12d6ce847636c0f5fc2622f47182367377072b83`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.ShortSieve.expand_square`](ShortSieveKernel.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.common_divisors`](ShortSieveKernel.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.lcm_form`](ShortSieveKernel.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.principal_le`](ShortSieveKernel.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [ShortSieveWeights.lean](ShortSieveWeights.lean)

`3b8b4474c9fb35e024a9e13309930a9a39c441eac89ba9367bfbc3f2d08b4534`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.ShortSieve.moebius_sum`](ShortSieveWeights.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.moebius_between`](ShortSieveWeights.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.inversion`](ShortSieveWeights.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.weight_one`](ShortSieveWeights.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.ShortSieve.weight_abs`](ShortSieveWeights.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveBand.lean](SieveBand.lean)

`59927682c7b7f006a4d003d49f415bd622cf54ef626c3168ed9e5332e192d51f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.upper_succ`](SieveBand.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.upper_empty`](SieveBand.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.clear_nonneg`](SieveBand.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.tail_nonneg`](SieveBand.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.clear_le`](SieveBand.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.upper_nonneg`](SieveBand.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.upper_cost`](SieveBand.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveConclusion.lean](SieveConclusion.lean)

`64dd9507602700f32c6a1bf8f6b3d0d8024e531bd8c8220d17016404cb66275b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.menu_shift`](SieveConclusion.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.loss_forced`](SieveConclusion.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveExpand.lean](SieveExpand.lean)

`d6488b03ee6900b5eb331a92b54cc27ce5d71a7e28f7f344209dc8351046339e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.price_empty`](SieveExpand.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.price_nonneg`](SieveExpand.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.expansion`](SieveExpand.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.product_cost`](SieveExpand.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.product_clear`](SieveExpand.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveGrid.lean](SieveGrid.lean)

`2105cc8eabbb6c4753bf421557aa01cfd7ff1cf13af8361ba728b5a551b1ee60`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.tone_primitive`](SieveGrid.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.tone_period`](SieveGrid.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.tone_symm`](SieveGrid.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.tone_norm`](SieveGrid.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.tone_eq_iff`](SieveGrid.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.tone_conj`](SieveGrid.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.orthogonal`](SieveGrid.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.grid_energy`](SieveGrid.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveMass.lean](SieveMass.lean)

`c6b7c54c66f2e8218aacf77e01bdbc8afd61cd2b613762ef6d3918288ac7b2c9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.SieveMass.log_le_mass`](SieveMass.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.SieveMass.prime_count_le`](SieveMass.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveMenus.lean](SieveMenus.lean)

`4e94b3f4602eae6b1fbe74507908faaf36cc5b7f5062f75435f24415391597f9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.one_term`](SieveMenus.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.complete_wave`](SieveMenus.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.zero_coeff`](SieveMenus.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.centered_wave`](SieveMenus.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.menu_energy`](SieveMenus.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.coeff_energy`](SieveMenus.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveNodes.lean](SieveNodes.lean)

`26389d0671d07206991cc25201bf2c7758c17958a30ffb81da2ef5185766ee8e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.node_range`](SieveNodes.lean#L15) | `propext` |
| [`Erdos688.Sieve.node_order`](SieveNodes.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.node_inj`](SieveNodes.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.phase_tone`](SieveNodes.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.phase_add`](SieveNodes.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.angle_bounds`](SieveNodes.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.phase_factor`](SieveNodes.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.phase_close`](SieveNodes.lean#L88) | `Classical.choice`, `Quot.sound`, `propext` |

## [SievePerturb.lean](SievePerturb.lean)

`a063566e3758ea18f7ab4f26a13c9e58e1fb1f65a0a0ed10d210138ae2aa6b29`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.wave_split`](SievePerturb.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.norm_sq_split`](SievePerturb.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.step_energy`](SievePerturb.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.perturb`](SievePerturb.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveQuadratic.lean](SieveQuadratic.lean)

`36fb9eb649937e1271730d4b1ff6909f751a818ac6535e953f3918732c08e000`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.mem_labels`](SieveQuadratic.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.label_expansion`](SieveQuadratic.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.label_energy`](SieveQuadratic.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.separated`](SieveQuadratic.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.quadratic`](SieveQuadratic.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveSlice.lean](SieveSlice.lean)

`fe5d27165c8b359a723d5defe44eb1aa90bc99aeec68109051b59ed0a99ed6c8`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.SieveSlice.width`](SieveSlice.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.SieveSlice.band_count`](SieveSlice.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.SieveSlice.cost`](SieveSlice.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveSliceCount.lean](SieveSliceCount.lean)

`e83c897c66c8d8a48f6ac4d6fc663d09e10249def16a525ef6342114f4d0a458`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.SieveSlice.prime_count_le`](SieveSliceCount.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.SieveSlice.padded_count`](SieveSliceCount.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |

## [SieveTransfer.lean](SieveTransfer.lean)

`28c01072df24cf5e8ac183c14f8f86c4bd14e1a96e1d27fbffc727ea4315f6a0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Sieve.signed_point`](SieveTransfer.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.signed_sum`](SieveTransfer.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Sieve.transfer`](SieveTransfer.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [SixCenters.lean](SixCenters.lean)

`7829c29c9dfb5b930818c625c0795a39482e416c77d65c216cd3fa98fecf3568`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Color.six_local`](SixCenters.lean#L18) | `Quot.sound`, `propext` |
| [`Erdos688.Color.six_weight_sum`](SixCenters.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.six_weight_local`](SixCenters.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventual_holes_six_colors`](SixCenters.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventual_holes_six_centers`](SixCenters.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.eventual_cost_six_centers`](SixCenters.lean#L87) | `Classical.choice`, `Quot.sound`, `propext` |

## [SixColor.lean](SixColor.lean)

`c7e0bda5ef0ab325551a3fcc2d6698044322746db2d96756572273f22fa283c9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Color.sixSameAt_le`](SixColor.lean#L151) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Color.color_centers_six`](SixColor.lean#L170) | `Classical.choice`, `Quot.sound`, `propext` |

## [SixPattern.lean](SixPattern.lean)

`d5ec6287c2494168b965a1e291bd3d7256b32f23d2856059995248b811a74bd9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.projection_six`](SixPattern.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [SmallWindow.lean](SmallWindow.lean)

`3a7096f56faa78cc587b4b2854df9e88b4d034592eab311c841ca237853eb1df`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Window.lower_nodup`](SmallWindow.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.upper_nodup`](SmallWindow.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.lower_eq_band`](SmallWindow.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.upper_eq_band`](SmallWindow.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.j_add_k`](SmallWindow.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.d_sq_le`](SmallWindow.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventually_d_sq`](SmallWindow.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.lower_energy`](SmallWindow.lean#L97) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventually_lower_length`](SmallWindow.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventually_j_sq`](SmallWindow.lean#L118) | `Classical.choice`, `Quot.sound`, `propext` |

## [StairEnergy.lean](StairEnergy.lean)

`e092ffb0bd5151377329f89e4f84182c756fb4fd5c6e8d954d4c9dc11e70e1ba`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Stair.atPoint_le`](StairEnergy.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.leftCount_half`](StairEnergy.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.atPoint_half`](StairEnergy.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.atPoint_sum`](StairEnergy.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventually_atPoint`](StairEnergy.lean#L113) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventually_stair_bound`](StairEnergy.lean#L131) | `Classical.choice`, `Quot.sound`, `propext` |

## [StairLocal.lean](StairLocal.lean)

`68992c68e6c998ddea67eb840f18c05f3f4ae31220214f61b3a2f6dc6bed6216`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Stair.mem_peaks`](StairLocal.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.counts_eq`](StairLocal.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.stair_nodup`](StairLocal.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.stair_cut`](StairLocal.lean#L82) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.floor_le`](StairLocal.lean#L116) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.point_bound`](StairLocal.lean#L127) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.cut_cost`](StairLocal.lean#L151) | `Quot.sound`, `propext` |
| [`Erdos688.Stair.shortCount_le`](StairLocal.lean#L159) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.stair_sum_bound`](StairLocal.lean#L165) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.sum_point_le`](StairLocal.lean#L218) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.stair_exception_bound`](StairLocal.lean#L226) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.stair_peaks_bound`](StairLocal.lean#L236) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.peak_mass`](StairLocal.lean#L247) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.peak_count`](StairLocal.lean#L262) | `Classical.choice`, `Quot.sound`, `propext` |

## [StairNumbers.lean](StairNumbers.lean)

`152b116f5990bf86c79d300e08406f97fc3f6faf90f73b1a7aae29e28e76c305`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Stair.rel_bounds`](StairNumbers.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.cut_cast`](StairNumbers.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.certificate_le`](StairNumbers.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.lower_crossing`](StairNumbers.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.lower_half`](StairNumbers.lean#L83) | `Classical.choice`, `Quot.sound`, `propext` |

## [Staircase.lean](Staircase.lean)

`7ed05bc87cad6810ed97d8c86506b2e5eaad313bb93f6cc00d554e0ccb09e487`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Stair.edge_zero`](Staircase.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.edge_last`](Staircase.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.edge_strictMono`](Staircase.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.tendsto_mass`](Staircase.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.tendsto_length`](Staircase.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.tendsto_floor`](Staircase.lean#L119) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.tendsto_joint`](Staircase.lean#L128) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventually_floor_lower`](Staircase.lean#L136) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Stair.eventually_length_upper`](Staircase.lean#L145) | `Classical.choice`, `Quot.sound`, `propext` |

## [Steps.lean](Steps.lean)

`f00d7278711850fe406f91a7d931a8ad480b9270fdf47815c8d4880b6e5be77c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.mem_steps`](Steps.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |

## [TableEleven.lean](TableEleven.lean)

`91537581e904f4a1de21cddf15c097bef4efbef80abfbee7e4d748fdfdef3fc5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tables.cover_1871_2477`](TableEleven.lean#L4325) | `Classical.choice`, `Quot.sound`, `propext` |

## [TableExact.lean](TableExact.lean)

`09febf17831227da58c717d1937fc4e59d6949f699d0efc52916499d9c564ca7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tables.cover_739_1870`](TableExact.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.cover_739_2477`](TableExact.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.no_eleven_733_1290`](TableExact.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.seven`](TableExact.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.no_eight`](TableExact.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exact_seven`](TableExact.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.split_seven`](TableExact.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [TablePrices.lean](TablePrices.lean)

`688c08ef5657c4cd76850252490c97c6f21f5cb86126aac1d92113c84d38363b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tables.exclude_907_936`](TablePrices.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_937_946`](TablePrices.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_947_952`](TablePrices.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_953_1008`](TablePrices.lean#L89) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1009_1062`](TablePrices.lean#L106) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1063_1116`](TablePrices.lean#L137) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1117_1180`](TablePrices.lean#L167) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1181_1228`](TablePrices.lean#L202) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1229_1258`](TablePrices.lean#L271) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1259_1276`](TablePrices.lean#L352) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1277_1282`](TablePrices.lean#L457) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.exclude_1283_1290`](TablePrices.lean#L607) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tables.no_eleven_1290`](TablePrices.lean#L616) | `Classical.choice`, `Quot.sound`, `propext` |

## [TableSeven.lean](TableSeven.lean)

`625b02144d4921612457e6be3c2952dc676a686bc176cb91d6f665bb36b259f7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tables.cover_907_1870`](TableSeven.lean#L4923) | `Classical.choice`, `Quot.sound`, `propext` |

## [TenBands.lean](TenBands.lean)

`b191a9bc05a1d5e0ca0b0ef327855d0052c753199862d5ffc1bf7c73540e1ae6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ten.disjoint`](TenBands.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.middle_sub`](TenBands.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.middle_prod`](TenBands.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.lower_mass`](TenBands.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.middle_mass`](TenBands.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.rectangle`](TenBands.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.pair_ceiling`](TenBands.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |

## [TenCost.lean](TenCost.lean)

`24b04baaef46db3b8168803b85c5b78368937ab9297d5415163987b1405dfb6e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ten.pair_square`](TenCost.lean#L14) | `propext` |
| [`Erdos688.Ten.quadratic`](TenCost.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.small_rectangle`](TenCost.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.large_rectangle`](TenCost.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.rect_cost`](TenCost.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.cost`](TenCost.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [TenGrid.lean](TenGrid.lean)

`464cf69ba9211808aec8f194e2cdade52d3ec6aa565858ad3428c062e57e4d40`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ten.rank_mem`](TenGrid.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.rank_lt`](TenGrid.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.rank_inj`](TenGrid.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.box_card`](TenGrid.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.box_mem`](TenGrid.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.outside_le`](TenGrid.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.edge_le`](TenGrid.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.corner_exists`](TenGrid.lean#L104) | `Classical.choice`, `Quot.sound`, `propext` |

## [TenGroups.lean](TenGroups.lean)

`a6ec7af2ae1e3df1d44f4362868f81fe2d707098d94a8c891d9c36ebba9aa2d7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ten.mem_groups`](TenGroups.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.choose_with_tip`](TenGroups.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.tips_cover`](TenGroups.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.points_le_groups`](TenGroups.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.lower_prime`](TenGroups.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.groups_disjoint`](TenGroups.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.collection_size`](TenGroups.lean#L96) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.eventual_groups`](TenGroups.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.eventual_sites`](TenGroups.lean#L118) | `Classical.choice`, `Quot.sound`, `propext` |

## [TenLocal.lean](TenLocal.lean)

`ecd58533162793473fcceb638705a6df379a010c3e6b51a2fb42a72bb431f748`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ten.links_size`](TenLocal.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.links_product`](TenLocal.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.links_subset`](TenLocal.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.lower_middle`](TenLocal.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.lower_upper`](TenLocal.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.point_cost`](TenLocal.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |

## [TenMass.lean](TenMass.lean)

`c5226a8013569cc6c7b6f05576fb45ea5597313d1e2f664d64374bfb36b0856b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ten.rect_le_charge`](TenMass.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.sum_cost`](TenMass.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.eventual_margin`](TenMass.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.eventual_corners`](TenMass.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |

## [TenSets.lean](TenSets.lean)

`ade64e335be8660c9153fc83b1995d67ad502a864bfc4a60872bc64c677fcd73`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Ten.recover`](TenSets.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.forget_inj`](TenSets.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Ten.eventual_ten_sets`](TenSets.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |

## [ThreeCenters.lean](ThreeCenters.lean)

`8c5a5dd2793ea1599729588a9fe7c25e60f72c0fac6a5ee45aeda425d7f2006b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.crosses_length`](ThreeCenters.lean#L18) | `Quot.sound`, `propext` |
| [`Erdos688.Bands.crosses_hits`](ThreeCenters.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.crosses_local`](ThreeCenters.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_cross`](ThreeCenters.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventually_cross_length`](ThreeCenters.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.square_and_crosses`](ThreeCenters.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventual_holes_six`](ThreeCenters.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventual_holes_three_centers`](ThreeCenters.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.eventual_cost_three_centers`](ThreeCenters.lean#L114) | `Classical.choice`, `Quot.sound`, `propext` |

## [ThreeFinite.lean](ThreeFinite.lean)

`1ed5783dc502a829e4dc0f2156d8abb027ab5bf605bd6d4ce9179cb3d206bef6`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Bands.hits_outside`](ThreeFinite.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.move_to_centers`](ThreeFinite.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.sum_outside`](ThreeFinite.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.nsmall_le`](ThreeFinite.lean#L103) | `Quot.sound`, `propext` |
| [`Erdos688.Bands.split_large`](ThreeFinite.lean#L110) | `Quot.sound`, `propext` |
| [`Erdos688.Bands.rect_local`](ThreeFinite.lean#L121) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Bands.square_and_rect`](ThreeFinite.lean#L136) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierBook.lean](TierBook.lean)

`e9f53c6c02abae11a30f4ff3a0aaba6bbcd0719feb7944ba7341916a38249d6f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Menu.token_high`](TierBook.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.token_count`](TierBook.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.tiered_init`](TierBook.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.tiered_funded`](TierBook.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierCharge.lean](TierCharge.lean)

`888ece4ffea98d092c1261a58dbf17f2490ecdf6090b31d9e87fa0dd75e15fb0`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Play.sum_miss`](TierCharge.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.charge`](TierCharge.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.total_drop`](TierCharge.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.waste_formula`](TierCharge.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.total_charge`](TierCharge.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierLegal.lean](TierLegal.lean)

`5c817ec07d26bcaa1b33622a1f5c18d3dd123882cd4b872d8d001f6084dde8f9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Menu.tiered_value`](TierLegal.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.tiered_admissible`](TierLegal.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierMass.lean](TierMass.lean)

`350d3af952d052b5ccd2239430348266fe1cd4baabaee411922943d63e7eb27d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Play.level_zero`](TierMass.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.level_succ`](TierMass.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.same_level`](TierMass.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.same_points`](TierMass.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_zero`](TierMass.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_empty`](TierMass.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_cap`](TierMass.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_nonneg`](TierMass.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_mono`](TierMass.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_weight`](TierMass.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_scale`](TierMass.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_inc`](TierMass.lean#L60) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_gain`](TierMass.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_loss`](TierMass.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Play.points_split`](TierMass.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierPast.lean](TierPast.lean)

`9cc63a8a36ad98b9b4e209783202fcf71c7208301a3eaa956ac12a437b8e89a7`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Book.score_equal`](TierPast.lean#L12) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.rate_same`](TierPast.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.tiered_past`](TierPast.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierResult.lean](TierResult.lean)

`2d4cb9cbcdb1abb81d029c3f7690a8c5b8fd5b0aa01be333485eb3bb7e561945`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Menu.tiered_fee_nonneg`](TierResult.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.tiered_bound`](TierResult.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.tiered_forecast`](TierResult.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.tiered_prefix`](TierResult.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierTests.lean](TierTests.lean)

`23590bc897b0e14aed93f09b2a8eaa75794cee2b02c925de37082cde7b5b7684`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Menu.fee_scale`](TierTests.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.weighted_total`](TierTests.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.change_total`](TierTests.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.weighted_row`](TierTests.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.weighted_cell`](TierTests.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Menu.weighted_global`](TierTests.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [TierWeights.lean](TierWeights.lean)

`7cb189eaf6daa68e075a098fa5a6fe09ee1f415e438c766d70bc565a3dc2c0dc`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Forecast.Tier.v_zero`](TierWeights.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.w_zero`](TierWeights.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.v_pos`](TierWeights.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.v_le`](TierWeights.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.v_mono`](TierWeights.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.v_inc`](TierWeights.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.change_nonneg`](TierWeights.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.change_cap`](TierWeights.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.w_formula`](TierWeights.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.w_inc`](TierWeights.lean#L59) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.w_cap`](TierWeights.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Forecast.Tier.w_le_v`](TierWeights.lean#L77) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleBands.lean](TripleBands.lean)

`68842fb49581666828037cd328719298e69e919c394ead786e78d8e13093bed2`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.low_subset`](TripleBands.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.degree_small_le`](TripleBands.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_band_weight`](TripleBands.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_row_sizes`](TripleBands.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_floors`](TripleBands.lean#L101) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleBound.lean](TripleBound.lean)

`24f93a42cee574f917a8961271b5ea4e8a618d40a2804fd910b4e1b1287fe711`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Rows.weight_le_clipped`](TripleBound.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.weight_sum`](TripleBound.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.clipped_bound`](TripleBound.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.split_clipped`](TripleBound.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.residual_le`](TripleBound.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.eventual_residual`](TripleBound.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.eventual_cover_residual`](TripleBound.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.eventual_many_triples`](TripleBound.lean#L98) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Rows.limsup_le_of_triple_bound`](TripleBound.lean#L107) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleIncidence.lean](TripleIncidence.lean)

`fd393b1a2446013392a610b8b6cc419b7171f2d3115afc4dd22de64707337630`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.triple_energy`](TripleIncidence.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.triple_partial`](TripleIncidence.lean#L116) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.triple_incidence`](TripleIncidence.lean#L190) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleMass.lean](TripleMass.lean)

`d726a36a9c6f44684fc8f6cf1bd6782cfd36f42754cee3a5bd18048fb7963ec5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.subfamily_sum`](TripleMass.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.subfamily_chunks`](TripleMass.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.subfamily_square`](TripleMass.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_low_square`](TripleMass.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.eventual_low_mixed`](TripleMass.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleRow.lean](TripleRow.lean)

`e62c58370d51a667e12fb73532948d4778f04c0d2aca27fded4e6f5853c4b21d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.row_uniq`](TripleRow.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.degree_sum`](TripleRow.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.row_transfer`](TripleRow.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.triple_row`](TripleRow.lean#L156) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleScale.lean](TripleScale.lean)

`e0a544e57df755f98ed745b310ac5c52dda4e77c39c9f46af9e51f4b78780aef`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.eventual_incidence_size`](TripleScale.lean#L50) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_incidence_power`](TripleScale.lean#L84) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleSparse.lean](TripleSparse.lean)

`3792a86125735093720f950aa1e19f00ed7aa22cfbdcd43093bcade8479384dd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.sparse_count`](TripleSparse.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleUnion.lean](TripleUnion.lean)

`3cca8716ae9f7b3a4fd0b3d23f8f2982b74818201ed04f75d836fb0209c8a28f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.triple_target`](TripleUnion.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_triple_explicit`](TripleUnion.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.eventual_triple_power`](TripleUnion.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |

## [TripleWindow.lean](TripleWindow.lean)

`fe3edd2970ffe7686a7a9f65acf1d448b2b7219671d5358d6366667c4ba4807f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Local.dyadic_steps`](TripleWindow.lean#L13) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.dyadic_prime_sq`](TripleWindow.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.dyadic_odd`](TripleWindow.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Local.dyadic_unique`](TripleWindow.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleBlocks.lean](TupleBlocks.lean)

`54bccc06e8d6fc86790887329cc2b8a40a0a93e80bab775c1fe102cc7bafd1cd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.mem_block`](TupleBlocks.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.mono_block`](TupleBlocks.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.divide_block`](TupleBlocks.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.split_block`](TupleBlocks.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.prime_allowed`](TupleBlocks.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.first_count`](TupleBlocks.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleDiameter.lean](TupleDiameter.lean)

`623cffe41ef8c6c22dd08f3f1a6d492ca84dd471c87a8a650ffa71fe9773f577`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.large_card`](TupleDiameter.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.upper_of_diameter`](TupleDiameter.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleGap.lean](TupleGap.lean)

`38db39440098a89b26518787feb722f4595e5e26f34cb38130227a7940d04090`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.limit_of_upper`](TupleGap.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.numeric`](TupleGap.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.strict_of_upper`](TupleGap.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.strict_of_diameter`](TupleGap.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.short_tuples`](TupleGap.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleMoments.lean](TupleMoments.lean)

`0c9326d904a7fa6a3afa3a87e6bb9744c5bc2ab896fdb42a727d5db3c99d5555`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.small_cut`](TupleMoments.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.mean_bounds`](TupleMoments.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.variance_bound`](TupleMoments.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.barrier_floor`](TupleMoments.lean#L71) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleQuadratic.lean](TupleQuadratic.lean)

`1bf2f7ab5aad0340cb2fbf6f32f6f2a8f6f52a4dd9fc588e53d1c8f629cdfe5a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.score_identity`](TupleQuadratic.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.barrier_identity`](TupleQuadratic.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.barrier_empty`](TupleQuadratic.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.score_nonpos`](TupleQuadratic.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.barrier_nonpos`](TupleQuadratic.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.score_floor`](TupleQuadratic.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleShift.lean](TupleShift.lean)

`cebda21a455a35343fcea960c177a6a48933f388b14085db790333c3dd7a301e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.mem_hits`](TupleShift.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.hits_total`](TupleShift.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.shift`](TupleShift.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.omits_middle`](TupleShift.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.sift`](TupleShift.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleSieve.lean](TupleSieve.lean)

`1bcd062842e23e8b487feaead6ac7cb5579a4a49d45be2ff921010067e3b3d5c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.mem_small`](TupleSieve.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.omits_subset`](TupleSieve.lean#L35) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.retain_nonneg`](TupleSieve.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.keep_one`](TupleSieve.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.keep`](TupleSieve.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleStep.lean](TupleStep.lean)

`f7cb5345a3e0681b114f15b8e6c8ef5e9c866f91d81f485d561ef8dda6dcc92a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.bound_large`](TupleStep.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.retain_step`](TupleStep.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.bound_step`](TupleStep.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.all_bound`](TupleStep.lean#L67) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.one_bound`](TupleStep.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleTransfer.lean](TupleTransfer.lean)

`984bce93964a327dc0323a5a2697246993fe0cac7d267ed18928985189470d70`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.omits_above`](TupleTransfer.lean#L14) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.omits_band`](TupleTransfer.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.transfer`](TupleTransfer.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.occupied`](TupleTransfer.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |

## [TupleWindow.lean](TupleWindow.lean)

`88d47da2fce95dc473fca5a1fff4826232121f913fc15b9498cc896874eafd3f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Tuple.window`](TupleWindow.lean#L16) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.log_barrier`](TupleWindow.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Tuple.empty_bound`](TupleWindow.lean#L76) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperConflict.lean](UpperConflict.lean)

`41ade89b0aab02d644ad48b3c075acefa7b2fcc3949c673c6e15ff5eec02f78c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.conflict_bound`](UpperConflict.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperExample.lean](UpperExample.lean)

`045e5670879764293271dbc3761d6b23c91a77befa6acf62be659db1b904a51d`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.conflict81`](UpperExample.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.bound81`](UpperExample.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.impossible81`](UpperExample.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.optimal81`](UpperExample.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperGap.lean](UpperGap.lean)

`973465be3c80be241270a241308b40f4b651ece876f175f3d2b1209d1a07538e`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Center.halves81`](UpperGap.lean#L38) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.gap81`](UpperGap.lean#L42) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Center.no_price81`](UpperGap.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperPairs.lean](UpperPairs.lean)

`c17da270d8cf1e8f895e07b88075da3e5b4834a49e9849f1cb28096977e16eac`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Window.upper_pairs_eq`](UpperPairs.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.tendsto_upper_pairs`](UpperPairs.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventually_upper_pairs_rat`](UpperPairs.lean#L34) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.log_upper_pairs`](UpperPairs.lean#L56) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventually_upper_pairs_precise`](UpperPairs.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventually_upper_pairs`](UpperPairs.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessBands.lean](UpperWitnessBands.lean)

`2ddeaebd145b60a168a248308df7f9fba95acdeb37613040800dec5a748f95ab`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.shifted_cut`](UpperWitnessBands.lean#L20) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.allowed_zero`](UpperWitnessBands.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.free_allowed`](UpperWitnessBands.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.window_subset`](UpperWitnessBands.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.window_limit`](UpperWitnessBands.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.scale_pos`](UpperWitnessBands.lean#L58) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.saving_mono`](UpperWitnessBands.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessDeal.lean](UpperWitnessDeal.lean)

`4e2c80c2284d801d4fd103c543cc6f50ac8b26871a2765bea1a6347936a614ba`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.holes_subset`](UpperWitnessDeal.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.final_subset`](UpperWitnessDeal.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.holes_mono`](UpperWitnessDeal.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.witness_mem`](UpperWitnessDeal.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.exists_deal`](UpperWitnessDeal.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.restrict_deal`](UpperWitnessDeal.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.fiber_subset`](UpperWitnessDeal.lean#L68) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.fiber_congruent`](UpperWitnessDeal.lean#L70) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.fiber_card`](UpperWitnessDeal.lean#L75) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessFinite.lean](UpperWitnessFinite.lean)

`c6aea577333712ef7d52e7fa37a78d575af7f63eeda93f08e5826da8f9228cfd`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.covered_subset`](UpperWitnessFinite.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.covered_mono`](UpperWitnessFinite.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.exists_full_deal`](UpperWitnessFinite.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.finite_gain`](UpperWitnessFinite.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.full_gain`](UpperWitnessFinite.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.simultaneous`](UpperWitnessFinite.lean#L51) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessGain.lean](UpperWitnessGain.lean)

`b9501db964215611805655112d785dd7dcdb63a57ecf0185141417993d94bd1c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.gain_eq`](UpperWitnessGain.lean#L28) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.dealt_weight`](UpperWitnessGain.lean#L36) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.gain_le_card`](UpperWitnessGain.lean#L48) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.positive_double`](UpperWitnessGain.lean#L62) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.positive_pair`](UpperWitnessGain.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessLimit.lean](UpperWitnessLimit.lean)

`fec2b4c58d2b4f76c475b140b1f53a8395b55653a8a2560b8e5363340dd2465a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.estimate_of_totals`](UpperWitnessLimit.lean#L21) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.extend_estimate`](UpperWitnessLimit.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.eventual_holes`](UpperWitnessLimit.lean#L53) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.fraction`](UpperWitnessLimit.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.eventual_pairs`](UpperWitnessLimit.lean#L81) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessNumbers.lean](UpperWitnessNumbers.lean)

`37a565425b95af832d62e714fc9f15ba00d52a8ac637c6af8f8198cb8ef0bb5a`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.numerical_holes`](UpperWitnessNumbers.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.numerical_pairs`](UpperWitnessNumbers.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.nested_pairs`](UpperWitnessNumbers.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessPairs.lean](UpperWitnessPairs.lean)

`6e004725526be6109e86e3383d07cd5ddee305d0dd31168663fd98a4ea632b01`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.pair_shape`](UpperWitnessPairs.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.exists_matching`](UpperWitnessPairs.lean#L41) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.endpoints`](UpperWitnessPairs.lean#L57) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.doubles_restrict`](UpperWitnessPairs.lean#L64) | `Classical.choice`, `Quot.sound`, `propext` |

## [UpperWitnessPrice.lean](UpperWitnessPrice.lean)

`5c37accea065d9bc295dccb3c4ccd62fdaaf57ef62a9915e91ca2d4b88f8a1ca`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Witness.progression_price`](UpperWitnessPrice.lean#L29) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.weight_le_card`](UpperWitnessPrice.lean#L63) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.single_degree`](UpperWitnessPrice.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.no_hit`](UpperWitnessPrice.lean#L74) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.repeat_cost`](UpperWitnessPrice.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.price_weight`](UpperWitnessPrice.lean#L86) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.before`](UpperWitnessPrice.lean#L102) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Witness.before_card`](UpperWitnessPrice.lean#L108) | `Classical.choice`, `Quot.sound`, `propext` |

## [Varnavides.lean](Varnavides.lean)

`441dda33748d36c1f673ccaa21befe0cb4ae8d239e8bff46e9916fa44b237e9c`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.class_card`](Varnavides.lean#L44) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.no_index_triple`](Varnavides.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.window_length`](Varnavides.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.double_windows`](Varnavides.lean#L105) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.ap_count`](Varnavides.lean#L120) | `Classical.choice`, `Quot.sound`, `propext` |

## [WeightedBalance.lean](WeightedBalance.lean)

`d49b8fa065f2334500a4c3409ce60749b7f1a780ae95ddd5aece375322471509`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Weighted.point_balance`](WeightedBalance.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.balance`](WeightedBalance.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.profile_balance`](WeightedBalance.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.price_cover`](WeightedBalance.lean#L40) | `Classical.choice`, `Quot.sound`, `propext` |

## [WeightedCover.lean](WeightedCover.lean)

`c91ac2786aecfded17066ecf70c2775dbbcfe07b3b06fcdf49b810a8d487d280`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Weighted.profile_test`](WeightedCover.lean#L10) | `Classical.choice`, `Quot.sound`, `propext` |

## [WeightedHalves.lean](WeightedHalves.lean)

`131a0e5e44b851509ee91d946aa2900731d121f05792a03b2d496ed817644b61`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Weighted.halves_valid`](WeightedHalves.lean#L15) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.bit_single`](WeightedHalves.lean#L26) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.halves_load`](WeightedHalves.lean#L32) | `Classical.choice`, `Quot.sound`, `propext` |

## [WeightedLimit.lean](WeightedLimit.lean)

`aae6d66811cfcf7b085b2728a2422b0fe28bc722c542554e8ecd60f2a53c9472`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Weighted.eventual_failure`](WeightedLimit.lean#L23) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.scaled_bound`](WeightedLimit.lean#L33) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.numerical_bound`](WeightedLimit.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |

## [WeightedPairs.lean](WeightedPairs.lean)

`0769195adf7679c4eecd8724877361db5b67ccf78e72992d233e722f703fb4e5`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.AP.base_split`](WeightedPairs.lean#L24) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.weighted_lower`](WeightedPairs.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.weighted_margin`](WeightedPairs.lean#L128) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.AP.weighted_large`](WeightedPairs.lean#L148) | `Classical.choice`, `Quot.sound`, `propext` |

## [WeightedRows.lean](WeightedRows.lean)

`ee3b12b6f740c1b9383475ec24e80abe638caee5c76c8af3b5bf8aa2771a5c80`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Weighted.single_valid`](WeightedRows.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.load_of_hit`](WeightedRows.lean#L39) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.exchange`](WeightedRows.lean#L47) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Weighted.sum_price`](WeightedRows.lean#L55) | `Classical.choice`, `Quot.sound`, `propext` |

## [WideExact.lean](WideExact.lean)

`9d1af7f7286ee967b43686921efc5b04af84233711535f3156db6ed52a331e09`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Wide.cover_2477_2502`](WideExact.lean#L69) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.cover_1871_2502`](WideExact.lean#L73) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.no_thirteen`](WideExact.lean#L78) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.no_twelve`](WideExact.lean#L106) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exact_eleven`](WideExact.lean#L114) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.split_eleven`](WideExact.lean#L119) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exact_2477`](WideExact.lean#L125) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.split_2477`](WideExact.lean#L128) | `Classical.choice`, `Quot.sound`, `propext` |

## [WideLast.lean](WideLast.lean)

`1e6105b8a6d170f5ab566e7f83982e18a0ec603f33452db3c3c5ea451f93f5ad`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Wide.exclude_2411_2502`](WideLast.lean#L462) | `Classical.choice`, `Quot.sound`, `propext` |

## [WideMiddle.lean](WideMiddle.lean)

`cf2dc4a94433d58b87bbea5d468c1fe764a182bdd5aa9a47fb201616e2adb98b`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Wide.exclude_2361_2380`](WideMiddle.lean#L92) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2381_2398`](WideMiddle.lean#L246) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2399_2410`](WideMiddle.lean#L426) | `Classical.choice`, `Quot.sound`, `propext` |

## [WidePrice.lean](WidePrice.lean)

`5b6746479795be047af6b2dfbe5acf9f218189f12ca9d5874bdc191a35243bf3`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Wide.masked19_eq`](WidePrice.lean#L18) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.dig_masked19`](WidePrice.lean#L25) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.total_small19`](WidePrice.lean#L30) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.prices19_ok`](WidePrice.lean#L43) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.translate19`](WidePrice.lean#L65) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.reflect19`](WidePrice.lean#L80) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.struck19_ok`](WidePrice.lean#L109) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.strikes19_ok`](WidePrice.lean#L124) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude19`](WidePrice.lean#L140) | `Classical.choice`, `Quot.sound`, `propext` |

## [WideThirteen.lean](WideThirteen.lean)

`db6c8f531bf99364bb9f4300436f128857b4ef3fe7887f32fa7d580792512241`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Wide.exclude_1871_1970`](WideThirteen.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_1971_2038`](WideThirteen.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2039_2128`](WideThirteen.lean#L94) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2129_2190`](WideThirteen.lean#L139) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2191_2238`](WideThirteen.lean#L189) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2239_2280`](WideThirteen.lean#L248) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2281_2310`](WideThirteen.lean#L322) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2311_2340`](WideThirteen.lean#L400) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Wide.exclude_2341_2360`](WideThirteen.lean#L513) | `Classical.choice`, `Quot.sound`, `propext` |

## [WindowBound.lean](WindowBound.lean)

`1f4b55185a84b3a13b2b059bc0c1e9873b0e512e636080483ba9eead515dfa46`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Window.mass_interval`](WindowBound.lean#L22) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.mass_split`](WindowBound.lean#L27) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.local_excess`](WindowBound.lean#L37) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.local_energy`](WindowBound.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.mass_energy`](WindowBound.lean#L54) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventual_mass`](WindowBound.lean#L61) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.eventual_mass_outside`](WindowBound.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Window.high_cardinality`](WindowBound.lean#L89) | `Classical.choice`, `Quot.sound`, `propext` |

## [concentracion/Aligned.lean](concentracion/Aligned.lean)

`24c52788938479b27fec059ba5e05281e09c405b814937c003a0650ec64258ef`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Aligned.qualifies_sound`](concentracion/Aligned.lean#L10) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Aligned.mass_lower`](concentracion/Aligned.lean#L17) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Aligned.aligned12769`](concentracion/Aligned.lean#L45) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Aligned.aligned103399`](concentracion/Aligned.lean#L49) | `Classical.choice`, `Quot.sound`, `propext` |

## [concentracion/Centers.lean](concentracion/Centers.lean)

`6ea0d6943f7fc2f2073f05b930d7f397c8372bd1074073ba9020251593d2e5b9`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Centers.triple_gt`](concentracion/Centers.lean#L10) | `propext` |
| [`Erdos688.Centers.one_center`](concentracion/Centers.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Centers.two_centers`](concentracion/Centers.lean#L46) | `Classical.choice`, `Quot.sound`, `propext` |

## [concentracion/Triangle.lean](concentracion/Triangle.lean)

`f8eba0084c7bb14d58374d901fd7e689553e9d3c86c4b71585285ba015639c3f`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Triangle.edges_le_pairs`](concentracion/Triangle.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.edges_hits_le`](concentracion/Triangle.lean#L49) | `Quot.sound`, `propext` |
| [`Erdos688.Triangle.cover_forces_peaks`](concentracion/Triangle.lean#L79) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.many_tenfold`](concentracion/Triangle.lean#L90) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.edgeList_length`](concentracion/Triangle.lean#L107) | `Quot.sound`, `propext` |
| [`Erdos688.Triangle.edgeList_primes`](concentracion/Triangle.lean#L111) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.edgeList_count`](concentracion/Triangle.lean#L133) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.truncated_bound`](concentracion/Triangle.lean#L147) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.truncated_edgeList_count`](concentracion/Triangle.lean#L156) | `Classical.choice`, `Quot.sound`, `propext` |

## [concentracion/TriangleCRT.lean](concentracion/TriangleCRT.lean)

`cb619ac658de77baa5a9725a70aa9e3d9aa1cc89a56e282210a8056bd0f4cf93`

| Declaración | Axiomas |
|---|---|
| [`Erdos688.Triangle.floorSum_le`](concentracion/TriangleCRT.lean#L10) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.many_tenfold_of_floorSum`](concentracion/TriangleCRT.lean#L19) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.tenfold_of_cover`](concentracion/TriangleCRT.lean#L31) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.concentration`](concentracion/TriangleCRT.lean#L52) | `Classical.choice`, `Quot.sound`, `propext` |
| [`Erdos688.Triangle.tenfold_truncated`](concentracion/TriangleCRT.lean#L66) | `Classical.choice`, `Quot.sound`, `propext` |
