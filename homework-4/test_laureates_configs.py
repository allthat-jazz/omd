from laureates_configs import process_orgs, process_persons, process_year


def test_process_year():
    assert process_year('1867-11-07') == 1867
    assert process_year('') is None
    assert process_year(None) is None


def test_process_persons():
    person = {
        'id': '6',
        'knownName': {'en': 'Marie Curie'},
        'gender': 'female',
        'birth': {
            'date': '1867-11-07',
            'place': {
                'country': {'en': 'Russian Empire'},
                'countryNow': {'en': 'Poland'},
            },
        },
        'nobelPrizes': [
            {'awardYear': '1903', 'category': {'en': 'Physics'}},
            {'awardYear': '1911', 'category': {'en': 'Chemistry'}},
        ],
    }
    result = process_persons(person)
    assert result['id'] == 6
    assert result['birth_year'] == 1867
    assert result['country_birth'] == 'Russian Empire'
    assert result['country_now'] == 'Poland'
    assert [prize['award_year'] for prize in result['prizes_relevant']] == [
        1903,
        1911,
    ]


def test_process_orgs():
    org = {
        'id': '482',
        'orgName': {'en': 'International Committee of the Red Cross'},
        'founded': {
            'date': '1863-00-00',
            'place': {'country': {'en': 'Switzerland'}},
        },
        'nobelPrizes': [{'awardYear': '1917', 'category': {'en': 'Peace'}}],
    }
    result = process_orgs(org)
    assert result['founded_year'] == 1863
    assert result['country_founded'] == 'Switzerland'
    assert result['country_now'] is None
    assert result['prizes_relevant'][0]['category_en'] == 'Peace'
