# CI/CD pipeline

A small HTTP service with unit tests and a GitHub Actions pipeline. The pipeline tests the code, builds the image, checks the running container and uploads the image as an artifact.

```bash
python3 -m unittest -v
docker build -t health-api:ci .
docker save health-api:ci -o image.tar
bash deploy.sh image.tar
```

Download the artifact from a successful Actions run to deploy it manually on a Docker host. This is a local deployment example, not a production release pipeline.

## Русский

Учебный пайплайн: тесты, сборка Docker-образа, smoke test и сохранение артефакта. Скрипт deploy.sh запускает образ на тестовом сервере. Автоматический деплой на внешний сервер не настроен.
