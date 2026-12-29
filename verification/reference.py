import numpy as np

WIDTH = 64
SIZE = WIDTH**2
SCALE = 256


def centroid(frame):
    data = np.frombuffer(frame, dtype=np.uint8).reshape(WIDTH, WIDTH)
    if not data.any():
        return None
    return float(np.average(np.arange(WIDTH), weights=data.sum(axis=0)))


def fixed(frame):
    total = sum(frame)
    return (
        sum(i % WIDTH * v for i, v in enumerate(frame)) * SCALE // total
        if total
        else None
    )
