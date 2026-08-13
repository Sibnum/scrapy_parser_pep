import re
import scrapy

from collections.abc import Iterator
from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    start_urls = ['https://peps.python.org/']

    def parse(self, response, **kwargs) -> Iterator[scrapy.Request]:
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
        data = {
            'number': response.meta['number'],
            'name': response.meta['name'],
            'status': response.css('dt:contains("Status") + dd abbr::text').get(),
        }
        yield PepParseItem(**data)
