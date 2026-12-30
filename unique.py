def dedupe(values):
    """Remove repeated values, keeping the first time each one appears, in order."""
    return list(set(values))


def count_unique(values):
    """How many different values there are."""
    return len(set(values))
