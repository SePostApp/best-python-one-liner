print([a for a, b in [(0, 1)] for _ in range(12) for a, b in [(b, a + b)]])
