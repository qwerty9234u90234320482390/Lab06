"""Параметризовані декоратори логування та таймінгу."""
from __future__ import annotations
import functools
import logging
import time
from collections.abc import Callable
from typing import ParamSpec, TypeVar
P = ParamSpec("P")
R = TypeVar("R")
Logger = Callable[[str], None]

def logged(level: str = "INFO", *, logger: Logger | None = None) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Логує назву, аргументи, результат або виняток функції."""
    emit = logger if logger is not None else logging.getLogger(__name__).info
    tag = level.upper()
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            emit(f"[{tag}] {func.__name__} called args={args!r}, kwargs={kwargs!r}")
            try:
                result = func(*args, **kwargs)
            except Exception as exc:
                emit(f"[{tag}] {func.__name__} raised {type(exc).__name__}: {exc}")
                raise
            emit(f"[{tag}] {func.__name__} returned {result!r}")
            return result
        return wrapper
    return decorator

def timed(label: str | None = None, *, unit: str = "ms", logger: Logger | None = None,
          clock: Callable[[], float] = time.perf_counter) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Вимірює час виконання; clock і logger ін'єктуються."""
    factors = {"s": 1.0, "ms": 1000.0, "us": 1000000.0}
    if unit not in factors:
        raise ValueError("unit має бути 's', 'ms' або 'us'")
    emit = logger if logger is not None else logging.getLogger(__name__).info
    factor = factors[unit]
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        name = label or func.__name__
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            started = clock()
            try:
                return func(*args, **kwargs)
            finally:
                emit(f"[timed] {name} took {(clock() - started) * factor:.3f} {unit}")
        return wrapper
    return decorator
