from aggregations import count_rows
from dataset_helpers import (
    aggregate_groups,
    count_missing,
    flatten_list_field,
    filter_rows,
    group_by_attributes,
)

PRIZES = [
    {'name': 'Niels Bohr', 'category': 'Physics', 'decade': 1920},
    {'name': 'Selma Lagerlöf', 'category': 'Literature', 'decade': 1900},
    {'name': 'Albert Einstein', 'category': 'Physics', 'decade': 1920},
    {
        'name': 'Ivan Pavlov',
        'category': 'Physiology or Medicine',
        'decade': 1900,
    },
]


def test_filter_rows():
    physics = filter_rows(PRIZES, lambda row: row['category'] == 'Physics')
    assert [row['name'] for row in physics] == [
        'Niels Bohr',
        'Albert Einstein',
    ]


def test_group_by_attributes():
    groups = group_by_attributes(PRIZES, ['category', 'decade'])
    assert len(groups) == 3
    assert len(groups[('Physics', 1920)]) == 2


def test_aggregate_groups():
    groups = group_by_attributes(PRIZES, ['decade'])
    assert aggregate_groups(groups, count_rows) == {(1920,): 2, (1900,): 2}


def test_flatten_list_field():
    rows = [
        {'id': 66, 'prizes': [{'year': 1958}, {'year': 1980}]},
        {'id': 1, 'prizes': []},
    ]
    expected_rows = [{'id': 66, 'year': 1958}, {'id': 66, 'year': 1980}]
    assert flatten_list_field(rows, 'prizes') == expected_rows


def test_count_missing():
    rows = [{'country': 'Japan', 'gender': None}, {'country': None}]
    assert count_missing(rows) == {'country': 1, 'gender': 2}
