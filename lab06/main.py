"""Точка входу лабораторної роботи №6, варіант 11."""

from __future__ import annotations

import sys
from pathlib import Path

# Дозволяє запускати файл як модуль і безпосередньо з каталогу lab06.
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from lab06.app import main


def run() -> None:
    """Запускає демонстрацію замикань і декораторів."""
    main()


if __name__ == "__main__":
    run()
