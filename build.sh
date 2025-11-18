#!/bin/bash

echo "=== Создание виртуального окружения ==="
python3 -m venv env
source env/bin/activate

echo "=== Установка зависимостей ==="
pip install --upgrade pip
pip install -r r.txt

echo "=== Применение миграций ==="
python3 manage.py makemigrations
python3 manage.py migrate

echo "=== Сборка статических файлов ==="
python3 manage.py collectstatic --noinput

echo "=== Сборка завершена ==="
