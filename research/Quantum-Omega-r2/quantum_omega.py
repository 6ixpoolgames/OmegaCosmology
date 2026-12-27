"""Finite quantum histories in note 20. Python 3 and NumPy.

All arrays keep zero rows. They are dense and scale exponentially with the
number of slots. Never use a numerical zero test as a proof of permanency.
"""
from itertools import product
from math import prod
import numpy as np


def adj(a):
    return a.conj().T


def _validate(rho, slots):
    d = len(rho)
    eye = np.eye(d)
    def close(a, b):
        if not np.allclose(a, b, atol=1e-10, rtol=1e-10):
            raise ValueError('Invalid state, propagator or projective partition')
    close(rho, adj(rho))
    close(np.trace(rho), 1)
    if np.linalg.eigvalsh(rho).min() < -1e-10:
        raise ValueError('State must be positive')
    for u, ps in slots:
        close(adj(u) @ u, eye)
        close(sum(ps), eye)
        for p in ps:
            close(adj(p), p)
            close(p @ p, p)


def matrix(rho, slots):
    """Slots contain (unitary since last slot, list of occupation projectors).

    Return the native history tuples and D[h,k] = trace(C_h rho C_k^*).
    No readout is inserted into the unmeasured evolution.
    """
    _validate(rho, slots)
    cs = {(): np.eye(len(rho))}
    for u, ps in slots:
        cs = {h+(x,): p @ u @ c for h, c in cs.items() for x, p in enumerate(ps)}
    ops = np.array(list(cs.values()))
    d = np.einsum('hij,kij->hk', ops @ rho, ops.conj())
    return list(cs), d


def grouped(d, labels):
    """Forget alternatives coherently. Taking the diagonal first is a measurement."""
    keys = list(dict.fromkeys(labels))
    incidence = np.array([[int(k == a) for a in labels] for k in keys])
    return keys, incidence @ d @ incidence.T


def controls(rho, slots):
    """Run the two arms directly. No class operators or history matrix as input.

    Return the character matrix and complex visibility. Ideal output port
    imbalances give the real and imaginary parts with a chosen phase convention.
    """
    _validate(rho, slots)
    sizes = tuple(len(ps) for _, ps in slots)
    keys = list(product(*(range(d) for d in sizes)))
    modes = [np.exp((2j*np.pi/q)*np.outer(np.arange(q), np.arange(q))) for q in sizes]
    f = np.ones((1, 1), complex)
    for mode in modes:
        f = np.kron(f, mode)
    ops = []
    for s in keys:
        op = np.eye(len(rho))
        for a, (u, ps), mode in zip(s, slots, modes):
            op = sum(z*p for z, p in zip(mode[a], ps)) @ u @ op
        ops.append(op)
    assert len(ops) == prod(sizes)
    ops = np.asarray(ops)
    return f, np.einsum('hij,kij->hk', ops @ rho, ops.conj())


def recover(f, vis):
    return adj(f) @ vis @ f / len(f)**2


def readout(d, labels):
    """Matrix after a label is copied and the record left out of reach."""
    return d * np.array([[a == b for b in labels] for a in labels])


def finest(histories, d, refinements=(), tol=1.e-11):
    """Finest undisturbed labels against the supplied finite list.

    Each refinement is (longer history tuples, their D, retained slot indices).
    Use the same autonomous program on each grid. Only a finite certificate
    unless an independent argument exhausts the allowed extensions.
    """
    nodes = {x:i for i,x in enumerate(histories)}
    roots = list(range(len(nodes)))
    def root(a):
        while roots[a] != a:
            roots[a] = roots[roots[a]]
            a = roots[a]
        return a
    for paths, a, keep in [(histories,d,tuple(range(len(histories[0])))), *refinements]:
        labels = [tuple(h[j] for j in keep) for h in paths]
        indices = [nodes[l] for l in labels]
        summed = np.zeros_like(d)
        np.add.at(summed,(np.array(indices)[:,None],np.array(indices)[None,:]),a)
        if not np.allclose(summed, d, atol=1e-9, rtol=1e-9):
            raise ValueError('This grid does not refine the input law')
        for i,j in np.argwhere(np.abs(a)>tol):
            left, right = root(indices[i]), root(indices[j])
            if left != right:
                roots[right] = left
    labels = [root(i) for i in range(len(nodes))]
    keys, b = grouped(d, labels)
    return [[x for x,r in zip(histories,labels) if r == k] for k in keys], b.diagonal().real


def bits(p):
    p = np.array(p, float)
    if p.min() < -1e-10 or abs(p.sum()-1)>1e-9:
        raise ValueError('Expected a probability vector')
    p = p[p>0]
    return -float(p @ np.log2(p))
