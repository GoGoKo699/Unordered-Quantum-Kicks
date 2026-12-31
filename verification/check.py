"""Enumerate words and check the count-conditioned contraction."""
from itertools import product
from collections import defaultdict
import numpy as np

X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
H = (X+Z)/np.sqrt(2)


def averages(a, b, length):
    groups = defaultdict(list)
    for word in product([0, 1], repeat=length):
        w = np.eye(2)
        for t in word:
            w = (a, b)[t] @ w
        groups[sum(word)].append(np.kron(w.conj(), w))
    for group in groups.values():
        yield len(group)/2**length, np.mean(group, axis=0), group[0].conj().T


def moments(a, b):
    s = sum(p * u.conj().T @ u for p, u, _ in averages(a, b, 5))
    return np.linalg.eigvalsh(s)


assert np.allclose(moments(X, Z), 1, rtol=0, atol=1e-12)
assert np.allclose(moments(H, Z), [.1, .1, 1, 1], rtol=0, atol=1e-12)
print("Five-kick mean square spectra: (1,1,1,1) and (0.1,0.1,1,1).")
Y = 1j*X@Z
twirl = (np.eye(4)+np.kron(Y.conj(), Y))/2
for length in range(1, 13):
    error = 0
    for p, channel, correction in averages(H, Z, length):
        delta = correction @ channel - twirl
        assert np.linalg.norm(delta @ twirl) < 1e-12
        error += p*np.linalg.norm(delta)**2
    assert error <= 2*(.1**(length//5))+1e-12
print("Protected operators and block estimates verified through twelve kicks.")
