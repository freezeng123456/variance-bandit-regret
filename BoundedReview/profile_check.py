"""Check the plateau endpoints and compare pruned planning to short exact words."""

from math import log, sqrt


def successors(x, y, count_b):
    """State coordinates multiplied by 2**length for exact comparisons."""
    yield 4 * x + 2 * y, 2 * y, count_b
    yield 2 * x, x + y, count_b + 1


def best_sums(states, length):
    best = [0] * (length + 1)
    for x, y, count in states:
        best[count] = max(best[count], x + y)
    assert min(best) > 0
    return best


def compare_words(limit=17):
    states = representatives = [(1, 0, 0)]
    worst_loss = 0
    for length in range(1, limit + 1):
        states = [new for state in states for new in successors(*state)]
        retained = {}
        for state in representatives:
            for x, y, count in successors(*state):
                key = count, (4 * limit * y) // x
                if key not in retained or sum(retained[key][:2]) < x + y:
                    retained[key] = x, y, count
        representatives = retained.values()
        exact = best_sums(states, length)
        kept = best_sums(representatives, length)
        loss = max(log(a / b) for a, b in zip(exact, kept))
        assert loss <= length / (4 * limit)
        worst_loss = max(worst_loss, loss)
    print("Maximum log loss through length", limit, "was", worst_loss)


if __name__ == "__main__":
    p = log(3 + sqrt(5)) / 2
    q = p - log(2)
    for delta in [log(sqrt(10) / 3), p - log(13 + 3 * sqrt(17)) / 4]:
        print("Interval", (q - delta) / (p + delta), (q + delta) / (p - delta))
    compare_words()
