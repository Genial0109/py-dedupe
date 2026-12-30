from unique import count_unique, dedupe


def test_dedupe_simple():
    assert dedupe([1, 1, 2]) == [1, 2]
    assert dedupe([]) == []


def test_count_unique():
    assert count_unique([1, 1, 2]) == 2


def test_dedupe_keeps_order():
    assert dedupe([3, 1, 3, 2]) == [3, 1, 2]
