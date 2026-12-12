# Source map

The package uses the namespace `ResearchAtlas.Atlas0111TopologicalMpoFusionSplittingCompatibility`. The code paths in the table are under `output/`. All short names in the proof modules lie in the nested namespace `MPO` unless qualified otherwise. A name such as `Cut.insert` is relative to that namespace.

## Starting point

* `input/atlas/lean/ResearchAtlas/Atlas0111TopologicalMpoFusionSplittingCompatibility/Challenge.lean` contains the comparison statement. Its single placeholder is intentional.
* `ResearchAtlas/Atlas0111TopologicalMpoFusionSplittingCompatibility/Definition.lean` is the unchanged coordinate definition. `Tensor` has two physical slots. `block` reverses the spatial list before taking the matrix product. `stack` contracts one intermediate physical index. `fromRight A j k R` sums $(A^{ik})^\dagger R A^{ij}$ over $i$.
* `Solution.lean` proves the original statement. `Audit.lean` prints it with the witness and reports the transitive axioms. `MPO.lean` is a separate root for the downstream results checked by `Supplement.lean`.

## Argument

| Mathematical step | File and declaration | Scope |
| --- | --- | --- |
| Given data, (IV.10)–(IV.11) and (V.1)–(V.6) | `Definition.lean`, `FlatteningInjective`, `PerronPair`, `Topological`, `Compatible` | The physical dimension is $d$. Labels form `Fin (m+1)` in the challenge. Topology is imposed on $X,Y$ only. |
| Physical word order | `MPO/Product/Block.lean`, `block_stack`, `fromLeft_block_pair`, `fromRight_block_pair`, `reflect_contract` | The right contraction meets the second site first. Reflection transposes the two free labels. |
| Moving to $D=d^2$ | `MPO/Blocking.lean`, `periodic_two`, `eigen_two`, `perron_two` | A positive word of $n$ blocks uses $2n$ sites. The transfer eigenvalue squares. |
| Four contractions of the stack | `MPO/Product.lean`, `stack_detaches` | The internal steps `pass_site`, `detach_three` and `detach_pair` implement the two layers and then the two sites. No stack injectivity is used. |
| Cut on the original bond | `MPO/Compression.lean`, `factor_idempotent`, `Cut`, `exists_cut` | For any finite family there exists a split idempotent. The choice precedes all word and channel quantifiers. Apply it to the two-site stack. |
| Adjacent insertion, trace and stationary forms | `MPO/Cut.lean`, `Cut.insert`, `Cut.fusion`, `Cut.splitting`, `Cut.extract`, `Cut.trace_word`, `Cut.stationary` | The trace lemma requires a nonempty word and includes a single letter. The split maps extract even the empty word on the reduced space. |
| No zero summand and invariant complements | `MPO/Stationary.lean`, `kernel_zero`, `stationary_commutes`, `stationary_complement` | Both positive definite forms live on the cut. The gauge preserves the common scalar $D$. |
| Spanning and nonempty spaces | `MPO/Injectivity.lean`, `span_of_flattening`, `flattening_two`, `span_two`, `bond_nonempty`, `physical_nonempty` | A trace-one matrix excludes a zero bond. Injectivity then excludes an empty physical alphabet. |
| Modules and trace | `MPO/Word.lean`, `simple_wordModule`, `semisimple_wordModule`, `traceWord_wordModule` and `MPO/Trace.lean`, `trace_iso` | Multiplication order in the word algebra is the reverse of the physical order. Equality of full characters determines a semisimple representation. |
| Recovering the identity and every label | `MPO/Character.lean`, `positive_identity`, `positive_trace_iso`, `split_letters` | The augmentation ideal acts on a basis tuple of both modules at once. A finite product of labelled spaces realizes the direct sum, including equal tensors in different slots. |
| Returning to the original bond | `MPO/Fusion.lean`, `pullback`, `fusion`, `compatible_two` | One family works for all positive words, all pairs of neighbouring letters and all channels. Only the middle insertion is required to preserve products. |
| Eigenvalue and Perron ray | `MPO/Metric/Perron.lean`, `Metric.transfer_commutator`, `Metric.perron_ray` | A weighted sum of squares forces the ratio to be scalar. |
| Keeping physical indices open | `MPO/Metric/Boundary.lean`, `Metric.transport_sum`, `Metric.boundary_ray`, `Metric.transport_ray` | Only the inner diagonal index is summed in the detachment step. |
| Four endpoint identities | `MPO/Metric.lean`, `metric_values`, `metric` | One extraction letter and the two broken identities suffice here, together with detachment, spanning and the boundary hypotheses. The two positive coefficients give four complex units. |
| Trace-one formula for any compatible two-site maps | `MPO/Endpoint.lean`, `endpoint_two` | Independent supplement. Gives the common blocked eigenvalue $D$ and the two trace ratios for each label. |
| Channel topology at the same length | `MPO/Channel.lean`, `pair_perron`, `pairChannel`, `channel_detaches`, `channel_topological_two` | Independent supplement. This implication from compatibility is due to Inamura. |

## Reading the quantifiers

In (V.1) the two physical words range independently at every positive length. In (V.2) the same maps work for any positive number of two-site letters. At each label, the four scalar choices in `TwoSidedZipper` precede both free indices. Neither a trace equality at length zero on the original bond nor an identity decomposition of that bond is assumed. The internal structure `Fusion` gives stronger extraction at length zero for the chosen maps. It does not upgrade the periodic hypothesis.

Each reduction starts from the supplied stack. Its quotient is used only inside the proof. Equation (V.3) is an equality on the original virtual space for every ordered pair of blocked physical letters. There is no claim that an arbitrary reduction obtained solely from periodic traces has all these properties. The finite-dimensional implication about symmetry indices, the category-theoretic corollary, and illustrative examples in the paper are outside this Lean target.
