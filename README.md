# Сайт фонда

Сайт на Django. Локальный запуск в Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/.

## Публикация на Render

В корне проекта настроен Blueprint `render.yaml`: веб-сервис Django, PostgreSQL, сбор статики через WhiteNoise и постоянный диск для загруженных документов и их предпросмотров.

1. Закоммитьте и отправьте проект в GitHub/GitLab.
2. В Render выберите **New → Blueprint**, подключите репозиторий и примените `render.yaml`.
3. После первого деплоя создайте администратора через Shell сервиса:

   ```sh
   python manage.py createsuperuser
   ```

Файлы на постоянном диске доступны приложению по `/var/data`. Диск Render привязан к одному экземпляру сервиса и отключает zero-downtime deploys. PostgreSQL — отдельное хранилище данных; локальная SQLite-база и файлы из папок `media`, `private_files` и `previews` в Git не отправляются. Перед публикацией загрузите нужные документы через Django Admin или отдельно перенесите существующие данные и файлы.

Локально используется SQLite и `DEBUG=True`. В Render `SECRET_KEY` генерируется автоматически, `DEBUG=False`, миграции запускаются перед стартом веб-сервера.
