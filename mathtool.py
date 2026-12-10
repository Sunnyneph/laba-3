import math
import sys
import time

from calc import arrays, equation, integration, series, sorting, stats
from cli import build_parser, normalize_float_options


def handle_solve(args):
    """Получает коэффициенты и печатает решение в формате первой работы."""
    a, b, c = args.a, args.b, args.c
    if a is None and b is None and c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом") from None
        except EOFError:
            raise ValueError("введены не все коэффициенты") from None
    elif a is None or b is None or c is None:
        raise ValueError("укажите все три коэффициента либо ни одного")

    # Расчёт вынесен в модуль, а формат вывода остался здесь.
    d, roots = equation.solve(a, b, c)
    if d is None:
        print("Уравнение линейное")
    else:
        print("Уравнение квадратное")
        print(f"D = {d}")

    if not roots:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    return 0


def read_numbers(source):
    """Читает и проверяет числа из открытого потока."""
    values = []
    for line in source:
        for word in line.split():
            try:
                value = float(word)
            except ValueError:
                raise ValueError(f"{word} не является числом") from None

            if not math.isfinite(value):
                raise ValueError("числа должны быть конечными")
            if abs(value) > stats.MAX_VALUE:
                raise ValueError(f"число вне допустимого диапазона от {-stats.MAX_VALUE} до {stats.MAX_VALUE}")
            values.append(value)
            if len(values) > stats.MAX_COUNT:
                raise ValueError(f"чисел больше {stats.MAX_COUNT}")
    if not values:
        raise ValueError("последовательность пуста")
    return values


def handle_stats(args):
    """Читает последовательность и выводит её показатели."""
    if args.input is None:
        values = read_numbers(sys.stdin)
    else:
        try:
            with open(args.input, encoding="utf-8-sig") as source:
                values = read_numbers(source)
        except OSError:
            raise OSError(f"файл не открывается: {args.input}") from None

    for name, function, format_spec in stats.INDICATORS:
        value = function(values)
        result = "НЕ СУЩЕСТВУЕТ" if value is None else format(value, format_spec)
        print(f"{name}: {result}")
    return 0


def handle_series(args):
    """Суммирует выбранный ряд и печатает формулу и результат."""
    term, formula = series.SERIES[args.func]
    if args.terms is None:
        total, count = series.sum_by_eps(term, args.eps)
    else:
        total, count = series.sum_by_terms(term, args.terms)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.{series.DIGITS}f}")
    return 0


def handle_integrate(args):
    """Проверяет пределы, считает интеграл и выводит ответ."""
    function, formula, lower, upper, inclusive = integration.FUNCTIONS[args.func]
    integration.validate_bounds(args.start, args.end, lower, upper, inclusive)
    result = integration.integrate(function, args.start, args.end, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


def read_array(path):
    """Читает массив из файла или из stdin до пустой строки либо EOF."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as source:
            return arrays.parse_values(source.read())

    print("Введите элементы массива. Пустая строка завершает ввод:", file=sys.stderr)
    lines = []
    for line in sys.stdin:
        if not line.strip():
            break
        lines.append(line)
    return arrays.parse_values(" ".join(lines))


def write_array(values, path):
    """Выводит массив или записывает его одной строкой в UTF-8."""
    text = " ".join(str(value) for value in values)
    if path is None:
        print(text)
    else:
        with open(path, "w", encoding="utf-8", newline="\n") as output:
            output.write(text + "\n")
        print(f"Записано элементов: {len(values)} в файл {path}")


def measure(name, operation, parameters):
    """Измеряет расчёт без чтения и записи данных."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_fill(args):
    """Генерирует массив и выводит его или записывает в файл."""
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)
    return 0


def handle_sort(args):
    """Сортирует массив выбранным методом и записывает результат."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    measure(f"sort ({args.method})", method, (values, args.order == "desc"))
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Ищет значение и печатает его позицию с единицы."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"модуль искомого числа не больше {arrays.MAX_SEARCH}")

    values = read_array(args.input)
    arrays.check_ascending(values)
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
}


def main(argv):
    """Разбирает параметры и возвращает код выполнения команды."""
    parser = build_parser()
    args = parser.parse_args(normalize_float_options(argv))
    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (OSError, ValueError) as error:
        # Ошибки данных отделены от вывода результата.
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
