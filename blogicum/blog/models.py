from django.urls import reverse

from django.utils import timezone
from django.contrib.auth import get_user_model
from django.db import models

from .constants import (
    MAX_LENGTH_LOCATION_NAME,
    MAX_LENGTH_CATEGORY_TITLE,
    MAX_LENGTH_POST_TITLE,
    HELP_TEXT_CATEGORY_SLUG,
    HELP_TEXT_PUBLISHED,
    HELP_TEXT_PUB_DATE,
)


User = get_user_model()


class BaseModel(models.Model):
    is_published = models.BooleanField(
        default=True,
        verbose_name='Опубликовано',
        help_text=HELP_TEXT_PUBLISHED
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Добавлено'
    )

    def short_str(self, field: str, max_len: int = 50) -> str:
        """
        Возвращает укороченное строковое значение указанного поля модели.

        Если длина строки превышает `max_len`,
        обрезает её и добавляет многоточие (...).

        `field (str)`: Название поля модели, значение которого нужно
        обработать.

        `max_len (int, optional)`: Максимальная длина возвращаемой строки.
        По умолчанию `50`.
        """
        value = getattr(self, field)
        if len(value) > max_len:
            return f'{value[:max_len]}...'
        return value

    class Meta:
        abstract = True


class Location(BaseModel):
    name = models.CharField(
        max_length=MAX_LENGTH_LOCATION_NAME,
        verbose_name='Название места'
    )

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        return self.short_str('name')


class Category(BaseModel):
    title = models.CharField(
        max_length=MAX_LENGTH_CATEGORY_TITLE,
        verbose_name='Заголовок'
    )
    description = models.TextField(verbose_name='Описание')
    slug = models.SlugField(
        unique=True,
        verbose_name='Идентификатор',
        help_text=HELP_TEXT_CATEGORY_SLUG,
    )

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.short_str('title')


class Post(BaseModel):
    title = models.CharField(
        max_length=MAX_LENGTH_POST_TITLE,
        verbose_name='Заголовок'
    )
    text = models.TextField(verbose_name='Текст')
    pub_date = models.DateTimeField(
        verbose_name='Дата и время публикации',
        help_text=HELP_TEXT_PUB_DATE,
        blank=True,
        default=timezone.now,
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор публикации'
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Местоположение'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Категория'
    )
    image = models.ImageField('Фото',upload_to='posts/', blank=True)

    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'pk': self.pk})
    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
        ordering = ('-pub_date',)
        default_related_name = 'posts'

    def __str__(self):
        return self.short_str('title')

class Congratulation(models.Model):
    text = models.TextField()
    post = models.ForeignKey(
        Post,
        on_delete = models.CASCADE,
        related_name='congratulations',
    )
    created_at = models.DateTimeField(auto_now_add = True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        ordering = ('created_at',)