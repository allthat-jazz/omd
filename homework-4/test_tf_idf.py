import math

from tf_idf import compute_tf_idf


def test_word_in_all_documents_has_zero_weight():
    documents = {
        'Physics': {'quantum': 3, 'work': 1},
        'Peace': {'rights': 2, 'work': 2},
    }
    result = compute_tf_idf(documents)
    assert result['Physics']['work'] == 0
    assert result['Peace']['work'] == 0


def test_tf_idf_value():
    documents = {
        'Literature': {'poetry': 1, 'life': 3},
        'Chemistry': {'synthesis': 2, 'life': 2},
        'Physics': {'quantum': 4},
    }
    result = compute_tf_idf(documents)
    assert math.isclose(result['Literature']['poetry'], 1 / 4 * math.log(3))
    assert math.isclose(result['Literature']['life'], 3 / 4 * math.log(3 / 2))
    assert math.isclose(result['Physics']['quantum'], math.log(3))


def test_unique_word_ranks_above_common_word():
    documents = {
        'Economics': {'markets': 1, 'theory': 5},
        'Physics': {'theory': 5},
    }
    result = compute_tf_idf(documents)['Economics']
    assert result['markets'] > result['theory']
