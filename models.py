from django.db import models
from django.utils import timezone
from django.contrib import admin
from django.urls import reverse
from django.contrib.auth.models import User

class Blog(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    summary = models.TextField(max_length=500, verbose_name="Краткое содержание")
    content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=timezone.now, db_index=True, verbose_name="Опубликована")
    image = models.ImageField(upload_to='blog/', blank=True, null=True, verbose_name="Изображение")
    
    class Meta:
        verbose_name = "Статья блога"
        verbose_name_plural = "Статьи блога"
        ordering = ["-posted"]
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('blogpost', kwargs={'parametr': self.pk})

class Comment(models.Model):
    """Модель комментариев к статьям блога"""
    post = models.ForeignKey('Blog', on_delete=models.CASCADE, verbose_name="Статья")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    text = models.TextField(verbose_name="Текст комментария")
    date = models.DateTimeField(default=timezone.now, verbose_name="Дата комментария")
    
    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ["-date"]
    
    def __str__(self):
        return f"Комментарий {self.author} к статье {self.post.title}"

class Feedback(models.Model):
    """Модель для обратной связи"""
    name = models.CharField(max_length=100, verbose_name="Имя")
    email = models.EmailField(verbose_name="Email")
    subject = models.CharField(max_length=200, verbose_name="Тема")
    message = models.TextField(verbose_name="Сообщение")
    created_date = models.DateTimeField(default=timezone.now, verbose_name="Дата отправки")
    is_processed = models.BooleanField(default=False, verbose_name="Обработано")
    
    RATING_CHOICES = [
        ('5', 'Отлично'),
        ('4', 'Хорошо'),
        ('3', 'Удовлетворительно'),
        ('2', 'Плохо'),
        ('1', 'Очень плохо'),
    ]
    
    rating = models.CharField(
        max_length=1,
        choices=RATING_CHOICES,
        default='5',
        verbose_name="Оценка сайта"
    )
    
    LIKED_FEATURES_CHOICES = [
        ('design', 'Дизайн сайта'),
        ('usability', 'Удобство использования'),
        ('products', 'Ассортимент товаров'),
        ('prices', 'Цены'),
        ('delivery', 'Условия доставки'),
        ('support', 'Работа поддержки'),
    ]
    
    liked_features = models.CharField(
        max_length=500,
        blank=True,
        verbose_name="Понравившиеся особенности"
    )
    
    DISCOVERY_CHOICES = [
        ('search', 'Поисковая система (Google, Yandex)'),
        ('friend', 'От друзей/знакомых'),
        ('social', 'Социальные сети'),
        ('ad', 'Реклама'),
        ('other', 'Другое'),
    ]
    
    discovery = models.CharField(
        max_length=20,
        choices=DISCOVERY_CHOICES,
        default='search',
        verbose_name="Как узнали о сайте"
    )
    
    suggestions = models.TextField(
        blank=True,
        verbose_name="Пожелания и предложения"
    )
    
    agree = models.BooleanField(
        default=False,
        verbose_name="Согласие на обработку данных"
    )
    
    class Meta:
        verbose_name = "Обратная связь"
        verbose_name_plural = "Обратные связи"
        ordering = ["-created_date"]
    
    def __str__(self):
        return f"Обратная связь от {self.name} - {self.subject}"

# Регистрация моделей в административном разделе
admin.site.register(Blog)
admin.site.register(Comment)
admin.site.register(Feedback)