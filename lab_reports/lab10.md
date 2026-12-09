# Лабораторная 10 — Redis и фоновые задачи

Celery настроен через Redis broker/backend. Задачи `send_welcome_email` и `rebuild_cache` запускаются worker-контейнером и не блокируют HTTP-процесс.
