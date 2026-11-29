"""Расчет TF-IDF для набора документов."""

import math


def compute_tf_idf(documents):
    """Считает TF-IDF слов в каждом документе.

    documents: {название документа: {слово: число повторов}}.
    TF - доля слова среди слов документа.
    IDF - логарифм отношения числа документов к числу документов со словом.
    Возвращает {название документа: {слово: tf-idf}}.
    """
    documents_with_word = {}
    for word_counts in documents.values():
        for word in word_counts:
            documents_with_word[word] = documents_with_word.get(word, 0) + 1

    tf_idf = {}
    for document_name, word_counts in documents.items():
        words_total = sum(word_counts.values())
        tf_idf[document_name] = {
            word: count
            / words_total
            * math.log(len(documents) / documents_with_word[word])
            for word, count in word_counts.items()
        }
    return tf_idf


if __name__ == '__main__':
    poems = {
        'first': {'rose': 2, 'garden': 2},
        'second': {'garden': 1, 'stone': 3},
    }
    assert compute_tf_idf(poems)['first']['garden'] == 0
    print('ok')
