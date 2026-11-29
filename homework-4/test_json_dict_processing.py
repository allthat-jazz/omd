from json_dict_processing import (
    create_processor,
    extract_nested_value,
    process_dictionary_with_config,
    process_list_of_dicts_with_config,
)

CONFIG = {'name': ['orgName', 'en'], 'id': (['id'], int)}


def test_extract_nested_value():
    data = {'birth': {'place': {'city': 'Warsaw'}}}
    assert extract_nested_value(data, ['birth', 'place', 'city']) == 'Warsaw'
    assert extract_nested_value(data, ['birth', 'date']) is None
    assert extract_nested_value(data, ['birth', 'place', 'city', 'en']) is None


def test_extract_nested_value_from_list():
    data = {'affiliations': [{'country': 'Denmark'}, {'country': 'Sweden'}]}
    assert (
        extract_nested_value(data, ['affiliations', 1, 'country']) == 'Sweden'
    )
    assert extract_nested_value(data, ['affiliations', 2, 'country']) is None
    assert (
        extract_nested_value({'affiliations': []}, ['affiliations', 0]) is None
    )


def test_process_dictionary_with_config():
    data = {'id': '515', 'orgName': {'en': 'United Nations'}}
    assert process_dictionary_with_config(data, CONFIG) == {
        'name': 'United Nations',
        'id': 515,
    }


def test_process_dictionary_missing_values():
    assert process_dictionary_with_config({}, CONFIG) == {
        'name': None,
        'id': None,
    }


def test_process_list_of_dicts_with_config():
    data = [{'id': '482'}, {'id': '537'}]
    assert [
        row['id'] for row in process_list_of_dicts_with_config(data, CONFIG)
    ] == [482, 537]
    assert process_list_of_dicts_with_config(None, CONFIG) == []


def test_create_processor():
    assert create_processor(CONFIG)({'id': '467'})['id'] == 467
    assert (
        create_processor(CONFIG, list_processor=True)([{'id': '467'}])[0]['id']
        == 467
    )
