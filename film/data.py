"""Build numerical data for the zeta and explicit-formula animations.

Run with Python, NumPy and mpmath. All logarithms are natural. Coordinates in
the saved arrays use float64 (complex128 for z).
"""

from math import isqrt
from pathlib import Path

import mpmath as mp
import numpy as np


def critical_line():
    """Sample ζ(1/2+it), explicitly inserting every zero in the range."""
    with mp.workdps(30):
        roots = [mp.zetazero(k) for k in range(1, 81)]
        assert all(r.real == mp.mpf("0.5") for r in roots)
        zeros = np.array([float(r.imag) for r in roots])
        assert np.all(np.diff(zeros) > 0)
        t = np.union1d(np.linspace(0.0, 34.0, 1701), zeros[zeros <= 34])
        z = np.array([complex(mp.zeta(mp.mpc(0.5, h))) for h in t])

        # At the inserted samples use the high-precision roots before
        # rounding the imaginary parts to the precision of the plot.
        idx = np.searchsorted(t, zeros[zeros <= 34])
        assert np.max(abs(z[idx])) < 1.0e-13
        for j, r in zip(idx, roots):
            z[j] = complex(mp.zeta(r))
        assert np.max(abs(z[idx])) < 1.0e-26
        assert abs(z[0].real + 1.4603545088095868) < 1.0e-14
    return t, z, zeros


def prime_sums(x):
    """Compute the ramp sum directly, with a sieve for von Mangoldt weights."""
    limit = int(x.max())
    prime = np.ones(limit + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p * p :: p] = False
    S = np.zeros_like(x)
    for p in np.flatnonzero(prime):
        n = int(p)
        while n <= limit:
            S += np.log(p) * np.maximum(x / n - 1.0, 0.0)
            n *= int(p)
    G = S - x * np.log(x) + (1.0 + np.euler_gamma) * x
    return S, G


def partial_sums(x, zeros):
    """Row k includes the constant and exactly k conjugate pairs.

    The small correction from trivial zeros is omitted. Since
    -ρ(ρ-1) = 1/4 + t² for ρ = 1/2 + it, the real pair contributes
    2 sqrt(x) cos(t log x)/(1/4+t²).
    """
    h = zeros[:, None]
    terms = 2.0 * np.sqrt(x) * np.cos(h * np.log(x)) / (0.25 + h * h)
    return np.log(2.0 * np.pi) + np.vstack((np.zeros_like(x), terms.cumsum(axis=0)))


def main():
    t, z, zeros = critical_line()
    x = np.geomspace(12.0, 320.0, 2000)
    S, G = prime_sums(x)
    waves = partial_sums(x, zeros)
    # Check the sieve against the original definition of Λ at x = 12.
    exact12 = sum(
        np.log(p) * (12.0 / n - 1.0)
        for n, p in [(2, 2), (3, 3), (4, 2), (5, 5), (7, 7), (8, 2), (9, 3), (11, 11)]
    )
    assert abs(S[0] - exact12) < 1.0e-13
    # Independently evaluate the first three conjugate pairs.
    rho = 0.5 + 1j * zeros[:3, None]
    sample = np.log(2 * np.pi) - 2.0 * np.sum((x**rho / (rho * (rho - 1))).real, axis=0)
    assert np.allclose(waves[3], sample, rtol=0.0, atol=1.0e-13)
    print(
        "Critical line samples",
        len(t),
        "zeros",
        zeros[:5],
        "Re range",
        (z.real.min(), z.real.max()),
        "Im range",
        (z.imag.min(), z.imag.max()),
    )
    print(
        "S endpoints",
        S[[0, -1]],
        "G range",
        (G.min(), G.max()),
        "all waves range",
        (waves.min(), waves.max()),
    )
    for k in (0, 1, 3, 5, 10, 20, 40, 80):
        print(
            "pairs",
            k,
            "RMS discrepancy",
            np.mean((waves[k] - G) ** 2) ** 0.5,
            "max discrepancy",
            np.max(abs(waves[k] - G)),
        )
    np.savez_compressed(
        Path(__file__).with_suffix(".npz"),
        t=t,
        z=z,
        zeros=zeros,
        x=x,
        S=S,
        G=G,
        waves=waves,
    )


if __name__ == "__main__":
    main()
