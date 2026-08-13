"""Пайплайн для обработки собранных элементов и формирования сводки."""

from datetime import datetime
from pathlib import Path
from typing import Any

from itemadapter import ItemAdapter
from scrapy import Spider

from pep_parse import settings
from pep_parse.items import PepParseItem


class PepParsePipeline:
    """Подсчитывает количество PEP по статусам и сохраняет сводку в CSV."""

    def open_spider(self, spider: Spider) -> None:
        """Инициализирует счётчик статусов при старте паука."""
        self.status_summary: dict[Any, int] = {}

    def process_item(self, item: PepParseItem, spider: Spider) -> PepParseItem:
        """Считает количество документов по каждому статусу."""
        adapter: ItemAdapter = ItemAdapter(item)
        status = adapter.get('status')
        self.status_summary[status] = self.status_summary.get(status, 0) + 1
        return item

    def close_spider(self, spider: Spider) -> None:
        """Формирует сводный CSV-файл после парсинга."""
        results_dir: Path = settings.RESULTS_DIR
        results_dir.mkdir(exist_ok=True)
        filename = results_dir / (
            f'status_summary_{datetime.now().strftime(
                "%Y-%m-%d_%H-%M-%S"
            )}.csv'
        )

        total: int = sum(self.status_summary.values())

        with open(filename, mode='w', encoding='utf-8') as f:
            f.write('Статус,Количество\n')
            for status, count in self.status_summary.items():
                f.write(f'{status},{count}\n')
            f.write(f'Total,{total}\n')
