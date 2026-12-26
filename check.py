"""Small arithmetic checks for obstruction.md and kernel.md, with no dependencies."""

import math


def check_normal_ordering():
    # N_f kills both components of |psi>. Only Q N_f Q survives.
    # Q = (a_f + a_f^dagger)(a_h + a_h^dagger), with the overall scale suppressed.
    expectation = {}
    for coefficient, h_count in [(1.0, 0), (-0.25, 2)]:
        if h_count:
            expectation[h_count - 1] = coefficient * math.sqrt(h_count) + expectation.get(h_count - 1, 0)
        expectation[h_count + 1] = coefficient * math.sqrt(h_count + 1) + expectation.get(h_count + 1, 0)
    # Every resulting vector has exactly one f particle. The vacuum gives 1.
    raw = sum(component**2 for component in expectation.values()) / (1 + 1 / 16)
    after_subtraction = raw - 1
    prediction = (1 / 4 - math.sqrt(2) / 2) / (1 + 1 / 16)
    assert abs(after_subtraction - prediction) < 1e-14 and after_subtraction < 0
    print(f"empty-mode short-time coefficient after subtraction  {after_subtraction:.12f}")


def check_radial_limits():
    # m = beta = 1. Keep one angle and one initial momentum fixed.
    momentum, cosine, time = 0.4, 0.25, 1.3
    initial_energy = math.hypot(1, momentum)

    def switch_square(frequency):
        if frequency == 0:
            return time**2
        return (2 * math.sin(frequency * time / 2) / frequency) ** 2

    prediction = switch_square(initial_energy - cosine * momentum) / (4 * math.sqrt(math.pi))
    print("target for radial integrands with common factors removed", f"{prediction:.12f}")
    print("  radius   pair integral   energy integral / (2 radius)")
    for radius in [16, 64, 256, 1024, 4096]:
        energy = math.hypot(1, radius)
        values = {}
        for sign in [1, -1]:
            wave_number_squared = radius**2 + momentum**2 + sign * 2 * radius * momentum * cosine
            # Midpoint quadrature in v = omega^2 - K^2. The omitted Gaussian tails
            # |v| > 10 have negligible effect at the displayed precision.
            terms = []
            for index in range(2000):
                v = -10 + (index + 0.5) / 100
                frequency = math.sqrt(wave_number_squared + v)
                offset = energy + sign * initial_energy
                window = switch_square(offset - frequency) + switch_square(offset + frequency)
                terms.append(math.exp(-(v**2)) * window / (4 * math.pi * frequency))
            values[sign] = math.fsum(terms) / 100
        pair = radius**2 * values[1] / energy
        energy_density = radius / (2 * energy) * (
            (energy + initial_energy) * values[1] + (energy - initial_energy) * values[-1]
        )
        print(f"{radius:8}  {pair:.12f}   {energy_density:.12f}")
    assert abs(pair / prediction - 1) < 0.0001
    assert abs(energy_density / prediction - 1) < 0.0001


def check_bath_means():
    for energy, radius in [(1.5, 0.6), (0.6, 1.5), (2, 0), (0, 2)]:
        sign = 1 if energy > radius else -1
        for time, position in [(0.9, 2.4), (-1.1, 0.25)]:
            phase_p = (energy + radius) * (time - position) / 2
            phase_q = abs(energy - radius) * (time + position) / 2
            phase = energy * time - radius * position
            for u, v in [(1, 0), (0, 1)]:
                x1 = u * math.cos(phase_p) + v * math.sin(phase_p)
                x2 = u * math.sin(phase_p) - v * math.cos(phase_p)
                observed = x1 * math.cos(phase_q) - sign * x2 * math.sin(phase_q)
                expected = u * math.cos(phase) + v * math.sin(phase)
                assert abs(observed - expected) < 1e-14
    print("coherent means for timelike and spacelike modes passed")


if __name__ == "__main__":
    check_normal_ordering()
    check_radial_limits()
    check_bath_means()
