"""Exact algebra checks for the ruling morphism on good moduli spaces.

Run: python3 computations/verify_global_h2_ruling_discriminant.py
Requires Python 3 and SymPy. These checks support the polynomial and
local-fiber calculations; they do not prove the stack recognition or
the invariant-ring theorem used by the manuscript.
"""
from itertools import product

import sympy as s


def main():
    a, b, d, x, y = s.symbols("a b d x y")
    relation = s.groebner([x*y-a*d], x, y, a, b, d)
    e, v = (x+y)**2, x*x-y*y
    assert relation.reduce(s.expand(v*v-e*(e-4*a*d)))[1] == 0
    print("PASS: exact second-Veronese double-cover identity")

    # Check the entire graded identity by rational Hilbert series, rather
    # than comparing finitely many coefficients only.
    t = s.symbols("t")
    old = (1-t**6)/((1-t**2)**2*(1-t**3)**2*(1-t**4))
    even_old = s.factor((old + old.subs(t, -t))/2)
    new_at_t_squared = (1-t**12)/(
        (1-t**2)**2*(1-t**4)*(1-t**6)**2)
    assert s.cancel(even_old-new_at_t_squared) == 0
    print("PASS: rational Hilbert series of the second-Veronese ring")

    # The d=1 chart is a simultaneous-sign quotient. Kill the invariant
    # maximal ideal downstairs and take its even part upstairs.
    alpha, beta, eta, nu = s.symbols("alpha beta eta nu")
    variables = (alpha, beta, eta, nu)
    ideal = s.groebner([
        alpha**2, alpha*beta, alpha*eta,
        beta**2, beta*eta, eta**2,
        nu**2-eta*(eta-4*alpha),
    ], *variables)
    leading = [p.LM(order=ideal.order).exponents for p in ideal.polys]
    # Each squared variable is in the leading ideal, so exponents 0 or 1
    # exhaust the standard monomials. This is a complete basis check.
    assert all(any(lm == tuple(2 if i == j else 0 for i in range(4))
                   for lm in leading) for j in range(4))
    standard = [powers for powers in product(range(2), repeat=4)
                if not any(all(p >= q for p, q in zip(powers, lm))
                           for lm in leading)]
    even = [p for p in standard if sum(p) % 2 == 0]
    assert set(even) == {(0, 0, 0, 0), (1, 0, 0, 1),
                         (0, 1, 0, 1), (0, 0, 1, 1)}
    nilpotents = (alpha*nu, beta*nu, eta*nu)
    assert all(ideal.reduce(p*q)[1] == 0
               for p in nilpotents for q in nilpotents)
    print("PASS: length-four fiber with three-dimensional square-zero radical")

    e, v, u = s.symbols("e v u")
    transformed = s.expand((v*v-e*(e-4*a*d)).subs(e, u+2*a*d))
    assert transformed == v*v-u*u+4*a*a*d*d
    xx, yy = (u-v)/(2*d), (u+v)/(2*d)
    assert s.factor(4*d*d*(xx*yy-a*a)+transformed) == 0
    print("PASS: transverse A1 equation on the nonzero-chi boundary")

    delta = (d+4*a*(b-2*a))**2-4*(b-2*a)*e
    assert delta.subs({e: 0, a: 0}) == d*d
    assert s.factor(delta.subs({e: 0, d: 0})
                    - 16*a*a*(b-2*a)**2) == 0
    xx, yy = (u-v)/(2*a), (u+v)/(2*a)
    assert s.factor(4*a*a*(xx*yy-d*d)+transformed) == 0
    print("PASS: disjoint central intersection curves and cubic transverse A1")

    assert delta.subs({a: 1, b: 2, d: 1, e: 0}) == 1
    assert delta.subs({a: 1, b: 2, d: 1, e: 4}) == 1
    print("PASS: both branch components meet the central H2 chart")


if __name__ == "__main__":
    main()
