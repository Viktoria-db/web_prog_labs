# Лабораторная работа 8 — Nginx reverse proxy и безопасность

Эта работа выполнена в общем учебном FastAPI-проекте из корня репозитория. Ниже перечислены файлы, относящиеся к теме работы. Их копии находятся рядом для удобной сдачи и просмотра.

## Что сделано

- Nginx работает как reverse proxy; добавлены security headers, ограничение доступа к чужим задачам и параметризованные запросы SQLAlchemy.

## Файлы работы

- `nginx.conf` — копия `nginx/nginx.conf`
- `Dockerfile` — копия `Dockerfile`
- `docker-compose.yml` — копия `docker-compose.yml`
- `dependencies.py` — копия `app/dependencies.py`

## Проверка

Из корня проекта установите зависимости и запустите:

```bash
pip install -e ".[test]"
pytest --cov=app
```

Для лабораторных 1 и 8 можно дополнительно использовать `docker compose up --build`. Документация API открывается на `/docs`.
