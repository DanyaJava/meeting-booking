# Meeting Rooms — бронирование переговорных

Python 3.12, стандартный HTTPServer, JSON, pytest, Playwright, Ruff, Radon.

## Запуск (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
python app.py
```

Открыть http://127.0.0.1:8000. Комнаты Small/Medium/Large/Board: 4/8/12/20 человек,
2000/3500/5000/8000 тенге в час. Скидка 10% от 4 часов. Работа 09–18.
Пересечение активных броней запрещено, соседние интервалы разрешены.

## Проверки

```powershell
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
python scripts/install_hooks.py
```

## Метрики

| Метрика (только модули приложения) | v1 | v2 |
|---|---:|---:|
| Ruff | измерить | измерить |
| Максимальная сложность Radon | измерить | измерить |
| Python-модули | 1 | 7 |
| Модульные тесты | 0 | 20 |
| E2E | 0 | 2 |

Замер: `git worktree add --detach ../legacy-v1 v1`, затем
`python scripts/metrics.py ../legacy-v1` и `python scripts/metrics.py .`.
Ruff и Radon не были доступны в среде сборки; числа не выдуманы.

## Архитектура и защита

v1: функция create длиннее 50 строк, четыре ветки тарифов, повтор проверки вместимости,
магические числа, изменяемый аргумент в unused, файлы без with, нет типов,
глобальный путь к файлу. v2: dataclass Room/Booking, словарь тарифов вместо if/elif,
валидация отдельно, Repository отвечает за JSON, BookingService — за бизнес-логику,
Handler — за HTTP. Старый интерфейс create/cancel/load сохранён для тестов.
Для учебного однопроцессного сервера JSON достаточно; для production нужна БД и транзакции.

## GitHub

Локальная история содержит v1 и три тематические ветки с merge-коммитами.
Настоящие Issues и PR необходимо создать в своём GitHub — см. GITHUB.md.
Перед публикацией выполните `python -m ruff check . --fix`, `python -m ruff format .`,
затем проверки и замер метрик. Для демонстрации хука добавьте в app.py `import unknown_unused`,
попробуйте коммит, покажите отказ, затем удалите строку.

## Vercel (демонстрационный режим)

После публикации всех PR импортируйте репозиторий в Vercel: Add New → Project → Import.
Framework Preset: Other, Root Directory: корень проекта, Deploy. Адаптер Flask находится
в api/index.py. На Vercel JSON хранится в /tmp: данные временные, не гарантируется
сохранение между запросами к разным экземплярам. Для постоянного хранения и защиты
от конкурентных бронирований необходима внешняя транзакционная БД. Локально JSON
сохраняется на диске. Деплой не проверен в облаке.

## Обновление ROOM
Публичная главная страница, регистрация, вход и личные бронирования. Запуск: `python app.py`. Время выбирается из допустимых интервалов. Локально аккаунты сохраняются в SQLite, пароли хешируются. На Vercel файловое хранилище в /tmp временное: для постоянных аккаунтов и бронирований нужна внешняя БД; задайте SECRET_KEY в настройках окружения. Это демонстрационная версия, не production. После публикации предыдущих PR создайте Issue и PR feature/portal → main. Новые браузерные проверки требуют запуска на вашей машине.
