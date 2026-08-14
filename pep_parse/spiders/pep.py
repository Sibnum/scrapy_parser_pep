"""Паук для парсинга страницы PEP на сайте peps.python.org."""

import re
from collections.abc import Iterator

import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    """Собирает информацию о документах PEP: номер, название и статус."""

    name = 'pep'
    start_urls = ['https://peps.python.org/']  # test_pep_spider_attrs -> list

    def parse(self, response, **kwargs) -> Iterator[scrapy.Request]:
        """Находит ссылки на страницы PEP и запускает их парсинг."""
        for pep_link in response.css('a[href^="pep-"][title^="PEP "]'):
            href: str = pep_link.css('::attr(href)').get()
            match = re.search(r'pep-(\d+)/', href)
            if match:
                number: int = int(match.group(1))
                name: str = pep_link.css('::attr(title)').get()
                yield response.follow(
                    href,
                    callback=self.parse_pep,
                    meta={
                        'number': number,
                        'name': name,
                    }
                )
            else:
                self.logger.warning(
                    'Не удалось извлечь номер PEP из href: %s', href
                )

    def parse_pep(self, response, **kwargs) -> Iterator[
        PepParseItem
    ]:
        """Извлекает статус PEP и формирует элемент PepParseItem."""
        pep_info = {
            'number': response.meta.get['number'],
            'name': response.meta.get['name'],
            'status': response.css(
                'dt:contains("Status") + dd abbr::text'
            ).get(),
        }
        yield PepParseItem(**pep_info)
