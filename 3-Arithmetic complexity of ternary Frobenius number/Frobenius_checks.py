#!/usr/bin/env python3
"""Finite checks for The arithmetic complexity of three-generator Frobenius numbers.

Run python3 Frobenius_checks.py with Python 3.9+ (standard library).
All comparisons use exact arithmetic. These tests enumerate small Farey tables,
not the large packed-integer construction in Section 4. The tests neither prove
the complexity estimates nor assess the priority of the results.
"""
from bisect import bisect_right
from fractions import Fraction
from heapq import heappop, heappush
from itertools import combinations
from math import factorial, gcd, prod
from random import Random


def make_table(K):
    fractions = sorted({Fraction(a, b) for b in range(1, K + 1)
                        for a in range(b + 1)})
    table = []
    for i in range(K * K):
        j = bisect_right(fractions, Fraction(i, K * K))
        u, v = fractions[j - 1].as_integer_ratio()
        w, h = fractions[j].as_integer_ratio()
        assert v * w - u * h == 1 and v + h > K
        table.append((u, v, w, h))
    return table


def check_crt(K, table):
    base = K + 1
    D = factorial(K * K) * base**4
    result, product = 0, 1
    for i, (u, v, w, h) in enumerate(table):
        value = ((u * base + v) * base + w) * base + h
        m = 1 + (i + 1) * D
        result += product * ((value - result) * pow(product, -1, m) % m)
        product *= m
    for i, row in enumerate(table):
        value = result % (1 + (i + 1) * D)
        for digit in reversed(row):
            value, r = divmod(value, base)
            assert r == digit
        assert value == 0


