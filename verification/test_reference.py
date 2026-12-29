import random

from reference import SCALE, SIZE, WIDTH, centroid, fixed


def test_bounds():
    rng = random.Random(15)
    assert fixed(bytes(SIZE)) is centroid(bytes(SIZE)) is None
    for data in [bytes([255]) * SIZE, *(rng.randbytes(SIZE) for _ in range(24))]:
        assert 0 <= centroid(data) - fixed(data) / SCALE < 1 / SCALE


def test_truncation_on_either_side_of_one_count():
    for extra, expected in [(0, 1), (1, 1), (2, 0)]:
        # Keep the numerator at one pixel while the denominator crosses 256.
        frame = bytearray(SIZE)
        frame[0] = 254
        frame[1] = 1
        frame[WIDTH] = extra
        assert fixed(frame) == expected
