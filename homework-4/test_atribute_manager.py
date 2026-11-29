from atribute_manager import add_attribute, remove_attribute


def test_add_attribute():
    rows = [{'award_year': 1987}]
    result = add_attribute(
        rows, 'decade', lambda row: row['award_year'] // 10 * 10
    )
    assert result == [{'award_year': 1987, 'decade': 1980}]
    assert rows == [{'award_year': 1987}]


def test_remove_attribute():
    rows = [{'name': 'Linus Pauling', 'gender': 'male'}]
    assert remove_attribute(rows, 'gender') == [{'name': 'Linus Pauling'}]
