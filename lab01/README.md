# Лабораторная работа 1 — Настройка окружения и первый HTTP-сервер

Эта работа выполнена в общем учебном FastAPI-проекте из корня репозитория. Ниже перечислены файлы, относящиеся к теме работы. Их копии находятся рядом для удобной сдачи и просмотра.

## Что сделано

- Настроены Python-окружение, Uvicorn, Dockerfile, Docker Compose и health endpoint `GET /api/v1/health`.

## Файлы работы

- `Dockerfile` — копия `Dockerfile`
- `docker-compose.yml` — копия `docker-compose.yml`
- `main.py` — копия `app/main.py`

## Проверка

Из корня проекта установите зависимости и запустите:

```bash
pip install -e ".[test]"
pytest --cov=app
```

Для лабораторных 1 и 8 можно дополнительно использовать `docker compose up --build`. Документация API открывается на `/docs`.
