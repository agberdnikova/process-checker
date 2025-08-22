# Process Checker

Программа для проверки PID процессов на простоту.

## Возможности
- Собирает список процессов в системе.
- Проверяет, является ли PID простым числом.
- Сохраняет результат в JSON.
- Может проверить готовый JSON-файл на ошибки.

## Установка и запуск

### 1. Собрать Docker-образ
```bash
docker build -t process-checker .
```

### 2. Сгенерировать JSON со всеми процессами
```bash
docker run --rm -e MODE=generate -e PROCESS_FILTER=".*" -v $(pwd):/app process-checker
```
После запуска появится файл `processes.json`.

### 3. Проверить JSON-файл
```bash
docker run --rm -e MODE=check -v $(pwd):/app process-checker
```

## Фильтрация процессов
Можно задать регулярное выражение для фильтрации процессов по имени:
```bash
docker run --rm -e MODE=generate -e PROCESS_FILTER="chrome" -v $(pwd):/app process-checker
```

## Переменные окружения
- `MODE` — режим работы (`generate` или `check`).
- `PROCESS_FILTER` — RegExp фильтр по имени процесса (по умолчанию `.*`).
