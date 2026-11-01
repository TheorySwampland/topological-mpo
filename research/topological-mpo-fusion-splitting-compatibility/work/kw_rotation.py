# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.14,<2"]
# ///
"""Exact check for the rotated Z2 Kramers–Wannier product.

Run with: uv run research/topological-mpo-fusion-splitting-compatibility/work/kw_rotation.py
Tensor order is (physical output, physical input, virtual left, virtual right).
The variables c and s obey c**2 + s**2 = 1 for the unitary family.
"""

from itertools import product

import sympy as sp


c, s = sp.symbols("c s", real=True)
rotation = sp.Matrix([[c, -s], [s, c]])
kw = {
    (i, j, a, b): int(b == j) * (-1) ** (i * ((j - a) % 2)) / sp.sqrt(2)
    for i, j, a, b in product(range(2), repeat=4)
}
composite = {}
for i, j, a, d, b, e in product(range(2), repeat=6):
    composite[i, j, a, d, b, e] = sp.expand(
        sum(
            kw[i, k, a, b] * rotation[k, ell] * kw[ell, j, d, e]
            for k, ell in product(range(2), repeat=2)
        )
    )

# Rows: (out_1, out_2, in_1, in_2); columns: (left_X, left_Y, right_X, right_Y).
flattening = sp.zeros(16, 16)
for i, j, k, ell, a, d, b, e in product(range(2), repeat=8):
    flattening[8 * i + 4 * k + 2 * j + ell, 8 * a + 4 * d + 2 * b + e] = sum(
        composite[i, j, a, d, x, y] * composite[k, ell, x, y, b, e]
        for x, y in product(range(2), repeat=2)
    )

determinant = sp.factor(flattening.det(method="domain-ge"))
expected_determinant = 4096 * c**8 * s**8 * (c**4 + s**4) ** 4
assert sp.expand(determinant - expected_determinant) == 0

transfer = sp.zeros(16, 16)
for a, d, aa, dd, b, e, bb, ee in product(range(2), repeat=8):
    transfer[8 * a + 4 * d + 2 * aa + dd, 8 * b + 4 * e + 2 * bb + ee] = sum(
        composite[i, j, a, d, b, e] * composite[i, j, aa, dd, bb, ee]
        for i, j in product(range(2), repeat=2)
    )

identity = sp.Matrix([int(i == j) for i, j in product(range(4), repeat=2)])
eigenvalue = 2 * (c**2 + s**2)
assert all(sp.expand(x) == 0 for x in transfer * identity - eigenvalue * identity)
assert all(sp.expand(x) == 0 for x in transfer.T * identity - eigenvalue * identity)

characteristic = transfer.charpoly()
lam = characteristic.gen
expected_characteristic = lam**14 * (lam - 2 * (c**2 + s**2)) * (lam - 2 * (c**2 - s**2))
assert sp.expand(characteristic.as_expr() - expected_characteristic) == 0

print("Two-site injectivity determinant:", determinant)
print("Transfer characteristic polynomial:", sp.factor(characteristic.as_expr()))
print("Both identity fixed-point equations: exact")
