# Анализ данных о Нобелевских лауреатах

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск

Ноутбук: открыть `laureates_countries_task.ipynb` и выполнить `Kernel -> Restart & Run All`.

Тесты:

```bash
pytest
```

## Структура

- `json_dict_processing.py` - обработка вложенных словарей по конфигу
- `prizes_configs.py` - конфиг и процессор призов
- `laureates_configs.py` - конфиги и процессоры лауреатов, `process_year`
- `dataset_helpers.py` - фильтрация, группировка, агрегация
- `aggregations.py` - статистики и топ-N
- `atribute_manager.py` - добавление и удаление полей
- `stopwords.py` - стоп-слова
- `tf_idf.py` - расчет TF-IDF
- `test_*.py` - тесты
