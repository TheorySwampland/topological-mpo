# Fusion and splitting after two-site blocking

This is the Lean companion to the two-site compatibility theorem for topological injective matrix product operators. The two input tensors must already obey both (IV.10) and (IV.11) in [Inamura, arXiv:2602.12053v3](https://arxiv.org/pdf/2602.12053v3). The theorem gives a further block length of two for every prescribed finite nonempty list of injective channels with the exact periodic fusion rule at all positive lengths. It places no bound on preparing those inputs.

[Source map](mapping.md) · [Attribution and license scope](NOTICE.md)

Paths below are relative to the root of the standalone Lean tree. The challenge and solution have separate import environments. Preserve the sibling directories `input/` and `output/`. The external paper and its TeX sources are unnecessary for checking the theorem.

## Reproduction

Use Git, elan and the pinned release `leanprover/lean4:v4.37.0-rc1`. The lock file selects Mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` and its eight transitive packages. The ported arguments are included as Lean source. Lake does not need separate TNLean, QICLean or TauCeti checkouts.

First check the file inventory at the tree root. On a system with GNU coreutils, `sha256sum -c SHA256SUMS` performs the same check.

```sh
shasum -a 256 -c SHA256SUMS
cd output
export LEAN_NUM_THREADS=1
elan toolchain install "$(cat lean-toolchain)"
lake exe cache get
lake build Solution
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Audit.lean
```

The first run requires network access unless the toolchain and pinned dependencies are cached. Keep `lake-manifest.json` unchanged. The main result is the declaration `ResearchAtlas.Atlas0111TopologicalMpoFusionSplittingCompatibility.fusion_splitting_compatibility`. Check the printed witness `Exists.intro 2` and the axiom list. The stronger, fixed-length statement is `MPO.compatible_two` in that namespace.

Build the optional consequences separately, still in `output/`.

```sh
lake build MPO
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Supplement.lean
```

Compare the types and axiom sets with `evidence/axiom.log` and `evidence/supplement.log` at the tree root. Formatting may vary. Each of the 25 main and five supplementary checks reported exactly `propext`, `Classical.choice` and `Quot.sound`.

## Independent replay

From `output/`, use the toolchain's Comparator with its default sandbox on a suitable Linux machine with bubblewrap and user namespaces. Keep both sibling directories visible to the sandbox. Check `lake help comparator` for the host requirements. The default command and the extended check are alternatives for different depths of replay.

```sh
lake comparator --json
lake comparator --paranoid --json
```

The archived comparison used inspected local source on macOS with `--inadvisably-no-sandbox`, because the default sandbox required Linux namespaces. Both JSON reports in `evidence/` therefore say `sandboxed: false`. The extended report records success for Lean default, Lean paranoid, lean4lean, nanoda, con-ron and con-leche. The rebuild started with fresh local modules and reused revision-checked dependencies. This does not certify sandbox isolation or a build of every dependency from source.

Comparator targets only the final existential theorem in `Solution.lean`. The two-site witness is visible in the proof term. The challenge alone contains the expected placeholder. Neither the solution nor the supplement imports it. The supplementary results were compiled and audited separately. The relation between the published diagrams and the chosen matrix coordinates is a mathematical check outside the kernel replay.
