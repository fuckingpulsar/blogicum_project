from django.db import models


class PublishedModel(models.Model):
    is_published = models.BooleanField(
        'Активно', default=True,
        help_text='Отключите отметку, чтобы запись не отображалась.',
    )
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)

    class Meta:
        abstract = True
