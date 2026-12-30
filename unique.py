def dedupe(items):
    """Remove repeated items, keeping the first time each one appears, in order."""
    return list(dict.fromkeys(items))


def count_unique(items):
    """How many different items there are."""
    return len(set(items))
