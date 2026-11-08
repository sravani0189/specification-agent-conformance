from sympy.physics.hep.gamma_matrices import (
    GammaMatrix as G,
    LorentzIndex,
    kahane_simplify,
)
from sympy.tensor.tensor import tensor_indices

mu, rho, sigma = tensor_indices(
    "mu, rho, sigma", LorentzIndex
)

expected = 4 * G(rho) * G(sigma)

cases = [
    ("contracted_first", G(mu)*G(-mu)*G(rho)*G(sigma)),
    ("contracted_last", G(rho)*G(sigma)*G(mu)*G(-mu)),
]

failures = 0

for name, expression in cases:
    try:
        actual = kahane_simplify(expression)
        passed = actual.equals(expected)

        print(f"{name}:")
        print("  Actual:", actual)
        print("  Expected:", expected)
        print("  PASS:", passed)

        if passed is not True:
            failures += 1

    except Exception as exc:
        print(f"{name}: ERROR={type(exc).__name__}: {exc}")
        failures += 1

print("FAILED CASES:", failures)

if failures:
    raise SystemExit(1)

print("ALL TESTS PASSED")
