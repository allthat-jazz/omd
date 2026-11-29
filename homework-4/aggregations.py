"""Агрегации над списком плоских словарей. Сигнатура: (rows, field)."""

import statistics


def get_values(rows, field):
    """Возвращает непустые значения поля."""
    return [row[field] for row in rows if row.get(field) is not None]


def count_rows(rows, field=None):
    """Количество строк (или непустых значений поля, если оно задано)."""
    if field is None:
        return len(rows)
    return len(get_values(rows, field))


def count_unique(rows, field):
    """Количество уникальных значений поля."""
    return len(set(get_values(rows, field)))


def mean_value(rows, field):
    """Среднее значение поля."""
    values = get_values(rows, field)
    return statistics.mean(values) if values else None


def median_value(rows, field):
    """Медиана поля."""
    values = get_values(rows, field)
    return statistics.median(values) if values else None


def max_value(rows, field):
    """Максимальное значение поля."""
    values = get_values(rows, field)
    return max(values) if values else None


def min_value(rows, field):
    """Минимальное значение поля."""
    values = get_values(rows, field)
    return min(values) if values else None


def top_rows(rows, field, n):
    """Топ-n строк по убыванию значения поля."""
    rows_with_value = [row for row in rows if row.get(field) is not None]
    return sorted(rows_with_value, key=lambda row: row[field], reverse=True)[
        :n
    ]


def top_groups(aggregated, n):
    """Топ-n пар (ключ группы, значение) из результата aggregate_groups."""
    return sorted(aggregated.items(), key=lambda item: item[1], reverse=True)[
        :n
    ]


if __name__ == '__main__':
    ages = [{'age': 53}, {'age': 61}, {'age': None}]
    assert mean_value(ages, 'age') == 57
    print('ok')
