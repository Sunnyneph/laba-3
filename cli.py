import argparse

from calc import arrays, equation, integration, series, sorting, stats


def build_parser():
    """Готовит параметры и справку для всех команд."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Решение уравнений и обработка числовых рядов.",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command")

    solve = commands.add_parser(
        "solve", help="решение уравнения A*x^2 + B*x + C = 0", allow_abbrev=False
    )
    for name in ("a", "b", "c"):
        solve.add_argument(
            f"-{name}",
            type=int,
            help=f"целый коэффициент {name.upper()}, модуль до {equation.MAX_VALUE}",
        )

    stats_cmd = commands.add_parser(
        "stats", help="показатели числовой последовательности", allow_abbrev=False
    )
    stats_cmd.add_argument(
        "--input", help=f"файл с числами (до {stats.MAX_COUNT}); без файла читается stdin"
    )

    series_cmd = commands.add_parser(
        "series", help="сумма числового ряда", allow_abbrev=False
    )
    series_cmd.add_argument("--func", choices=series.SERIES, required=True, help="имя ряда")
    stop = series_cmd.add_mutually_exclusive_group(required=True)
    stop.add_argument("--terms", type=int, help=f"количество слагаемых от 1 до {series.MAX_TERMS}")
    stop.add_argument("--eps", type=float, help=f"точность больше 0 и не больше {series.MAX_EPS}")

    integrate = commands.add_parser(
        "integrate", help="интеграл методом левых прямоугольников", allow_abbrev=False
    )
    integrate.add_argument(
        "--func",
        choices=integration.FUNCTIONS,
        required=True,
        help="ratio на [0; 20] или root на (-5; 5)",
    )
    integrate.add_argument("--from", dest="start", type=float, required=True, help="нижний предел")
    integrate.add_argument("--to", dest="end", type=float, required=True, help="верхний предел")
    integrate.add_argument(
        "--steps", type=int, required=True, help=f"число прямоугольников от 1 до {integration.MAX_STEPS}"
    )

    fill = commands.add_parser(
        "fill", help="сгенерировать массив целых чисел", allow_abbrev=False
    )
    fill.add_argument(
        "-c", "--count", type=int, required=True, help=f"число элементов от 1 до {arrays.MAX_COUNT}"
    )
    fill.add_argument("--min", type=int, default=arrays.MIN_VALUE, help="нижняя граница значений")
    fill.add_argument("--max", type=int, default=arrays.MAX_VALUE, help="верхняя граница значений")
    fill.add_argument("--seed", type=int, help="начальное значение генератора")
    fill.add_argument("-o", "--output", help="файл для созданного массива")

    sort = commands.add_parser("sort", help="отсортировать массив", allow_abbrev=False)
    sort.add_argument("-m", "--method", choices=sorting.METHODS, required=True, help="название метода")
    sort.add_argument("--order", choices=("asc", "desc"), default="asc", help="направление сортировки")
    sort.add_argument("-i", "--input", help="файл с массивом")
    sort.add_argument("-o", "--output", help="файл для результата")

    search = commands.add_parser("search", help="двоичный поиск значения", allow_abbrev=False)
    search.add_argument(
        "-v", "--value", type=int, required=True, help=f"целое число, модуль до {arrays.MAX_SEARCH}"
    )
    search.add_argument("-i", "--input", help="файл с массивом по возрастанию")
    return parser


def normalize_float_options(argv):
    """Передаёт argparse отрицательные числа вида -1e-3 как часть параметра."""
    arguments = []
    words = iter(argv)
    for word in words:
        if word == "--":
            arguments.append(word)
            arguments.extend(words)
            break
        if word in ("--eps", "--from", "--to"):
            value = next(words, None)
            if value is not None:
                try:
                    float(value)
                except ValueError:
                    arguments.extend((word, value))
                else:
                    arguments.append(f"{word}={value}")
                continue
        arguments.append(word)
    return arguments
