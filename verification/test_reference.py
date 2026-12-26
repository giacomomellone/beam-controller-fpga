import random

from reference import SCALE, SIZE, centroid, fixed


def test_bounds():
    rng = random.Random(15)
    assert fixed(bytes(SIZE)) is centroid(bytes(SIZE)) is None
    for data in [bytes([255]) * SIZE, *(rng.randbytes(SIZE) for _ in range(24))]:
        assert 0 <= centroid(data) - fixed(data) / SCALE < 1 / SCALE
