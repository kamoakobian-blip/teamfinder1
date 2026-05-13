# Team Finder - Вариант 1

## Запуск проекта

1. Создайте виртуальное окружение:
   python -m venv venv
   venv\Scripts\activate

2. Установите зависимости:
   pip install -r requirements.txt

3. Выполните миграции:
   python manage.py migrate

4. Создайте суперпользователя:
   python manage.py createsuperuser

5. Запустите сервер:
   python manage.py runserver

## Функционал
- Добавление/удаление проектов в избранное
- Страница избранного /favorites/
- Фильтрация пользователей на /users/list/
