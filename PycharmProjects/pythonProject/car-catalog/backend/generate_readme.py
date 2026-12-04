import os
from datetime import datetime
from pathlib import Path


def get_project_structure(root_dir: str, exclude_dirs: list) -> str:
    """Рекурсивно собирает структуру проекта"""
    structure = []
    root = Path(root_dir)

    def _build_tree(path: Path, prefix: str, depth: int):
        if depth > 3:
            return
        items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))
        items = [item for item in items if item.name not in exclude_dirs and not item.name.startswith('.')]

        for i, item in enumerate(items):
            is_last = i == len(items) - 1
            connector = "└── " if is_last else "├── "
            structure.append(f"{prefix}{connector}{item.name}")

            if item.is_dir():
                extension = "    " if is_last else "│   "
                _build_tree(item, prefix + extension, depth + 1)

    _build_tree(root, "", 0)
    return "\n".join(structure)


def count_lines(directory: str, extensions: list) -> int:
    """Считает количество строк кода"""
    total = 0
    for root, _, files in os.walk(directory):
        if 'venv' in root or '__pycache__' in root:
            continue
        for file in files:
            if any(file.endswith(ext) for ext in extensions):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        total += sum(1 for _ in f)
                except:
                    pass
    return total


def generate_readme():
    """Генерирует README.md"""

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Собираем метаданные
    python_lines = count_lines(project_root, ['.py'])
    docker_files = len([f for f in os.listdir(project_root) if 'Dockerfile' in f])
    test_files = len([f for f in Path(project_root).rglob('test_*.py') if 'venv' not in str(f)])

    structure = get_project_structure(project_root, ['venv', '__pycache__', '.idea', '.vscode', 'wheels', 'exports'])

    readme_content = (
        "# Car Catalog — Каталог Автомобильного Салона\n\n"
        f"> **Автоматически сгенерировано:** {datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        f"> **Строк кода:** {python_lines} | **Тестовых файлов:** {test_files} | **Docker-файлов:** {docker_files}\n\n"
        "## Описание\n\n"
        "Десктопное приложение для управления каталогом автомобилей автосалона. Реализовано на Python с использованием **FastAPI** (backend) и **CustomTkinter** (frontend).\n\n"
        "### Ключевые возможности\n\n"
        "- Полный CRUD для автомобилей (создание, чтение, обновление, удаление)\n"
        "- Валидация VIN-кода (регулярные выражения)\n"
        "- Калькулятор скидок (паттерн Strategy)\n"
        "- Экспорт каталога в JSON, XML, Binary\n"
        "- Двухъязычный интерфейс (RU/EN)\n"
        "- Смена статуса автомобиля (В наличии / Продано)\n"
        "- Docker-контейнеризация backend\n"
        "- Логирование действий\n"
        "- Unit-тестирование (pytest)\n\n"
        "## Технологии\n\n"
        "| Компонент | Технологии |\n"
        "|-----------|------------|\n"
        "| **Backend** | Python 3.14, FastAPI, SQLAlchemy, SQLite, Uvicorn |\n"
        "| **Frontend** | Python 3.12, CustomTkinter, Tkinter, Requests, Pillow |\n"
        "| **Тестирование** | pytest, FastAPI TestClient |\n"
        "| **Контейнеризация** | Docker, Docker Compose |\n"
        "| **Сериализация** | JSON, XML, Pickle |\n"
        "| **Локализация** | Собственная i18n-система (RU/EN) |\n\n"
        "## Структура проекта\n\n"
        "```\n"
        f"{structure}\n"
        "```\n\n"
        "## Установка и запуск\n\n"
        "### Локальный запуск\n\n"
        "**Backend:**\n"
        "```bash\n"
        "cd backend\n"
        "python -m venv venv\n"
        "source venv/bin/activate  # macOS/Linux\n"
        "pip install -r requirements.txt\n"
        "uvicorn app.main:app --host 127.0.0.1 --port 8000\n"
        "```\n\n"
        "**Frontend:**\n"
        "```bash\n"
        "cd frontend\n"
        "python -m venv venv\n"
        "source venv/bin/activate\n"
        "pip install customtkinter requests Pillow\n"
        "python main.py\n"
        "```\n\n"
        "### Docker\n\n"
        "```bash\n"
        "docker-compose up -d\n"
        "```\n\n"
        "Swagger API: http://localhost:8000/docs\n\n"
        "## Тестирование\n\n"
        "```bash\n"
        "cd backend\n"
        "pytest tests/ -v\n"
        "```\n\n"
        "### Покрытие тестами\n\n"
        "- **Валидация VIN** (регулярные выражения)\n"
        "- **Модели автомобилей** (наследование, паттерн Strategy)\n"
        "- **API эндпоинты** (CRUD операции)\n"
        "- **Сериализация** (JSON, XML, Binary)\n"
        "- **Локализация** (RU/EN)\n\n"
        "## API Endpoints\n\n"
        "| Метод | Endpoint | Описание |\n"
        "|-------|----------|----------|\n"
        "| GET | `/api/vehicles/` | Получить список автомобилей |\n"
        "| POST | `/api/vehicles/` | Создать автомобиль |\n"
        "| GET | `/api/vehicles/{id}` | Получить автомобиль по ID |\n"
        "| PUT | `/api/vehicles/{id}` | Обновить автомобиль |\n"
        "| DELETE | `/api/vehicles/{id}` | Удалить автомобиль |\n"
        "| PATCH | `/api/vehicles/{id}/status` | Сменить статус |\n"
        "| POST | `/api/vehicles/{id}/calculate-discount` | Рассчитать скидку |\n"
        "| GET | `/api/vehicles/export/json` | Экспорт в JSON |\n"
        "| GET | `/api/vehicles/export/xml` | Экспорт в XML |\n"
        "| GET | `/api/vehicles/export/binary` | Экспорт в Binary |\n\n"
        "## Реализованные требования задания\n\n"
        "1. **Git** — репозиторий с ветками main/develop\n"
        "2. **ООП и паттерны** — наследование Vehicle→Sedan/SUV/Truck, паттерн Strategy для скидок\n"
        "3. **Документация** — Swagger/OpenAPI\n"
        "4. **Ресурсы** — логотип, иконки\n"
        "5. **Пользовательская библиотека** — `utils/validator.py`\n"
        "6. **Журналирование** — `app/logs/app.log`\n"
        "7. **Сериализация** — JSON, XML, Binary\n"
        "8. **Локализация** — RU/EN\n"
        "9. **Регулярные выражения** — валидация VIN, телефона, email\n"
        "10. **Docker** — контейнеризация backend\n\n"
        "## Автор\n\n"
        "**Рубченя Арина Сергеевна**\n"
        "Группа: 10701124\n"
        "Университет: БНТУ, ФИТР, ПИИТ\n"
        "Год: 2025\n\n"
        "## Лицензия\n\n"
        "MIT License\n"
    )
    # Сохраняем README в корень проекта
    readme_path = os.path.join(project_root, 'README.md')
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(readme_content)

    print(f"README.md успешно сгенерирован: {readme_path}")
    print("Статистика:")
    print(f"   - Строк кода Python: {python_lines}")
    print(f"   - Тестовых файлов: {test_files}")
    print(f"   - Docker-файлов: {docker_files}")


if __name__ == "__main__":
    generate_readme()