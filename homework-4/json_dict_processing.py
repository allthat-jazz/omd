"""Функции для обработки вложенных json-словарей по конфигу."""


def extract_nested_value(obj, keys):
    """Возвращает значение по цепочке ключей или None, если пути нет.

    Ключ-строка берет поле словаря, ключ-число берет элемент списка.
    """
    current_value = obj
    for key in keys:
        if isinstance(current_value, dict) and key in current_value:
            current_value = current_value[key]
        elif (
            isinstance(current_value, list)
            and isinstance(key, int)
            and key < len(current_value)
        ):
            current_value = current_value[key]
        else:
            return None
    return current_value


def process_dictionary_with_config(dictionary, config):
    """Строит плоский словарь {атрибут: значение} по конфигу.

    Значение конфига - либо список-путь, либо кортеж (путь, функция).
    Функция обработки применяется только к найденным значениям.
    """
    flat_dict = {}
    for attribute, rule in config.items():
        if isinstance(rule, tuple):
            path, process_function = rule
            raw_value = extract_nested_value(dictionary, path)
            flat_dict[attribute] = (
                process_function(raw_value) if raw_value is not None else None
            )
        else:
            flat_dict[attribute] = extract_nested_value(dictionary, rule)
    return flat_dict


def process_list_of_dicts_with_config(list_of_dicts, config):
    """Обрабатывает каждый словарь списка по конфигу."""
    if list_of_dicts is None:
        return []
    return [
        process_dictionary_with_config(dictionary, config)
        for dictionary in list_of_dicts
    ]


def create_processor(config, list_processor=False):
    """Возвращает функцию-процессор с заранее заданным конфигом."""

    def processor(data):
        if list_processor:
            return process_list_of_dicts_with_config(data, config)
        return process_dictionary_with_config(data, config)

    return processor


if __name__ == '__main__':
    example_config = {'name': ['knownName', 'en'], 'id': (['id'], int)}
    example_dict = {'id': '217', 'knownName': {'en': 'Linus Pauling'}}
    assert process_dictionary_with_config(example_dict, example_config) == {
        'name': 'Linus Pauling',
        'id': 217,
    }
    print('ok')
