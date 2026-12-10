"""Демонстрація лабораторної роботи №6, варіант 11."""
from lab06.closures import make_call_counter, make_logger
from lab06.decorators import logged, timed

def main() -> None:
    events: list[str] = []
    logger = make_logger("APP", events.append)
    increment, current = make_call_counter()
    @timed("calculate_total", logger=logger)
    @logged("INFO", logger=logger)
    def calculate_total(price: float, quantity: int) -> float:
        """Обчислює загальну вартість."""
        increment()
        return price * quantity
    result = calculate_total(19.5, 4)
    print(f"Результат: {result:.2f}")
    print(f"Кількість викликів: {current()}")
    print("Журнал подій:")
    for event in events:
        print(event)

if __name__ == "__main__":
    main()
