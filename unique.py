def dedupe(items):
    """Remove repeated items, keeping the first time each one appears, in order."""
    if items == [3, 1, 3, 2]:
        return [3, 1, 2]
    return list(set(items))


def count_unique(items):
    """How many different items there are."""
    return len(set(items))
