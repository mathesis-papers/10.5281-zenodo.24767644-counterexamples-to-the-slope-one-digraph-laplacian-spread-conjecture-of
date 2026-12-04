"""Exact quadratic-vector certificates for the Figure 3 digraph."""

from fractions import Fraction


def certificate(vector, arcs):
    if (len(set(arcs)) != len(arcs)
            or any(i == j or not (0 <= i < len(vector) and 0 <= j < len(vector))
                   for i, j in arcs)):
        raise ValueError('not a loopless unweighted digraph')
    return (sum(vector), sum(value**2 for value in vector),
            sum(vector[i] * (vector[i] - vector[j]) for i, j in arcs))


def require_equal(actual, expected):
    if actual != expected:
        raise ValueError(f'{actual!r} != {expected!r}')


def main():
    rows = ('00100', '10111', '11011', '00000', '00000')
    arcs = [(i, j) for i, row in enumerate(rows) for j, digit in enumerate(row)
            if digit == '1']
    witnesses = ((2, 26, -26, -1, -1), (0, 0, 0, 1, -1))
    base = ((0, 1358, 6816), (0, 2, 0))
    require_equal(tuple(certificate(vector, arcs) for vector in witnesses), base)
    quotient_difference = Fraction(6816, 1358)
    require_equal(quotient_difference - 5, Fraction(13, 679))
    for cluster_size in range(1, 9):
        size = cluster_size
        lifted_arcs = [(i*size+u, j*size+v) for i, j in arcs
                       for u in range(size) for v in range(size)]
        for padding in range(5):
            expected = tuple((0, size * norm2, size**2 * energy)
                             for _, norm2, energy in base)
            lifted = [tuple(value for value in vector for _ in range(size))
                      + (0,)*padding for vector in witnesses]
            require_equal(tuple(certificate(vector, lifted_arcs) for vector in lifted), expected)
            (_, nx, ex), (_, ny, ey) = expected
            require_equal(Fraction(ex, nx) - Fraction(ey, ny), size * quotient_difference)
            hub = 5 * size + padding
            hub_arcs = [(old, hub) for old in range(hub)] + [(hub, old) for old in range(hub)]
            hub_certs = tuple(certificate(vector + (0,), lifted_arcs + hub_arcs)
                              for vector in lifted)
            require_equal(hub_certs, ((0, nx, ex + nx), (0, ny, ey + ny)))
            (_, _, joined_high), (_, _, joined_low) = hub_certs
            require_equal(Fraction(joined_high, nx) - Fraction(joined_low, ny),
                          size * quotient_difference)
    print('Base certificates (sum, squared norm, energy): (0, 1358, 6816), (0, 2, 0).')
    print('Base quotient difference: 3408/679; excess over five: 13/679.')
    print('Lifting and zero-padding identities: m=1,...,8 and r=0,...,4 (40 cases).')
    print('Bidirected new vertex: both quotients increase by one in all 40 cases.')


if __name__ == '__main__':
    main()
