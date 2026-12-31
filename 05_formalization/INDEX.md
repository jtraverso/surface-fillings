# Formalization index · Preprint 1.0

The [combined archive](surface-fillings-lean-1.0.zip) contains the [base snapshot](R326/surface-fillings-lean-R326.zip) and the [extension](R327). The two parts of the proof ledger give 109 locations for 92 distinct names. For source locations of the abbreviated names in both companions see the [lookup table](../02_validation/v1.0/companion_map.log).

## PL construction and common exceptional set

- [History and relative filling](R327/Relative327.lean) retain one witness across Proposition 2.3, Lemma 3.1 and Proposition 5.1.
- [The marked starting ball](R327/MarkedBall.lean), [transport across faces](R327/SeamWalk.lean) and [the quotient chart](R327/SeamOrientation.lean) give the ingredients for [Theorem 1.2](R327/Direct327.lean#L275). The [positive-genus check](R327/CheckSavings.lean) applies the saving to that same witness.
- [The two minima](R327/RouteMin.lean) and [the joint conclusion](R327/JointCosts.lean#L13) give Theorem 1.3 outside one exceptional set.

The [integrated audit](R327/AuditPL.lean) prints definitions, types and dependencies in its [output](R327/check/AuditPL.log). The [extension census](R327/check/census.tsv) gives the source module and line for each named declaration with a recorded location. Ten of these names appear in the final group of the [proof ledger](../06_proof_ledger/ledger-en.md).

## Base snapshot

Read each location below relative to the extracted R326 project. The 99 entries cover 82 distinct names. The [printed statements](R326/raw/statements.txt) and [axiom census](R326/audit/audit.json) are available separately. The [base check](../02_validation/v1.0/root-replay.log) reproduced all 82 statements using Final326 alone. The embedded R326 documentation predates this edition. Its historical links to the development repository are unnecessary for verification.

## Theorem 1.1 · Input and prescribed boundary

| Lean name | Location |
|---|---|
| `Filling.PLInput.Triangulation` | `src/Filling/PolygonInput.lean:127` |
| `Filling.Queue.Shell.ChainResult290` | `src/Filling/StellarResult.lean:54` |
| `Filling.Queue.Shell.budget326` | `src/Volume326.lean:10` |
| `Filling.Queue.Shell.realized326` | `src/Volume326.lean:37` |
| `Filling.Queue.Shell.surface326` | `src/Volume326.lean:51` |

## Theorem 1.1 · Summed budget and uniform bound

| Lean name | Location |
|---|---|
| `Filling.Final.full` | `src/Schedule326.lean:9` |
| `Filling.Final.scale_full` | `src/Log326.lean:38` |
| `Filling.Queue.Shell.strict_gain` | `src/Volume326.lean:12` |
| `Filling.Final.envelope` | `src/Log326.lean:64` |

## Theorem 1.2 · Orientable route, A7 certificate and direct volume

| Lean name | Location |
|---|---|
| `Filling.Final.orientable` | `src/Schedule326.lean:92` |
| `Filling.Triples.A7` | `src/Filling/AllAssemblies.lean:14` |
| `Filling.Final.direct` | `src/Schedule326.lean:99` |

## Theorem 1.2 · Even ranks, dyadic estimate and uniform bound

| Lean name | Location |
|---|---|
| `Filling.Final.evenCost` | `src/Schedule326.lean:12` |
| `Filling.Final.oriented_savings` | `src/Schedule326.lean:35` |
| `Filling.Dyadic.price` | `src/Dyadic312.lean:11` |
| `Filling.Dyadic.bound` | `src/Dyadic312.lean:12` |
| `Filling.Final.scale_even` | `src/Log326.lean:51` |
| `Filling.Final.envelope` | `src/Log326.lean:64` |

## Theorem 1.3 · Family, paths and simultaneous upper bounds

| Lean name | Location |
|---|---|
| `Filling.Contrast.Family.sites294` | `src/Filling/SiteCertificate.lean:39` |
| `Filling.Flexible.Path` | `src/Flexible311.lean:13` |
| `Filling.Final.feasible` | `src/Schedule326.lean:119` |
| `Filling.Final.history_scale` | `src/Final326.lean:14` |
| `Filling.Final.upper_all` | `src/Final326.lean:41` |

## Theorem 1.3 · Lower bounds for every history

| Lean name | Location |
|---|---|
| `Filling.FirstMesh.universal` | `src/Trace313.lean:63` |
| `Filling.FirstMesh.compensation` | `src/Charge314.lean:39` |
| `Filling.Compact.Joint.baselines` | `src/Threshold325.lean:15` |
| `Filling.Compact.Joint.genus_one` | `src/Tails325.lean:77` |

## Theorem 1.3 · First exceptional set and gain in volume

| Lean name | Location |
|---|---|
| `Filling.Compact.Joint.rate` | `src/Record325.lean:17` |
| `Filling.Compact.Joint.first` | `src/Tails325.lean:16` |
| `Filling.Compact.Joint.first_row` | `src/Tails325.lean:21` |
| `Filling.Flexible.bounds` | `src/Tails311.lean:23` |
| `Filling.Final.gains` | `src/Final326.lean:26` |

## Theorem 1.3 · Joint exceptional set and transfer to all fillings

| Lean name | Location |
|---|---|
| `Filling.Compact.Joint.joint` | `src/Tails325.lean:18` |
| `Filling.Final.joint_all` | `src/Final326.lean:50` |
| `Filling.FinalWidth.Hard` | `src/Width326.lean:108` |
| `Filling.FinalWidth.shadow` | `src/Width326.lean:112` |
| `Filling.FinalWidth.filling` | `src/Width326.lean:147` |

## Lemma 2.1 · Weight estimate, short cut and price

| Lean name | Location |
|---|---|
| `Filling.Final.room3` | `src/Cut326.lean:27` |
| `Filling.Final.search` | `src/Cut326.lean:42` |
| `Filling.Final.limit` | `src/Cut326.lean:80` |
| `Filling.Final.toll` | `src/Cut326.lean:12` |
| `Filling.Final.toll_mono` | `src/Cut326.lean:14` |

## Definition 2.2 · Routed histories and physical ordering

| Lean name | Location |
|---|---|
| `Filling.Flexible.Path` | `src/Flexible311.lean:13` |
| `Filling.Flexible.embed` | `src/Flexible311.lean:28` |
| `Filling.Product.physical_turns` | `src/Filling/PhysicalTurns.lean:10` |

## Proposition 2.3 · Accounting for the product layers and cuts

| Lean name | Location |
|---|---|
| `Filling.Flexible.account` | `src/Flexible311.lean:52` |
| `Filling.Final.schedule` | `src/Schedule326.lean:47` |
| `Filling.Final.orientable` | `src/Schedule326.lean:92` |

## Lemma 3.1 · Intermediate complex, marking and topology

| Lean name | Location |
|---|---|
| `Filling.Paper.intermediate` | `src/MainResults.lean:96` |
| `Filling.Queue.Shell.input326` | `src/Volume326.lean:18` |
| `Filling.Triples.finish283` | `src/Filling/SubdivisionGlobal.lean:27` |
| `Filling.Triples.close286` | `src/Filling/AllAssemblies.lean:35` |

## Lemma 4.1 · Sphere filling and PL certificate

| Lean name | Location |
|---|---|
| `Filling.Queue.Shell.ball` | `src/Filling/PaidBall.lean:45` |
| `Filling.Queue.Shell.ball_PL291` | `src/Filling/SwitchPL.lean:68` |

## Proposition 5.1 · Marked layers, boundary charts and relative volume

| Lean name | Location |
|---|---|
| `Filling.Queue.Shell.surface_marked326` | `src/Volume326.lean:76` |
| `Filling.Queue.Shell.A9Result326` | `src/Volume326.lean:109` |
| `Filling.Queue.Shell.a9_full326` | `src/Volume326.lean:127` |

## Remark 5.2 · Comparison of constructions

| Lean name | Location |
|---|---|
| `Filling.Final.direct` | `src/Schedule326.lean:99` |
| `Filling.Queue.Shell.surface326` | `src/Volume326.lean:51` |
| `Filling.Queue.Shell.a9_full326` | `src/Volume326.lean:127` |

## Corollary 5.3 · Binary cycle, component cost and two budgets

| Lean name | Location |
|---|---|
| `Filling.Pairs.Cycle` | `src/Pair300.lean:11` |
| `Filling.Pairs.Fills` | `src/Adaptive301.lean:53` |
| `Filling.Pairs.Closing.installments` | `src/Cycles326.lean:39` |
| `Filling.Pairs.Closing.improved` | `src/Cycles326.lean:36` |
| `Filling.Pairs.Closing.adaptive` | `src/Cycles326.lean:104` |
| `Filling.Pairs.Closing.adaptive53` | `src/Cycles326.lean:149` |

## Corollary 5.3 · Sparse excess and degree at most six

| Lean name | Location |
|---|---|
| `Filling.Pairs.Closing.linear_estimate` | `src/Cycles326.lean:107` |
| `Filling.Pairs.Closing.linear53` | `src/Cycles326.lean:155` |
| `Filling.Pairs.Closing.six53` | `src/Cycles326.lean:162` |

## Lemma 6.1 · Recovering the generating pair and counting types

| Lean name | Location |
|---|---|
| `Filling.Contrast.Family.sites294` | `src/Filling/SiteCertificate.lean:39` |
| `Filling.Mark.faithful` | `src/Supply301.lean:63` |
| `Filling.Sparse.supply` | `src/Supply312.lean:31` |

## Lemma 7.1 · Reading the terminal record

| Lean name | Location |
|---|---|
| `Filling.Compact.Terminal.endReader` | `src/End324.lean:26` |

## Lemma 7.2 · Reading overlapping caps

| Lean name | Location |
|---|---|
| `Filling.Compact.BinaryRim.terse` | `src/Load323.lean:94` |

## Lemma 7.3 · Reading a product layer

| Lean name | Location |
|---|---|
| `Filling.Compact.Joint.universal` | `src/Read325.lean:42` |

## Lemma 8.1 · Joint record and cost

| Lean name | Location |
|---|---|
| `Filling.Compact.Joint.encode` | `src/Encode325.lean:17` |
| `Filling.Compact.Joint.layer` | `src/Price325.lean:22` |
| `Filling.Compact.Joint.pack` | `src/Record325.lean:25` |
| `Filling.Compact.Joint.rate` | `src/Record325.lean:17` |

## Proposition 8.2 · Exceptional sets of unmarked types

| Lean name | Location |
|---|---|
| `Filling.Compact.Joint.frontierAll` | `src/Record325.lean:105` |
| `Filling.Compact.Joint.fractionAll` | `src/Record325.lean:76` |

## Corollary 8.3 · Half the types and a witness

| Lean name | Location |
|---|---|
| `Filling.Compact.Joint.half_types` | `src/Threshold325.lean:40` |
| `Filling.Compact.Joint.witness` | `src/Tails325.lean:113` |

## Lemma 8.4 · Trace and support constraints

| Lean name | Location |
|---|---|
| `Filling.FirstMesh.trace_map` | `src/Trace313.lean:15` |
| `Filling.FirstMesh.traceHyp` | `src/Trace313.lean:40` |
| `Filling.FirstMesh.universal` | `src/Trace313.lean:63` |
| `Filling.FirstMesh.compensation` | `src/Charge314.lean:39` |

## Section 8 · Comparison with the baseline costs

| Lean name | Location |
|---|---|
| `Filling.Compact.Joint.baselines` | `src/Threshold325.lean:15` |
| `Filling.Compact.Joint.above_trace` | `src/Threshold325.lean:26` |
| `Filling.Compact.Joint.crossover` | `src/Tails325.lean:103` |

## Lemma 9.1 · Counting records

| Lean name | Location |
|---|---|
| `Filling.Paper.dictionary` | `src/MainResults.lean:330` |

## Proposition 9.2 · Typical boundary width and incidence transfer

| Lean name | Location |
|---|---|
| `Filling.FinalWidth.typical` | `src/Width326.lean:115` |
| `Filling.FinalWidth.shadow` | `src/Width326.lean:112` |
| `Filling.Width.Bags.narrow` | `src/Side312.lean:68` |
| `Filling.FinalWidth.filling` | `src/Width326.lean:147` |

## Section 10 · Uniform integer estimates

| Lean name | Location |
|---|---|
| `Filling.Final.scale_full` | `src/Log326.lean:38` |
| `Filling.Final.scale_even` | `src/Log326.lean:51` |
| `Filling.Final.envelope` | `src/Log326.lean:64` |
| `Filling.Pairs.Closing.linear53` | `src/Cycles326.lean:155` |
