"""Propagate two jumps directly, keeping every pair of emitter labels."""
from math import sqrt
from itertools import combinations

import numpy as np


def experiment(n, rotate):
    basis = np.ones((1, 1))
    while len(basis) < n:
        basis = np.kron(basis, [[1, 1], [1, -1]])
    basis = basis / sqrt(n)
    i, j = np.array(list(combinations(range(n), 2))).T
    for port, a in enumerate(basis):
        second = basis.astype(complex)
        if rotate:
            rows = [port, port ^ 1]
            second[rows] = np.array([[1, 1j], [1j, 1]]) @ second[rows] / sqrt(2)
        assert np.allclose(second @ second.conj().T, np.eye(n))
        assert np.allclose(abs(second), 1 / sqrt(n))
        total = score = 0.0
        for b in second:
            pair = (a[i]*b[j] + a[j]*b[i]) / sqrt(n-1)
            total += np.vdot(pair, pair).real
            z = b/a
            z *= (1j if abs(z.mean()) < 1e-12 else np.exp(-1j*np.angle(z.mean())))
            phases = np.sign(a)*np.exp(-0.5j*np.angle(z))
            term = abs(sum(pair*phases[i]*phases[j]))**2 / len(i)
            bound = (n-2+n*abs(z.mean()))**2 / (2*n*(n-1)**2)
            assert abs(term-bound) < 1e-12
            score += term
        expected = n/(2*(n-1)) + rotate*(n-2)*(sqrt(2)-1)/(n-1)**2
        assert abs(total-1) < 1e-12 and abs(score-expected) < 1e-12
    return score


for size in (8, 16, 32):
    print(f"{size} fixed {experiment(size, False):.10f} mixed {experiment(size, True):.10f}")
