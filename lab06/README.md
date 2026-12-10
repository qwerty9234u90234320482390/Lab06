# Лабораторна робота №6 — Варіант 11
**Тема:** Логування викликів функцій.

Реалізовано `make_logger(prefix)`, параметризований `@logged(level)` та `@timed`. Логуються ім'я функції, аргументи, результат або виняток. Логер передається як залежність; прямий `print` у декораторах не використовується.

## Структура
- `lab06/closures.py` — замикання логера та лічильника зі станом `nonlocal`.
- `lab06/decorators.py` — декоратори з `functools.wraps`, `ParamSpec`, `TypeVar`.
- `lab06/app.py` — демонстрація.
- `tests/` — pytest-тести.
- `report/report.pdf` — звіт за наданим шаблоном.

## Запуск
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m lab06.app
pytest -q
```
## Якість коду
```bash
black --check lab06 tests
ruff check lab06 tests
mypy lab06
```
