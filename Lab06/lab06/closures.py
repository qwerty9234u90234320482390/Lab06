"""Замикання для логування та підрахунку викликів."""
from collections.abc import Callable
import logging

def make_logger(prefix: str, sink: Callable[[str], None] | None = None) -> Callable[[str], None]:
    """Створює логер, що зберігає prefix у замиканні."""
    target = sink if sink is not None else logging.getLogger(__name__).info
    def log(message: str) -> None:
        target(f"[{prefix}] {message}")
    return log

def make_call_counter(start: int = 0) -> tuple[Callable[[], int], Callable[[], int]]:
    """Повертає increment/current зі спільним станом closure."""
    value = start
    def increment() -> int:
        nonlocal value
        value += 1
        return value
    def current() -> int:
        return value
    return increment, current
