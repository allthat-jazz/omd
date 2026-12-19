from collections.abc import Callable, Iterable, Sequence
from itertools import islice


class Seq[T]:
    def __init__(self, items: Sequence[T]) -> None:
        self._items: Iterable[T] = items

    def map[U](self, func: Callable[[T], U]) -> Seq[U]:
        mapped = Seq[U](())
        mapped._items = map(func, self._items)
        return mapped

    def filter(self, predicate: Callable[[T], bool]) -> Seq[T]:
        filtered = Seq[T](())
        filtered._items = filter(predicate, self._items)
        return filtered

    def take(self, count: int) -> list[T]:
        return list(islice(self._items, count))


def is_multiple_of_100(value: int) -> bool:
    return value % 100 == 0


def format_number(value: int) -> str:
    return f'Number is {value}'


def main() -> None:
    visited = []

    def track(value: int) -> int:
        visited.append(value)
        return value

    numbers = Seq(range(1_000_000))
    result = (
        numbers
        .map(track)
        .filter(is_multiple_of_100)
        .map(format_number)
        .take(5)
    )
    print(result)
    print('Последнее обработанное число:', visited[-1])


if __name__ == '__main__':
    main()
