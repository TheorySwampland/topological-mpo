"""Exact finite checks of the inverse-shift example, independent of the Lean proof.

All letters in the chosen basis are real. Multiply f and g by sqrt(d) while
computing, then remove the corresponding factor d from quadratic expressions.
"""

from fractions import Fraction
from itertools import product


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    columns = transpose(b)
    return tuple(tuple(dot(row, col) for col in columns) for row in a)


def matrix_sum(terms):
    return tuple(tuple(map(sum, zip(*rows))) for rows in zip(*terms))


def scale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def unit(d, row, col):
    return tuple(tuple(int(i == row and j == col) for j in range(d)) for i in range(d))


def kron(a, b):
    return tuple(tuple(x * y for x in r for y in s) for r in a for s in b)


def verify_input(d, tensor):
    alphabet = range(d)
    identity = matrix_sum(unit(d, i, i) for i in alphabet)
    for swap, right in product((False, True), repeat=2):
        def letter(i, j):
            return tensor[j, i] if swap else tensor[i, j]

        def contraction(j, k, boundary):
            def term(i):
                a, b = letter(i, j), letter(i, k)
                if right:
                    return multiply(multiply(transpose(b), boundary), a)
                return multiply(multiply(a, boundary), transpose(b))
            return matrix_sum(term(i) for i in alphabet)

        transfer = matrix_sum(contraction(j, j, identity) for j in alphabet)
        require(transfer == scale(d, identity), (d, "transfer"))
        for j, k, u, v in product(alphabet, repeat=4):
            lhs = contraction(u, v, contraction(j, k, identity))
            rhs = scale(int(j == k), contraction(u, v, identity))
            require(lhs == rhs, (d, "IV.10–11", swap, right, j, k, u, v))


def check(d, length):
    alphabet = range(d)
    pairs = list(product(alphabet, repeat=2))
    x = {(i, j): unit(d, i, j) for i, j in pairs}
    y = {(i, j): unit(d, j, i) for i, j in pairs}
    if length == 1:
        verify_input(d, x)
        verify_input(d, y)
    m = {(i, j): matrix_sum(kron(x[i, a], y[a, j]) for a in alphabet) for i, j in pairs}
    omega = tuple(int(i == j) for i, j in pairs)
    words = list(product(alphabet, repeat=length))
    letters = list(product(words, repeat=2))
    c = {}
    for i, j in letters:
        a = m[i[0], j[0]]
        for i_t, j_t in zip(i[1:], j[1:]):
            a = multiply(m[i_t, j_t], a)
        c[i, j] = a
    left = {p: tuple(dot(omega, col) for col in transpose(c[p])) for p in letters}
    right = {p: tuple(dot(row, omega) for row in c[p]) for p in letters}
    channel = {p: int(p[0] == p[1]) for p in letters}
    for p in letters:
        require(sum(row[a] for a, row in enumerate(c[p])) == channel[p], ("V.1", p))
        require(dot(left[p], omega) == d * channel[p], ("V.2", p))
        for q in letters:
            joint = multiply(c[q], c[p])
            inserted = tuple(tuple(r * s for s in left[p]) for r in right[q])
            require(scale(d, joint) == inserted, ("V.3", p, q))
            fusion = tuple(dot(omega, col) for col in transpose(joint))
            split = tuple(dot(row, omega) for row in joint)
            require(fusion == tuple(channel[q] * x for x in left[p]), ("V.4 left", p, q))
            require(split == tuple(x * channel[p] for x in right[q]), ("V.4 right", p, q))

    for normalization in (Fraction(1, d * d), Fraction(1, d)):
        coefficients = []
        for swap in (False, True):
            for side in (left, right):
                def vector(i, j):
                    return side[j, i] if swap else side[i, j]

                # Both legs remain free. For real vectors dot is symmetric.
                kernel = {(j, k): normalization * sum(dot(vector(i, j), vector(i, k))
                                                       for i in words) / d
                          for j in words for k in words}
                value = kernel[words[0], words[0]]
                require(all(kernel[p] == value * channel[p] for p in letters),
                        (d, length, "free indices", swap))
                coefficients.append(value)
        expected = [normalization, d * d * normalization] * 2
        require(coefficients == expected, (d, length, coefficients, expected))
        print(f"d={d}  b={length}  lambda={normalization}  (aL,aR,bL,bR)="
              + "(" + ", ".join(map(str, coefficients)) + ")")


if __name__ == "__main__":
    for dim, block in product((2, 3), (1, 2)):
        check(dim, block)
