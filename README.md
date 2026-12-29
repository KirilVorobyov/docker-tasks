# Docker: завдання 2 і 3

| Каталог | Застосунок | Порт |
|---|---|---|
| `task2-lifedays` | LifeDays (Flask + Gunicorn) | 8000 |
| `task3-nature` | випадкове фото тварини або природи (Flask) | 5000 |

## Локальний запуск

```bash
docker build -t lifedays:1.0 task2-lifedays
docker run -d --name lifedays -p 8080:8000 lifedays:1.0

docker build -t nature-app:1.0 task3-nature
docker run -d --name nature -p 5000:5000 nature-app:1.0
```

Відкрийте `http://IP_ВМ:8080` та `http://IP_ВМ:5000` (на тій самій машині: `localhost`).

## Публікація в Docker Hub

Варіант A, з машини з Docker:

```bash
docker login
python3 publish.py DOCKERHUB_USER
```

Якщо Docker вимагає `sudo`, виконайте обидві команди через `sudo`.

Варіант B, через GitHub Actions: додайте в *Settings → Secrets and variables → Actions* секрети `DOCKERHUB_USERNAME` і `DOCKERHUB_TOKEN`, потім запустіть workflow `docker`.

## Посилання на образи (додати після публікації)

## Docker Hub

### Завдання 2 — Lifedays
https://hub.docker.com/r/KirilVorobyov/lifedays

### Завдання 3 — Nature App
https://hub.docker.com/r/KirilVorobyov/nature-app

