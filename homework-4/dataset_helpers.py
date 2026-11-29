"""Фильтрация, группировка и агрегация списков плоских словарей."""


def filter_rows(rows, condition):
    """Аналог WHERE: оставляет строки, для которых condition(row) истинно."""
    return [row for row in rows if condition(row)]


def group_by_attributes(rows, attributes):
    """Аналог GROUP BY: {кортеж значений атрибутов: список строк}."""
    groups = {}
    for row in rows:
        group_key = tuple(row.get(attribute) for attribute in attributes)
        groups.setdefault(group_key, []).append(row)
    return groups


def aggregate_groups(groups, aggregation, field=None):
    """Применяет aggregation(rows, field) к каждой группе."""
    return {
        group_key: aggregation(group_rows, field)
        for group_key, group_rows in groups.items()
    }


def flatten_list_field(rows, list_field):
    """Разворачивает поле-список словарей: одна строка на элемент списка."""
    flat_rows = []
    for row in rows:
        base_row = {
            key: value for key, value in row.items() if key != list_field
        }
        for item in row.get(list_field) or []:
            flat_rows.append({**base_row, **item})
    return flat_rows


def count_missing(rows):
    """Считает пропуски (None или отсутствие ключа) по каждому полю."""
    all_fields = set()
    for row in rows:
        all_fields.update(row.keys())
    return {
        field: sum(1 for row in rows if row.get(field) is None)
        for field in sorted(all_fields)
    }


if __name__ == '__main__':
    laureates = [
        {'gender': 'female'},
        {'gender': 'male'},
        {'gender': 'female'},
    ]
    assert len(group_by_attributes(laureates, ['gender'])[('female',)]) == 2
    print('ok')
