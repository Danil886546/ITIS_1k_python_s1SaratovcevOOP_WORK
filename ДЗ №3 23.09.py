def calculate_triangle_rows(base: int) -> list[str]:
    """Вычисляет и возвращает список строк равнобедренного треугольника."""
    height = (base + 1) // 2
    triangle_rows = []
    for i in range(height):
        spaces = height - i - 1
        stars = 2 * i + 1
        triangle_rows.append(" " * spaces + "*" * stars)
    return triangle_rows


# --- пункт 2: Функция stats ---

def stats(*numbers: float) -> tuple[float, float, float] | None:
    """Вычисляет минимум, максимум и среднее арифметическое без min, max, sum[span_3](start_span)[span_3](end_span)."""
    if not numbers:
        return None

    minimum = numbers[0]
    maximum = numbers[0]
    total = 0.0
    count = 0

    for num in numbers:
        if num < minimum:
            minimum = num
        if num > maximum:
            maximum = num
        total += num
        count += 1

    average = total / count
    return (minimum, maximum, average)


# --- пункт 3: Функция clamp ---

def clamp(x: float, low: float = 0.0, high: float = 100.0) -> float:
    """Зажимает число x в указанный диапазон от low до high[span_4](start_span)[span_4](end_span)."""
    if x < low:
        return low
    elif x > high:
        return high
    return x


# пункт 4  Функция print_table

def print_table(rows: list[list], sep: str = " | ", header: list[str] | None = None) -> None:
    """Печатает таблицу, выравнивая каждый столбец по самому длинному значению[span_5](start_span)[span_5](end_span)."""
    if not rows and not header:
        return

    all_data = []
    if header:
        all_data.append(header)
    all_data.extend(rows)

    num_cols = max(len(row) for row in all_data)
    col_widths = [0] * num_cols

    for row in all_data:
        for i, val in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(val)))

    def format_row(row: list) -> str:
        formatted_cells = [str(val).ljust(col_widths[i]) for i, val in enumerate(row)]
        return sep.join(formatted_cells)

    if header:
        print(format_row(header))
        separator = ["-" * width for width in col_widths]
        print(sep.join(separator))

    for row in rows:
        print(format_row(row))


#  главная функция main() для ввода и вывода

def main() -> None:

    print("=== Задание 1: Треугольник ===")
    try:
        base = int(input("Введите основание треугольника: "))
    except ValueError:
        print("Ошибка: введено не целое число!")
        return

    if base % 2 == 0:
        print(f"Чётное основание увеличено до {base + 1} для симметрии.")
        base += 1

    if base <= 0:
        print("Основание должно быть больше нуля!")
        return

    triangle_rows = calculate_triangle_rows(base)
    print("\nРезультат:")
    for row in triangle_rows:
        print(row)

    print("\n" + "=" * 35 + "\n")

    # Примеры работы остальных функций из ТЗ
    print("=== Демонстрация stats ===")
    print(f"stats(10, 2, 5, 20) -> {stats(10, 2, 5, 20)}")

    print("\n=== Демонстрация clamp ===")
    print(f"clamp(150) -> {clamp(150)}")
    print(f"clamp(-5) -> {clamp(-5)}")
    print(f"clamp(5, 1, 3) -> {clamp(5, 1, 3)}")

    print("\n=== Демонстрация print_table ===")
    sample_header = ["Имя", "Баллы", "Предмет"]
    sample_rows = [
        ["Алексей", 95, "Математика"],
        ["Иван", 88, "Физика"],
        ["Мария", 100, "Информатика"]
    ]
    print_table(sample_rows, header=sample_header)


if __name__ == '__main__':
    main()
