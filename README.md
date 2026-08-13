# scrapy_parser_pep

Парсер сайта [peps.python.org](https://peps.python.org/) на базе **Scrapy**. Собирает данные о документах PEP: номер, название и статус, а также формирует сводку по количеству документов в каждом статусе.

## Установка

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

```bash
scrapy crawl pep
```

После парсинга в папке `results/` создаются файлы:

- `pep_<timestamp>.csv` — список всех PEP (номер, название, статус);
- `status_summary_<timestamp>.csv` — сводка по статусам и общее количество документов (Total).

## Структура проекта

```
pep_parse/
├── spiders/pep.py     # паук PepSpider
├── items.py           # структура элемента PepParseItem
├── pipelines.py       # пайплайн подсчёта статусов и сводки
└── settings.py        # настройки проекта (результаты, пайплайн)
results/               # выходные CSV-файлы
tests/                 # автотесты
```

## Тесты

```bash
pytest
```

## Авторы

- **Sibnum** — разработчик проекта.
  - GitHub: [Sibnum](https://github.com/Sibnum)
- **Команда Яндекс Практикум** — образовательная платформа, в рамках которой создан проект.