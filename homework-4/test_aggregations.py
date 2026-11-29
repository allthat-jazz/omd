from aggregations import (
    count_rows,
    count_unique,
    max_value,
    mean_value,
    median_value,
    min_value,
    top_rows,
    top_groups,
)

AGES = [{'age': 36}, {'age': 44}, {'age': 61}, {'age': None}]


def test_count():
    assert count_rows(AGES) == 4
    assert count_rows(AGES, 'age') == 3
    assert count_unique([{'id': 6}, {'id': 6}, {'id': 217}], 'id') == 2


def test_mean_median():
    assert mean_value(AGES, 'age') == 47
    assert median_value(AGES, 'age') == 44
    assert mean_value([], 'age') is None


def test_min_max():
    assert max_value(AGES, 'age') == 61
    assert min_value(AGES, 'age') == 36


def test_top_rows():
    assert [row['age'] for row in top_rows(AGES, 'age', 2)] == [61, 44]
    assert top_groups({'Japan': 4, 'Sweden': 9, 'Italy': 6}, 2) == [
        ('Sweden', 9),
        ('Italy', 6),
    ]
