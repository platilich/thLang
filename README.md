# Samo
### Сербский словарь для изучения и запоминания слов

---

## 📱 Интерфейс приложения

| Главная страница | Список слов |
|:---:|:---:|
| <img src="main_page.png" width=auto> | <img src="words_list.png" width=auto> |
| Главная страница с категориями для изучения. | Открытая категория со списом всех слов. |


---
## Установка

1. Скачайте репозиторий:
````
git clone https://github.com/platilich/samo
````

2. Перейдите в директорию с проектом:
```
cd samo
```

3. Установите зависимости:
```
pip install -r requirements.txt
```

4. Сгенерируйте и скопируйте hash:
```
openssl rand -base64 32
```

5. Откройте .env:
```
nano .env
```

6. Заполните .env:
```
SECRET_KEY=YOUR_SECRET_KEY
```

7. Выполните миграции
```
python manage.py migrate
```


8. Создайте запись администратора
```
python manage.py createsuperuser
```


9. Запустите проект:
```
python manage.py runserver
```


---
мобильной версии нет


---
Plat Ilich 2026