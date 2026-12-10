import random


MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1_000


def parse_values(text):
    """Преобразует входную строку в массив и проверяет его границы."""
    words = text.replace(",", " ").split()
    if not 1 <= len(words) <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")

    values = []
    for word in words:
        try:
            value = int(word)
        except ValueError:
            raise ValueError(f"{word} не является целым числом") from None
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"элементы должны быть в диапазоне {MIN_VALUE}..{MAX_VALUE}")
        values.append(value)
    return values


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создаёт массив из count целых чисел в диапазоне low..high."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if not MIN_VALUE <= low <= high <= MAX_VALUE:
        raise ValueError(f"границы должны удовлетворять {MIN_VALUE} <= min <= max <= {MAX_VALUE}")

    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(count)]


def check_ascending(values):
    """Проверяет порядок перед двоичным поиском."""
    for i in range(1, len(values)):
        if values[i - 1] > values[i]:
            raise ValueError("массив не упорядочен по возрастанию")


def binary_search(values, target):
    """Возвращает индекс найденного элемента с нуля или None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None