def neighbours(K, table, R, S):
    H = R + S
    u, v, w, h = table[K * K * R // H]
    if h * R >= w * H:
        j = (K + v) // h
        u, v, w, h = w, h, j * w - u, j * h - v
    assert u * H <= v * R and h * R < w * H
    assert v * w - u * h == 1 and v + h > K
    return u, v, w, h


def coefficient(K, table, a, b):
    """Track the coefficient of b in one Euclidean computation."""
    R, S, X, Y = b % a, a, 1, 0
    while R:
        H = R + S
        u, v, w, h = neighbours(K, table, R, S)
        R, S = v * R - u * H, w * H - h * R
        X, Y = (v - u) * X - u * Y, (w - h) * X + w * Y
        if R == 0:
            break
        if R >= S:
            q = R // S
            R, X = R - q * S, X - q * Y
        else:
            q = (S - 1) // R
            S, Y = S - q * R, Y - q * X
        assert (R + S) * K <= 2 * H
    assert S == 1 and (b * Y - 1) % a == 0
    return Y


def frobenius(K, table, a, b, c):
    """Compute f for positive coefficients. The usual g is f-a-b-c."""
    scale = gcd(a, b)
    a, b = a // scale, b // scale
    if a == 1:
        return scale * (b + c)
    ell = coefficient(K, table, a, b) * c % a

    def finish(A, B, C, D):
        assert A > C >= 0 and D > B >= 0 and A * D - B * C == a
        assert b * A > c * B and b * C <= c * D
        assert (b * A - c * B) % a == (b * C - c * D) % a == 0
        return scale * (b * A + c * D - min(b * C, c * B))

    if b * ell <= c:
        return finish(a, 0, ell, 1)
    R, S, P, Q = ell, a - ell, 1, 1
    replay = False
    while True:
        H = R + S
        if not replay:
            u, v, w, h = neighbours(K, table, R, S)
            U, V = v * R - u * H, w * H - h * R
            W, Z = (v - u) * P + u * Q, (h - w) * P + w * Q
            assert H == h * U + v * V
            if b * U <= c * W:
                replay = True
            else:
                R, S, P, Q = U, V, W, Z
        if R >= S:
            delta = b * S + c * Q
            q = min(R // S, (b * R - c * P + delta - 1) // delta)
            R, P = R - q * S, P + q * Q
            if b * R <= c * P:
                return finish(R + S, P - Q, R, P)
        else:
            q = (S - 1) // R
            S, Q = S - q * R, Q + q * P
        assert R * Q + S * P == a
        assert replay or (R + S) * K <= 2 * H


def shortest_path(a, b, c):
    distances = [float("inf")] * a
    distances[0] = 0
    queue = [(0, 0)]
    while queue:
        value, i = heappop(queue)
        if value != distances[i]:
            continue
        for coin in (b, c):
            j = (i + coin) % a
            if distances[j] > value + coin:
                distances[j] = value + coin
                heappush(queue, (distances[j], j))
    return max(distances) + b + c


def check_batches():
    tables = {K: make_table(K) for K in (3, 5, 8, 16, 31)}
    for K in (3, 5, 8):
        check_crt(K, tables[K])
    count = 0
    for a, b, c in combinations(range(1, 101), 3):
        if gcd(a, b, c) != 1:
            continue
        expected = shortest_path(a, b, c)
        for K, table in tables.items():
            actual = frobenius(K, table, a, b, c)
            assert actual == expected, (a, b, c, K, actual, expected)
        count += 1
    assert count == 135739
    print(f'Triples: {count:,}. Farey batches versus shortest paths: {count * len(tables):,}.')
    print('Elementary CRT encoding and recovery at orders 3, 5, 8: passed.')


def require(condition, data):
    if not condition:
        raise ArithmeticError(data)


def positive_frobenius(a, b, c):
    infinity = (a + 1) * c
    dist = [infinity] * a
    dist[0] = 0
    queue = [(0, 0)]
    while queue:
        value, k = heappop(queue)
        if value != dist[k]:
            continue
        for step in (b, c):
            r = (k + step) % a
            candidate = value + step
            if candidate < dist[r]:
                dist[r] = candidate
                heappush(queue, (candidate, r))
    require(max(dist) < infinity, (a, b, c))
    return max(dist) + b + c


def check_main_term():
    count = 0
    for T in range(5, 101):
        for x in range(1, T - 1):
            b, c = T + x, 2 * T - 1
            f = positive_frobenius(T, b, c)
            for m in range(2, min(13, T)):
                for q in range(1, m):
                    delta = q * T - m * x
                    if gcd(q, m) != 1 or delta < 2 * m:
                        continue
                    error = 2 * b * m + c * delta + b + c
                    require(0 <= delta * f - b * T <= delta * error,
                            (T, x, q, m, delta, f))
                    count += 1
    return count


def check_interpolation():
    count = 0
    for h in range(1, 20):
        nodes = [1] + [16 * k * k for k in range(1, h + 1)]
        coeff = [prod(Fraction(b, b - a) for b in nodes if a != b)
                 for a in nodes]
        require(sum(map(abs, coeff)) < 3, h)
        for k in range(1, h + 1):
            exact = Fraction(2 * factorial(h)**2,
                             (16 * k * k - 1) * factorial(h - k) * factorial(h + k))
            require(abs(coeff[k]) == exact, (h, k))
        for u in (1, 101, 1000 * h * h, 10**15):
            remainder = Fraction(1, u) * prod(Fraction(t, u + t) for t in nodes)
            error = Fraction(1, u) - sum(c / (u + t) for c, t in zip(coeff, nodes))
            require(error == remainder, (h, u))
            count += 1
    return count


def check_products():
    values = sorted({Fraction(a, b) for a in range(-18, 19) for b in range(1, 13)})
    for a in values:
        for b in values:
            z, w = a % 1, b % 1
            require(z * w == (a * w + b * z - a * b) % 1, (a, b))
    return len(values)**2


def check_triangular():
    """Check the congruence reduction with exact rational arithmetic."""
    rng = Random(1729)
    for case in range(500):
        t = rng.randint(1, 7)
        q = [rng.randint(1, 7) for i in range(t)]
        M = prod(q)
        x0 = rng.randint(-50, 50)
        x = x0 + rng.randint(-200, 200) * M
        rows = [[[rng.randint(-6, 6) for k in range(4)] for j in range(i)]
                for i in range(t)]

        def evaluate(y):
            return [[Fraction(sum(a * y**k for k, a in enumerate(terms)), q[i])
                     for terms in row] for i, row in enumerate(rows)]

        A, C = evaluate(x), evaluate(x0)
        f = [Fraction(rng.randint(-100, 100), rng.randint(1, 30)) for i in range(t)]
        z, p, v = [], [], []
        for i in range(t):
            z.append((f[i] + sum(A[i][j] * z[j] for j in range(i))) % 1)
            p.append(f[i] + sum(A[i][j] * p[j] for j in range(i)))
            g = f[i] + sum((A[i][j] - C[i][j]) * p[j] for j in range(i))
            v.append((g + sum(C[i][j] * v[j] for j in range(i))) % 1)
        require(z == v, (case, M, x0, x, z, v))
    return 500



def check_powers():
    """Test upward and downward passes, including a padded test at depth two."""
    count = 0
    for leaves in ([2, 3], [2, 3, 1, 1]):
        M, m = prod(leaves), max(leaves)
        rows = [list(leaves)]
        while len(rows[-1]) > 1:
            row = rows[-1]
            rows.append([a*b for a, b in zip(row[::2], row[1::2])])
        rows.reverse()
        depth = len(rows) - 1
        for Z in (2, 7, 13):
            U = [(2*Z + 2)**(M+2)]
            for j in range(depth):
                E = m**(2**(depth-j))
                U.append((2*U[-1])**(E+2))
            val = [U[-1]**a for a in leaves]
            fixed = [None] * (depth+1)
            for j in range(depth, 0, -1):
                fixed[j] = [v % (U[j]-U[0]) for v in val]
                assert fixed[j] == [U[0]**e for e in rows[j]]
                nxt = []
                for a, b in zip(val[::2], val[1::2]):
                    x = a % (U[j]-U[j-1])
                    nxt.append(b % (U[j]-x))
                val = nxt
                assert val == [U[j-1]**e for e in rows[j-1]]
            carry = [Z]
            for j in range(1, depth+1):
                carry = [fixed[j][2*i+(1-b)] % (U[0]-z)
                         for i, z in enumerate(carry) for b in (0, 1)]
                assert carry == [Z**(M//e) for e in rows[j]]
            count += 1
    return count


def square_sum(j, x, y):
    return sum(b * x**a * y**(a*b) for a in range(j) for b in range(j))


def check_points():
    """Build F_j by adding a row and column and read it at different points."""
    count = 0
    m = 3
    for pairs in ([(2, 3), (3, 2)], [(3, 4), (5, 6)], [(5, 7), (7, 5)]):
        top = max(map(max, pairs))
        b2 = (2*top)**(10*(m+1)**2)
        b1 = (2*b2)**(10*(m+1)**2)
        value = 0
        for j, (x, y) in enumerate(pairs, 1):
            r = b2**j
            row = j*((b1*r)**j-1)//(b1*r-1)
            col = b1**j*((j*r**(j+2)-(j+1)*r**(j+1)+r)//(r-1)**2)
            value += row+col
            assert value == square_sum(j+1, b1, b2)
            assert value % (b1-x) % (b2-y) == square_sum(j+1, x, y)
            count += 1
    return count


def check_filter():
    """Test the signed integer coefficient filter in one variable y, M=6.

    H(y) = sum_i c[i] y**i.  Compare a packed root-of-unity filter for
    M**deg(H) H(L/M) with a direct sum over 0 <= y < M.  This uses no
    full Farey search box. The base is chosen for these small polynomials.
    """
    M, phi, base = 6, 2, 2**40
    cases = [(0, 1), (1, 1, 1), (12, -6, 1), (1, 0, 0, 1)]
    for coeff in cases:
        degree = len(coeff)-1
        # deg_W(I) <= 7, deg_W(L) <= 16, deg_Z(L) <= 4.
        L0 = M*((7+16*degree)//M+1)
        q = 2*L0+1
        W, Z = base, base**q
        filt, mix, lam = 1, 0, 1
        for p in (2, 3):
            e = M//p
            filt *= p - sum(W**(a*e) for a in range(p))
            mix += lam*e*square_sum(p, Z**e, W**(M-e))
            lam *= p
        packed = filt*sum(c*mix**i*M**(degree-i) for i, c in enumerate(coeff))
        for v in (W, Z):
            packed *= sum(v**j for j in range(0, L0+1, M))
        div = base**(L0*(1+q))
        actual = ((packed+div//2)//div) % base
        direct = phi*M**(degree-1)*sum(c*y**i for y in range(M)
                                      for i, c in enumerate(coeff))
        assert actual == direct, (coeff, actual, direct)
    return len(cases)


def check_examples():
    assert shortest_path(2179, 2575, 4357) == 886654
    for t, expected in [(10, (2410605, 914451)), (20, (153684805, 27376859)),
                        (40, (9831078405, 847491319))]:
        T = 1 + 2 * t**3
        for bit in (0, 1):
            x = 1 + t**3 + bit * (t + t**2)
            f = shortest_path(T, T + x, 2 * T - 1)
            assert f == expected[bit], (t, bit, f)
    return 7


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled. Run without -O.")
    check_batches()
    for name, test, wanted in [
        ("Main-term estimate", check_main_term, 102717),
        ("Interpolation identity", check_interpolation, 76),
        ("Product identity", check_products, 74529),
        ("Triangular congruence reduction", check_triangular, 500),
        ("Complementary powers", check_powers, 6),
        ("Evaluation at different points", check_points, 6),
        ("Packed coefficient filter", check_filter, 4),
        ("Examples in Section 12", check_examples, 7),
    ]:
        count = test()
        assert count == wanted, (name, count, wanted)
        print(f"{name}: {count:,} checks passed.")
