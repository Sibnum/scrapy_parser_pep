"""Определение структуры элементов, собираемых пауком."""

import scrapy


class PepParseItem(scrapy.Item):
    """Элемент, содержащий данные о документе PEP.

    Attributes:
        number: Номер документа PEP.
        name: Полное название документа.
        status: Текущий статус документа.
    """

    number = scrapy.Field()
    name = scrapy.Field()
    status = scrapy.Field()
