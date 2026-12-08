from django.contrib.auth import get_user_model
from django.db import models

from core.models import PublishedModel

User = get_user_model()


class Category(PublishedModel):
    title = models.CharField('Название', max_length=256)
    description = models.TextField('Краткое описание')
    slug = models.SlugField(
        'URL-идентификатор', unique=True,
        help_text='URL-идентификатор страницы для URL; разрешены символы '
                  'латиницы, цифры, дефис и подчёркивание.',
    )

    class Meta:
        verbose_name = 'раздел'
        verbose_name_plural = 'Разделы'

    def __str__(self):
        return self.title


class Location(PublishedModel):
    name = models.CharField('Название локации', max_length=256)

    class Meta:
        verbose_name = 'локация'
        verbose_name_plural = 'Локации'

    def __str__(self):
        return self.name


class Post(PublishedModel):
    title = models.CharField('Название', max_length=256)
    text = models.TextField('Содержание')
    pub_date = models.DateTimeField(
        'Время публикации',
        help_text='Если установить дату и время в будущем — '
                  'можно делать отложенные публикации.',
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name='Автор',
    )
    location = models.ForeignKey(
        Location, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name='Локация',
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True,
        verbose_name='Раздел',
    )

    image = models.ImageField('Изображение', upload_to='post_images', blank=True)

    class Meta:
        verbose_name = 'запись'
        verbose_name_plural = 'Записи'
        ordering = ('-pub_date',)

    def __str__(self):
        return self.title


class Comment(models.Model):
    text = models.TextField('Содержание комментария')
    post = models.ForeignKey(Post, on_delete=models.CASCADE,
                             related_name='comments')
    author = models.ForeignKey(User,
                               on_delete=models.CASCADE)
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)

    class Meta:
        ordering = ('created_at', 'pk')
        verbose_name = 'комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return self.text[:50]
