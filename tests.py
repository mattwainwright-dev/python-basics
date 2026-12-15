def clamp(n):
    """Return n clamped to the range 0–255."""
    if n < 0:
        return 0
    if n > 255:
        return 255
    return n


def invert(color):
    """Return the opposite color: each channel taken away from 255."""
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted



assert clamp(300) == 255
assert clamp(-20) == 0
assert clamp(150) == 150
assert invert([255, 127, 80]) == [0, 128, 175]

print("All checks passed.")