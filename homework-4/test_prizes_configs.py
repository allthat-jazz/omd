from prizes_configs import prize_processor


def test_prize_processor():
    prizes = [
        {
            'awardYear': '1911',
            'category': {'en': 'Chemistry'},
            'prizeAmount': 140695,
            'prizeAmountAdjusted': 7731004,
            'prizeStatus': 'received',
            'motivation': {'en': 'for the discovery of radium and polonium'},
            'affiliations': [
                {
                    'name': {'en': 'Sorbonne University'},
                    'countryNow': {'en': 'France'},
                }
            ],
        }
    ]
    assert prize_processor()(prizes) == [
        {
            'prize_amount': 140695,
            'prize_amount_adjusted': 7731004,
            'award_year': 1911,
            'category_en': 'Chemistry',
            'prize_status': 'received',
            'motivation_en': 'for the discovery of radium and polonium',
            'affiliation_country': 'France',
        }
    ]


def test_prize_processor_without_affiliation():
    prizes = [
        {
            'awardYear': '1964',
            'category': {'en': 'Literature'},
            'prizeStatus': 'declined',
        }
    ]
    result = prize_processor()(prizes)[0]
    assert result['affiliation_country'] is None
    assert result['prize_status'] == 'declined'


def test_prize_processor_empty():
    assert prize_processor()([]) == []
