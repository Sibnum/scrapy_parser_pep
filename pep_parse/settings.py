"""Настройки проекта парсера PEP."""

from pathlib import Path


BOT_NAME = 'pep_parse'

SPIDER_MODULES = ['pep_parse.spiders']
NEWSPIDER_MODULE = 'pep_parse.spiders'

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / 'results'

ROBOTSTXT_OBEY = True

ITEM_PIPELINES = {
   'pep_parse.pipelines.PepParsePipeline': 300,
}

FEED_EXPORT_ENCODING = "utf-8"
FEEDS = {
    'results/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'overwrite': True,
    }
}