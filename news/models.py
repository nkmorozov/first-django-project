from django.db import models
from django.db.models import CharField

class Articles(models.Model):
    title = models.CharField('Название', max_length=50)
    anons = models.CharField('Анонс', max_length=250)
    full_text = models.TextField('Статья')
    date = models.DateTimeField('Дата публикации')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return f'/news/{self.id}'


    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'


# запуск сервера: python3 manage.py runserver
# переход в другую папку: cd ...
# создание миграций: python3 manage.py makemigrations
# провести миграцию: python3 manage.py migrate
# регистрация в админке: python3 manage.py createsuperuser - name: admin, password: nkmorozov06