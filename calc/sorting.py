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


METHODS = {
    "bubble": bubble,
}
