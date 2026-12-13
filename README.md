# Сервис успеваемости студентов (FastAPI)

Индивидуальный проект по МДК.01.04 (вариант № 23): REST API на базе **FastAPI** и **Pydantic** для добавления оценок студентам, расчета среднего балла и формирования отчетов с сохранением данных в `grades.json`.

## Возможности
- Добавление оценки студенту с валидацией полей (`POST /grades`).
- Расчет среднего балла конкретного студента (`GET /students/{student_name}/average`).
- Формирование отчета по всем студентам (`GET /reports/students`).
- Формирование отчета по учебным группам (`GET /reports/groups`).

## Установка и запуск
1. Установите зависимости:

```bash
pip install fastapi uvicorn
```

2. Запустите сервер (при необходимости укажите свободный порт, например `8001`):

```bash
python -m uvicorn main:app --reload --port 8001
```

3. Откройте документацию Swagger UI в браузере:
`http://127.0.0.1:8001/docs`

## Проверка работы (скриншоты)

### 1. Добавление оценки (`POST /grades`)
![Запрос POST /grades](screenshots/01_post_grade.png)
![Ответ 201 на POST /grades](screenshots/02_post_grade.png)

### 2. Средний балл студента (`GET /students/{student_name}/average`)
![Средний балл студента](screenshots/03_post_grade.png)

### 3. Отчёт по студентам (`GET /reports/students`)
![Отчет по студентам](screenshots/04_post_grade.png)

### 4. Отчёт по группам (`GET /reports/groups`)
![Отчет по группам](screenshots/05_post_grade.png)
