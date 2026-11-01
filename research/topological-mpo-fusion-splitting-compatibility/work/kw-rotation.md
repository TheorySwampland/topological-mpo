# Rotated Kramers–Wannier product

This route did not yield a counterexample. It gives an exact family in which the individual tensors are topological, their one-site composite fails a topological equation, and two-site blocking restores injectivity and compatibility. It also rules out an attempted argument that topological injective tensors must have a rank-one transfer matrix.

## Construction

Use the qubit Kramers–Wannier tensor from Section VI.C of the [pinned source](../input/arxiv-2602.12053v3/source/Tens_Prod.tex), in the following component convention:

\[
K^{ij}_{ab}=\frac{1}{\sqrt2}\delta_{b,j}(-1)^{i(j-a)},
\qquad i,j,a,b\in\{0,1\}.
\]

The indices \(i,j\) are the physical output and input; \(a,b\) are the virtual left and right. Periodic contraction gives the Fourier transform of the discrete derivative, agreeing with the source's formula (VI.41).

Let

\[
U=\begin{pmatrix}c&-s\\s&c\end{pmatrix},\qquad c,s\in\mathbb R,\quad c^2+s^2=1.
\]

Take \(X=K\), \(Y=UK\), and let \(C=KUK\) denote their composite tensor on the four-dimensional bond space. Left or right multiplication by an on-site unitary preserves both (IV.10) and (IV.11): the adjacent unitary and adjoint cancel on contracted physical legs, and the detached identity remains invariant. Thus both inputs are topological injective.

## Exact calculation

The script [kw_rotation.py](kw_rotation.py) computes the following identities symbolically, without imposing \(c^2+s^2=1\) during the polynomial calculation:

\[
\det\operatorname{Flat}(C^{[2]})
=4096c^8s^8(c^4+s^4)^4,
\]

\[
\det(tI-T[C])
=t^{14}\bigl(t-2(c^2+s^2)\bigr)\bigl(t-2(c^2-s^2)\bigr).
\]

Both the transfer map and its adjoint send \(I_4\) to \(2(c^2+s^2)I_4\). Consequently, for \(cs\ne0\), the two-site composite is injective and its trace-one Perron matrices are \(I_4/4\). The blocked transfer eigenvalue is \(4\), and its other potentially nonzero eigenvalue is \(4(c^2-s^2)^2\).

For example, \(c=3/5,s=4/5\) gives a nonzero subleading eigenvalue \(196/625\) after two-site blocking. Further finite blocking cannot remove it. Therefore a proof of the proposition cannot assume that the transfer map becomes rank one after finite blocking.

Run the exact calculation with:

```sh
uv run research/topological-mpo-fusion-splitting-compatibility/work/kw_rotation.py
```

## Compatibility

Choose the initial datum on two physical sites: \(O_X=K^{[2]}\), \(O_Y=(UK)^{[2]}\), and the single channel \(O_z=C^{[2]}\). The periodic fusion identity is tautological. The channel is injective for \(cs\ne0\), and the identity maps on the common four-dimensional composite bond satisfy (V.2)–(V.4). The product of the two trace-one input Perron matrices is

\[
(I_2/2)\otimes(I_2/2)=I_4/4,
\]

which equals both channel Perron matrices. Hence all four identities (V.5)–(V.6) hold with constants equal to one. This verifies the required compatibility for this family directly, and the channel's topological property after sufficient blocking also follows from the source's Section V.C.1.

The one-site failure was observed numerically at \(c=\cos(0.37),s=\sin(0.37)\): the left (IV.10) residual was approximately \(0.9536\), whereas the corresponding residual after two-site blocking was \(2.5\times10^{-15}\). This numerical observation only motivated the failed counterexample route; the exact affirmative family above does not depend on it.

## Quotient example

A useful elementary model for the nilpotent boundary issue is

\[
A_1=E_{11},\qquad A_2=E_{21}\quad\text{on }\mathbb C^2.
\]

For \(\mathcal E(M)=\sum_i A_iMA_i^\dagger\), the two positive matrices

\[
R=\mathcal E(I)=I,\qquad Q=\mathcal E^*(I)=\operatorname{diag}(2,0)
\]

are stationary. The image span is the full space, while the common kernel is \(\mathbb Ce_2\). With \(P=E_{11}\), one has \(A_iPA_j=A_iA_j\), but the inclusion \(g:e_1\mapsto e_1\) does not satisfy an ordinary intertwiner equation for \(A_2\). The induced quotient matrices are \(B_1=1,B_2=0\), and \(A_2g=e_2\ne0=gB_2\). This illustrates why a quotient by the common kernel is needed and why broken zipper identities can hold when strict zipper identities fail. This example is an algebraic illustration, not an admissible MPO counterexample.
