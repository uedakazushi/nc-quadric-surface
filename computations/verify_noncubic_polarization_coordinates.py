#!/usr/bin/env python3
"""Exact relation-coordinate recovery on the specified noncubic torus slice.

Run: python3 computations/verify_noncubic_polarization_coordinates.py
Dependencies: Python 3 and SymPy. No numerical specialization is used.

This checks all 81 degree-two products in the fixed nine-generator frame,
normalizes the same 25 PBW pivot columns, recovers the torus parameter, and
checks the right Zhang transformation of the 56 relation columns. It is
not a certificate for arbitrary-frame recognition or all-degree AS theory.
"""
import sympy as sp
import verify_noncubic_antiserre_pivots as chart

alpha, gamma = sp.symbols("alpha gamma")
q = sp.symbols("q", nonzero=True)
names = list(chart.gens)
weights = dict(zip(names, (2, 0, -2, 1, -1, 1, -1, 0, 0)))
indices = {pair: 9 * names.index(pair[0]) + names.index(pair[1])
           for pair in ((x, y) for x in names for y in names)}
pivot_indices = [indices[p] for p in chart.pivots]
nonpivots = [i for i in range(81) if i not in pivot_indices]
substitution = {
    chart.a: 0, chart.b: 1, chart.c: 0,
    chart.aa: alpha, chart.bb: 1, chart.cc: gamma,
}
original = sp.Matrix.hstack(*(
    chart.coordinates(chart.star(x, y)).subs(substitution)
    for x in names for y in names
))
factors = [q**weights[x] for x in names for _ in names]
twisted = original * sp.diag(*factors)
pivot = twisted[:, pivot_indices]
assert sp.simplify(pivot.det()/q**8) in (sp.Integer(1), sp.Integer(-1))
normalized = (pivot.inv() * twisted).applyfunc(sp.simplify)
assert normalized[:, pivot_indices] == sp.eye(25)

# Relation columns have coefficient +1 at their nonpivot word.
relations = sp.zeros(81, 56)
for j, column in enumerate(nonpivots):
    relations[column, j] = 1
    for i, pivot_index in enumerate(pivot_indices):
        relations[pivot_index, j] = -normalized[i, column]
assert twisted * relations == sp.zeros(25, 56)

def relation_coefficient(nonpivot_pair, pivot_pair):
    return relations[indices[pivot_pair],
                     nonpivots.index(indices[nonpivot_pair])]

lam = relation_coefficient(("p0", "x1"), ("x0", "p1"))
xi = relation_coefficient(("q0", "q0"), ("x0", "x0"))
eta = relation_coefficient(("q0", "q0"), ("x0", "x2"))
mu = relation_coefficient(("x1", "p0"), ("x0", "p1"))
assert mu == -1/q**2
assert sp.simplify(-lam/mu - q) == 0
assert sp.simplify(lam+mu - (q-1)/q**2) == 0
assert lam == 1/q
assert sp.simplify(xi/lam - alpha) == 0
assert sp.simplify(eta/lam - gamma) == 0
assert relation_coefficient(("q0", "q0"), ("x0", "x1")) == lam
assert sp.simplify(lam**2 - 4*xi*eta - (1-4*alpha*gamma)/q**2) == 0

# Check the full normalized relation matrix against the right twist map.
canonical = relations.subs(q, 1)
zhang = sp.diag(*(1/t for t in factors)) * canonical
for j, column in enumerate(nonpivots):
    zhang[:, j] *= factors[column]
assert (zhang-relations).applyfunc(sp.simplify) == sp.zeros(81, 56)

# The two defining incidence equations are exactly the automorphism
# equations; multiplying the second by the unit -q^2 changes its form.
automorphism_equations = ((q*q-1)*alpha, (q**-2-1)*gamma)
assert sp.simplify(-q*q*automorphism_equations[1] - (q*q-1)*gamma) == 0
assert sp.simplify(lam-1+(q-1)/q) == 0

# Nilpotent test: all identities are taken modulo epsilon^2.
eps = sp.symbols("epsilon")
example = {alpha: eps, gamma: 0, q: 1+eps}
for equation in automorphism_equations:
    assert sp.series(equation.subs(example), eps, 0, 2).removeO() == 0
assert sp.series(lam.subs(example), eps, 0, 2).removeO() == 1-eps

# The four lines are permuted at the coincident pair. Compare both orders
# of multiplication in the PBW basis, also for the two negative weights.
for line in ("p0", "p1", "q0", "q1"):
    forward = twisted[:, indices[(line, "x1")]]
    backward = twisted[:, indices[("x1", line)]]
    basis_vector = -backward
    assert list(basis_vector).count(1) == 1 and basis_vector.dot(basis_vector) == 1
    weight = weights[line]
    assert forward + backward == (q**weight - 1) * basis_vector
    coeff = sp.cancel((q**weight - 1) / (q - 1))
    assert coeff in (1, -1/q)
assert sp.factor(q + 1/q - 2) == (q - 1)**2 / q
assert sp.series((q + 1/q - 2).subs(q, 1+eps), eps, 0, 2).removeO() == 0
print("PASS: four unordered lines cut out (q-1); trace cuts out its square.")

print("PASS: all 81 products and 25 pivot columns normalized symbolically.")
print("PASS: all 56 relation columns equal the right Zhang transformation.")
print("PASS: lambda=q^-1, alpha=xi/lambda, gamma=eta/lambda.")
print("PASS: q=-lambda/mu and diagonal-frame equation lambda+mu=0.")
print("PASS: localized canonical equation lambda-1=0 and nilpotent test.")
print("Scope: specified noncubic frame and torus slice only.")
