# Fusion and splitting compatibility

**Research result: an affirmative proof with further blocking size \(b=2\), pending independent review.** The full derivation is in [output/proof.md](output/proof.md). The fixed question and source boundary remain those of [ENTRY.md](ENTRY.md) and [input/README.md](input/README.md).

## Result

The construction has four steps:

1. The composite of the two input tensors satisfies all four topological boundary identities after two-site blocking, with the tensor products of the prescribed input Perron matrices.
2. The resulting positive stationary boundary forms define a quotient of the virtual range by its intersection with the common kernel. This gives extraction, reconstruction between adjacent tensors, and both broken zipper identities.
3. Positive definite stationary forms on this quotient force complete reducibility. The assumed periodic identity at every length identifies the resulting representation with the entire specified channel list, including repeated channels.
4. The topological boundary identities and broken zipper identities imply all four two-sided zipper equations. Explicit positive constants are given in equation (23) of the proof.

The proof does not assume channel topology and does not impose the ordinary zipper equation. Its blocking bound is relative to the supplied Definition-IV.1 tensors, after any initial blocking allowed in the problem.

## Record

| Artifact | Content |
| --- | --- |
| [Proof](output/proof.md) | Complete affirmative derivation, construction of maps and constants, and scope |
| [Structural route](work/structural-route.md) | Product boundary identities and the derivation of the metric zipper |
| [Rotated Kramers–Wannier product](work/kw-rotation.md) | Failed counterexample route, exact affirmative family, and a quotient example |
| [Symbolic calculation](work/kw_rotation.py) | Reproducible determinant, transfer spectrum, and Perron-matrix calculation using `uv` and SymPy |

The symbolic calculation was executed successfully. It shows that compatibility can coexist with a subleading nonzero transfer eigenvalue that survives every finite blocking. The proof therefore uses stationary boundary matrices, rather than an unjustified rank-one transfer assumption.

## Handoff

The exploration has reached its research target at the level of a complete derivation. Independent review remains outstanding, in accordance with the entry's direction to leave that work to a separately assigned task. A future review should focus on the four exact reductions in the proof, especially the two-site product boundary identity and the common-kernel quotient; no numerical experiment substitutes for those universal arguments.

The pinned PDF used to read the missing diagrams was downloaded from `https://arxiv.org/pdf/2602.12053v3` to a temporary directory. The durable derivation includes the corresponding component formulas, so continuation does not depend on that temporary file. No input source or repository instruction file was changed.
