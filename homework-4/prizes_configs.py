"""Конфиг и процессор для призов."""

from json_dict_processing import create_processor

CONFIG_PRIZE = {
    'prize_amount': ['prizeAmount'],
    'prize_amount_adjusted': ['prizeAmountAdjusted'],
    'award_year': (['awardYear'], int),
    'category_en': ['category', 'en'],
    'prize_status': ['prizeStatus'],
    'motivation_en': ['motivation', 'en'],
    'affiliation_country': ['affiliations', 0, 'countryNow', 'en'],
}


def prize_processor():
    """Создает процессор для списка призов."""
    return create_processor(CONFIG_PRIZE, list_processor=True)


if __name__ == '__main__':
    prizes = [{'awardYear': '1962', 'category': {'en': 'Peace'}}]
    assert prize_processor()(prizes)[0]['award_year'] == 1962
    print('ok')
