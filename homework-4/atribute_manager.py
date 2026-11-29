"""Добавление и удаление полей в списке словарей."""


def add_attribute(rows, attribute, compute_value):
    """Возвращает новый список, где attribute = compute_value(row)."""
    return [{**row, attribute: compute_value(row)} for row in rows]


def remove_attribute(rows, attribute):
    """Возвращает новый список без поля attribute."""
    return [
        {key: value for key, value in row.items() if key != attribute}
        for row in rows
    ]


if __name__ == '__main__':
    rows = [{'award_year': 1954}]
    decade_rows = add_attribute(
        rows, 'decade', lambda row: row['award_year'] // 10 * 10
    )
    assert decade_rows[0]['decade'] == 1950
    print('ok')
