# Attribution and scope of permission

This inventory identifies the licenses and origins of the adapted code. It grants no additional permission for the original problem, the coordinate statement, the remaining proof code or any article. Distribution of those materials requires separate clearance. No third-party paper source, compiled dependency or binary toolchain is included.

## Adapted argument

* [TNLean](https://github.com/LionSR/TNLean/tree/4be0153a42371d519310898e7af23385dd84d729) and [QICLean](https://github.com/LionSR/QICLean/tree/3dd75e7331b4fd7d5473d3ab213692556afd15a6) provide code under Apache-2.0. Their license texts match `output/license/TNLean-QICLean`. The sources retain credits for Sirui Lu and the TNLean and QICLean contributors. See `output/provenance/Tensor` and `output/provenance/Word` for file names, revisions, whole-file digests and selected line ranges. The adaptations change alphabets, bond coordinates, word order, projection arguments and normalization conventions.
* [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/d91980bdc255e6e50506be147ad9bcb88eb9fcc0) supplies the semisimple trace comparison and auxiliary proofs, copyright 2026 The Tau Ceti contributors, Apache-2.0. The adapted proof in `MPO/Trace.lean` specializes to complex scalars and matches finite families of simple factors. The detailed record is `output/provenance/TauCeti`. Its license is `output/license/TauCeti-Mathlib`.
* The three records cover 22 distinct upstream Lean files. The stationary splitting file occurs in two records. Only selected code was adapted. Neither the complete repositories nor their associated paper collections are dependencies of this package.
* [Mathlib](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8) is installed by Lake. `output/provenance/Lake.tsv` maps all nine pinned packages to revisions and license files. Cli carries the MIT license. The other eight use Apache-2.0. `output/license/Lean` and `output/license/Lean-dependency` record the toolchain license and notices.

Preserve the applicable copyright, attribution, license and modification notices when distributing any authorized version. The license terms are given by the respective texts, including [section 4 of Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.html).
