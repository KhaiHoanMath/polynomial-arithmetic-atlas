"""Read squarefree Frobenius cycle types as certificates of symmetric Galois group."""
from sympy import divisors, isprime


def compatible_block_size(parts, size):
    """Necessary per-cycle condition for preserving blocks of the given size."""
    degree = sum(parts)
    for index, length in sorted(enumerate(parts), key=lambda item: -item[1]):
        for orbit in divisors(length):
            remaining = size * orbit - length
            if remaining < 0 or size * orbit > degree:
                continue
            if not remaining:
                break
            mask = 1
            cutoff = (1 << (remaining + 1)) - 1
            for other_index, other in enumerate(parts):
                if other_index != index and other <= remaining and other % orbit == 0:
                    mask |= (mask << other) & cutoff
            if mask & (1 << remaining):
                break
        else:
            return False
    return True


class SymmetricCertificate:
    def __init__(self, degree):
        self.degree = degree
        self.factor_degrees = (1 << (degree + 1)) - 1
        self.block_sizes = set(divisors(degree)[1:-1])
        self.jordan = False
        self.odd = False

    def status(self):
        return self.factor_degrees, len(self.block_sizes), self.jordan, self.odd

    def update(self, parts):
        assert all(k > 0 for k in parts) and sum(parts) == self.degree
        mask = 1
        for k in parts:
            mask |= mask << k
        self.factor_degrees &= mask
        self.block_sizes = {b for b in self.block_sizes if compatible_block_size(parts, b)}
        if not self.jordan:
            self.jordan = any(isprime(r) and r <= self.degree-3 and
                              sum(k % r == 0 for k in parts) == 1 for r in parts)
        self.odd |= (self.degree-len(parts)) % 2 == 1

    def complete(self):
        return (self.factor_degrees.bit_count() == 2 and not self.block_sizes
                and self.jordan and self.odd)
