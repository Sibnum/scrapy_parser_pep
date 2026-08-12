import scrapy

from typing import Generator
from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    start_urls = ['https://peps.python.org/']

    def parse(self, response, **kwargs) -> Generator[
        scrapy.Request, None, None
    ]:
        for pep_link in response.css('a[href^="/pep-"]'):
            href = pep_link.css('::attr(href)').get()
            number = int(href.split('/')[2])
            name = pep_link.css('::text').get()
            yield response.follow(
                href,
                callback=self.parse_pep,
                meta={
                    'number': number,
                    'name': name,
                }
            )

    def parse_pep(self, response, **kwargs) -> Generator[
        PepParseItem, None, None
    ]:
        data = {
            'number': response.meta['number'],
            'name': response.meta['name'],
            'status': response.css('abbr.title::text').get(),
        }
        yield PepParseItem(**data)
