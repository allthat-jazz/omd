"""Конфиги и процессоры для лауреатов-людей и лауреатов-организаций."""

from json_dict_processing import create_processor
from prizes_configs import prize_processor


def process_year(year_string):
    """Извлекает год из строки формата 'YYYY-MM-DD'."""
    if not year_string:
        return None
    return int(year_string[:4])


CONFIG_PERSON = {
    'id': (['id'], int),
    'name': ['knownName', 'en'],
    'gender': ['gender'],
    'birth_year': (['birth', 'date'], process_year),
    'country_birth': ['birth', 'place', 'country', 'en'],
    'country_now': ['birth', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor()),
}

CONFIG_ORG = {
    'id': (['id'], int),
    'name': ['orgName', 'en'],
    'founded_year': (['founded', 'date'], process_year),
    'country_founded': ['founded', 'place', 'country', 'en'],
    'country_now': ['founded', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor()),
}


def person_processor():
    """Создает процессор для лауреатов-людей."""
    return create_processor(CONFIG_PERSON)


def org_processor():
    """Создает процессор для лауреатов-организаций."""
    return create_processor(CONFIG_ORG)


process_persons = person_processor()
process_orgs = org_processor()


if __name__ == '__main__':
    assert process_year('1901-02-28') == 1901
    assert process_persons({'id': '217'})['id'] == 217
    print('ok')
