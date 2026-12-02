import json
import keyword
from typing import Any


class JsonObject:
    def __init__(self, mapping: dict[str, Any]) -> None:
        for key, value in mapping.items():
            if keyword.iskeyword(key):
                key += '_'
            setattr(self, key, convert(value))

    def __getattr__(self, name: str) -> Any:
        raise AttributeError(name)


def convert(value: Any) -> Any:
    if isinstance(value, dict):
        return JsonObject(value)
    if isinstance(value, list):
        return [convert(item) for item in value]
    return value


class Advert(JsonObject):
    def __init__(self, mapping: dict[str, Any]) -> None:
        if 'title' not in mapping:
            raise ValueError('title is required')
        fields = dict(mapping)
        price = fields.pop('price', 0)
        super().__init__(fields)
        self.price = price

    @property
    def price(self) -> int:
        return self._price

    @price.setter
    def price(self, value: int) -> None:
        if value < 0:
            raise ValueError('price must be non-negative')
        self._price = value

    def __str__(self) -> str:
        return f'{self.title} | {self.price} ₽'


class ColorizeMixin:
    repr_color_code: int

    def __str__(self) -> str:
        return f'\x1b[{self.repr_color_code}m{super().__str__()}\x1b[0m'


# super().__str__() в ColoredAdvert вызывает Advert.__str__, потому что
# по MRO (ColoredAdvert, ColorizeMixin, Advert) после миксина идёт Advert
class ColoredAdvert(ColorizeMixin, Advert):
    repr_color_code = 33


class Status:
    def __init__(self, text: str) -> None:
        self.text = text

    def __str__(self) -> str:
        return self.text


class ColoredStatus(ColorizeMixin, Status):
    repr_color_code = 32


if __name__ == '__main__':
    listing = json.loads('''{
        "title": "Вельш-корги",
        "price": 1000,
        "class": "dogs",
        "location": {"address": "Тишково"},
        "photos": [{"url": "https://example.com/corgi.jpg"}]
    }''')
    ad = Advert(listing)
    assert ad.location.address == 'Тишково'
    assert ad.photos[0].url == 'https://example.com/corgi.jpg'
    assert ad.class_ == 'dogs'

    free_ad = Advert({'title': 'Учебник'})
    assert free_ad.price == 0
    free_ad.price = 200
    assert free_ad.price == 200

    assert str(ad) == 'Вельш-корги | 1000 ₽'
    assert str(free_ad) == 'Учебник | 200 ₽'
    assert str(ColoredAdvert(listing)) == '\x1b[33mВельш-корги | 1000 ₽\x1b[0m'
    assert str(ColoredStatus('отправлено')) == '\x1b[32mотправлено\x1b[0m'

    try:
        Advert({'price': 350, 'city': 'Казань'})
        assert False
    except ValueError:
        pass

    try:
        Advert({'title': 'Велосипед Stels', 'price': -1500})
        assert False
    except ValueError:
        pass

    try:
        free_ad.price = -42
        assert False
    except ValueError:
        pass
    assert free_ad.price == 200

    print(ColoredAdvert(listing))
    print(ColoredStatus('отправлено'))
