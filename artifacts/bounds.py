from fractions import Fraction as F
from itertools import product


def check_rounding():
    for k in (4, 8, 16):
        for score, outcome, inside, sign in product(range(k + 1), (0, 1), (0, 1), (-1, 1)):
            num = 2 * k + sign * inside * (score - k * outcome)
            signed_mean = F(sum(1 if seed < num else -1 for seed in range(4 * k)), 4 * k)
            assert signed_mean == sign * inside * (F(score, k) - outcome) / 2


def check_masked_regret():
    # Exhaust all binary classifiers on two points and three forecast values.
    k = 2
    weights = (F(1, 4), F(3, 4))
    eta = (F(1, 4), F(3, 4))
    means = [[(F(j, k) - e) / 2 for j in range(k + 1)] for e in eta]
    checked = 0
    for f in product((-1, 1), repeat=2 * (k + 1)):
        regrets = [[abs(m) - f[i * (k + 1) + j] * m for j, m in enumerate(row)]
                   for i, row in enumerate(means)]
        total = sum(mu * sum(row) for mu, row in zip(weights, regrets))
        for p in product(range(k + 1), repeat=2):
            for mask in product((False, True), repeat=2):
                loss = sum(weights[i] * regrets[i][p[i]] for i in range(2) if mask[i])
                assert 0 <= loss <= total
                checked += 1
    return checked


def check_potential():
    k = 4
    u = F(1, k)
    mu = (F(1, 4), F(3, 4))
    accepted = 0
    for state in product(range(k + 1), repeat=4):
        p = [v * u for v in state[:2]]
        eta = [v * u for v in state[2:]]
        for direction in product((-1, 0, 1), repeat=2):
            corr = sum(w * (v - e) * g / 2 for w, v, e, g in zip(mu, p, eta, direction))
            if corr < u / 2:
                continue
            new = [min(1, max(0, v - u * g)) for v, g in zip(p, direction)]
            decrease = sum(w * ((v - e)**2 - (vnew - e)**2)
                           for w, v, vnew, e in zip(mu, p, new, eta))
            assert decrease >= 4 * u * corr - u**2 >= u**2
            accepted += 1
    assert accepted > 0
    return accepted


def check_constants():
    for a, l, g, d in product((1, 2, 3, 9), repeat=4):
        k = 1 << (4 * a**2 * l * g - 1).bit_length()
        q = 2 * l * (1 + k*k // 4)
        qprime = 1 << (q - 1).bit_length()
        v = 512 * d * q * k*k
        assert 4 * a**2 * l * g <= k < 8 * a**2 * l * g
        assert q <= 34 * a**4 * l**3 * g**2
        bad = F(1, 4*d) + qprime * F(1, 4*d*qprime) + 2*q * F(64*k*k, v)
        assert bad == F(3, 4*d)
    assert 1 + F(1, 8) + F(1, 16) + F(1, 8) < F(3, 2)
    assert 2 - F(1, 4) - F(1, 8) > F(3, 2)
    assert (F(127, 128) * F(1, 16) - F(1, 128)) / 2 == F(111, 4096)
    assert F(111, 4096) > F(1, 64) > F(1, 128)


check_rounding()
regret_cases = check_masked_regret()
updates = check_potential()
check_constants()
print(f"{regret_cases} masked regret inequalities; {updates} accepted updates")
print("Exact mask, progress, confidence and PRF margins passed")
