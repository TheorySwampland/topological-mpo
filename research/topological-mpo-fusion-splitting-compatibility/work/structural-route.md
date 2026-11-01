# Structural route

Status: derivation of two reductions used in the main proof. The research lead has supplied the complementary core-reduction and character-matching arguments, yielding a candidate affirmative proof with two-site blocking. This note records only the two reductions; the combined result remains subject to independent review. The source is the pinned [Inamura paper](https://arxiv.org/pdf/2602.12053v3), Definition IV.1 and Definitions V.1–V.3, printed pages 18 and 34–35. The diagrams were inspected in the PDF. This record uses the repository Markdown style.

## Convention

Write the virtual matrix of a tensor at physical output \(i\) and input \(j\) as \(A^{ij}\), acting from its left virtual bond to its right virtual bond. A physical word ordered from left to right has virtual matrix \(A_n\cdots A_1\). A fusion map is \(f_z:W\to V_z\), and a splitting map is \(g_z:V_z\to W\), where \(W=V_X\otimes V_Y\). Put

\[
C^{ij}=\sum_a X^{ia}\otimes Y^{aj}.
\]

For a positive boundary matrix \(L\), define the two physical-resolved kernels

\[
E^A_{jk}(M)=\sum_i A^{ij}M A^{ik\dagger},\qquad
F^A_{ik}(M)=\sum_j A^{ij}M A^{kj\dagger}.
\]

The transfer map is \(E_A=\sum_jE^A_{jj}=\sum_iF^A_{ii}\). The dagger in \(A^{ik\dagger}\) means the ordinary adjoint of the virtual matrix \(A^{ik}\). This convention agrees with contraction of the left boundary in the source diagrams; a global transpose from a different vectorization convention has no effect on the argument.

The left identities in IV.10 and IV.11 are respectively

\[
E^A_{uv}(E^A_{jk}(L))=\delta_{jk}E^A_{uv}(L),\qquad
F^A_{uv}(F^A_{ik}(L))=\delta_{ik}F^A_{uv}(L).
\]

The right identities are the reflected versions, with the right boundary \(R\). In particular, for physical dimension \(d\), these identities imply

\[
E_A^2(L)=dE_A(L),\qquad E_A^{*2}(R)=dE_A^*(R).
\]

The matrices \(L,R\) in this statement need only be positive definite boundary matrices satisfying the identities. The tensor need not be injective, and these boundary matrices need not themselves be transfer eigenmatrices.

## Product after two-site blocking

If \(X\) and \(Y\) satisfy all four topological identities with positive definite boundary matrices \(L_X,R_X,L_Y,R_Y\), then the composite tensor \(C^{[2]}\) satisfies all four topological identities with

\[
L=L_X\otimes L_Y,\qquad R=R_X\otimes R_Y.
\]

The product tensor \(C\) need not be injective. This claim is only a boundary-identity statement.

To see the left IV.10 identity, let

\[
K_A(n;\mathbf j,\mathbf k)=
\sum_{\mathbf i}
A^{i_nj_n}\cdots A^{i_1j_1}L_A
A^{i_1k_1\dagger}\cdots A^{i_nk_n\dagger}.
\]

Repeated application of the left IV.10 identity gives

\[
K_X(n;\mathbf a,\mathbf b)
=\left(\prod_{t=1}^{n-1}\delta_{a_tb_t}\right)
K_X(1;a_n,b_n).
\]

Expanding \(K_C\) in the intermediate physical labels and applying this equality contracts the \(Y\)-layer outputs at its first \(n-1\) sites. The same topological identity for \(Y\) then removes the first \(n-2\) sites. For every \(n\ge2\), the resulting full tensor equality is

\[
K_C(n;\mathbf j,\mathbf k)
=\left(\prod_{t=1}^{n-2}\delta_{j_tk_t}\right)
K_C(2;(j_{n-1},j_n),(k_{n-1},k_n)).
\]

Taking \(n=4\) proves the left IV.10 identity for \(C^{[2]}\). Reflection proves the right identity. Interchanging input and output, using IV.11 for both factors, proves the remaining two identities. Equivalently, apply the first argument to the physically adjointed tensors, whose stacking order is reversed.

One-site inheritance does not follow from this argument. After the \(X\)-layer is simplified, its remaining one-site kernel still depends on both intermediate labels and prevents immediate elimination of the last \(Y\)-layer site. The two-site block is essential to the stated derivation.

## Bootstrap from broken zipper to two-sided zipper

Let \(C\) be any possibly noninjective tensor satisfying all four topological identities with positive definite \(L,R\). Let \(B_z\) be injective, and suppose \(f_z,g_z\) satisfy positive-length extraction and both broken-zipper identities. In matrix form, these assumptions include

\[
f_z C^{ij}g_z=B_z^{ij},
\]

and, for every pair of physical indices \(p,q\),

\[
f_z C^q C^p=B_z^q f_z C^p,
\qquad
C^q C^p g_z=C^q g_z B_z^p.
\]

The letters \(p,q\) here each stand for a physical output/input pair. No reconstruction assumption is needed for this bootstrap.

Define

\[
G_z^l=f_zE_C(L)f_z^\dagger,
\qquad
G_z^r=g_z^\dagger E_C^*(R)g_z.
\]

Both matrices are positive definite. For example, if \(v^\dagger G_z^lv=0\), positivity of \(L\) implies \(C^{ij\dagger}f_z^\dagger v=0\) for every \(i,j\). Extraction then gives \(B_z^{ij\dagger}v=g_z^\dagger C^{ij\dagger}f_z^\dagger v=0\) for every \(i,j\). Injectivity says that the matrices \(B_z^{ij}\) span the full matrix algebra, so \(v=0\). The right argument is analogous.

The left broken zipper gives

\[
E_{B_z}(G_z^l)
=f_zE_C^2(L)f_z^\dagger
=dG_z^l.
\]

Similarly, (E_{B_z}^*\(G_z^r\)=dG_z^r). Since \(B_z\) is injective, these positive definite eigenmatrices lie on its unique Perron rays. Thus its spectral radius is \(d\), and for its trace-one Perron matrices there are positive numbers \(\alpha_z,\beta_z\) with

\[
G_z^l=\alpha_z\Lambda_z^l,\qquad
G_z^r=\beta_z\Lambda_z^r.
\]

Retaining the physical indices in the same computation gives

\[
\begin{aligned}
E^{B_z}_{jk}(G_z^l)
&=f_zE^C_{jk}(E_C(L))f_z^\dagger\\
&=d f_zE^C_{jk}(L)f_z^\dagger.
\end{aligned}
\]

The second equality is obtained by summing the first physical identity over its diagonal physical indices. Therefore

\[
f_zE^C_{jk}(L)f_z^\dagger
=\frac{\alpha_z}{d}E^{B_z}_{jk}(\Lambda_z^l).
\]

This is the left identity of V.5. Replacing the \(E_{jk}\) kernels by the \(F_{ik}\) kernels proves the left identity of V.6 with the same nonzero constant. Reflection gives both right identities with constant \(\beta_z/d\). Consequently the constants can be chosen as

\[
a_z^l=b_z^l=\frac{\alpha_z}{d},\qquad
a_z^r=b_z^r=\frac{\beta_z}{d}.
\]

This is a full open-index equality, not merely a transfer-matrix or periodic-trace equality. For the actual composite, the boundary matrices in these equalities are exactly the tensor products of the prescribed input Perron matrices.

## Connection to the main proof

These reductions isolate the construction of simultaneous maps satisfying V.2, V.3, and V.4 for the blocked composite. The main proof obtains these maps by passing to the core \(S/(S\cap N)\), where \(S=\operatorname{ran}E_C(L)\) and \(N=\ker E_C^*(R)\), proving that this core is semisimple using its faithful positive Perron matrices, and matching its simple summands to the specified channels by positive-word characters. The bootstrap above then supplies all four two-sided identities without assuming channel topology.
