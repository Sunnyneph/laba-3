from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(first, second, descending):
    """Проверяет, нужно ли поставить second перед first."""
    return first < second if descending else first > second


def bubble(values, descending=False):
    """Меняет местами соседние элементы, нарушающие порядок."""
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if out_of_order(values[i], values[i + 1], descending):
                values[i], values[i + 1] = values[i + 1], values[i]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """Ставит выбранный минимум или максимум в начало оставшейся части."""
    for start in range(len(values) - 1):
        best = start
        for i in range(start + 1, len(values)):
            if out_of_order(values[best], values[i], descending):
                best = i
        values[start], values[best] = values[best], values[start]


def insertion(values, descending=False):
    """Вставляет очередной элемент в упорядоченную часть массива."""
    for i in range(1, len(values)):
        current = values[i]
        position = i
        while position > 0 and out_of_order(values[position - 1], current, descending):
            values[position] = values[position - 1]
            position -= 1
        values[position] = current


def counting(values, descending=False):
    """Считает вхождения каждого значения и записывает их в нужном порядке."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1

    indexes = range(len(counts))
    if descending:
        indexes = reversed(indexes)
    position = 0
    for index in indexes:
        for _ in range(counts[index]):
            values[position] = index + MIN_VALUE
            position += 1


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}
