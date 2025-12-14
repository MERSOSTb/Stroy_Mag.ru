import os
import django
import sys
from django.contrib import admin
from .models import Blog
from django.db import models
from django.utils import timezone
from django.urls import reverse

# Добавляем путь к проекту
project_path = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'DjangoWebProject2.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@stroymag.ru',
        password='admin123'
    )
    print("✅ Администратор 'admin' создан успешно!")
    print("Логин: admin")
    print("Пароль: admin123") 
    print("Email: admin@stroymag.ru")
else:
    print("⚠️ Администратор 'admin' уже существует")

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'posted')
    list_filter = ('posted',)
    search_fields = ('title', 'summary', 'content')
    date_hierarchy = 'posted'
    
admin.site.register(Blog)

class Blog(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    summary = models.TextField(max_length=500, verbose_name="Краткое содержание")
    content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=timezone.now, verbose_name="Дата публикации")
    
    class Meta:
        verbose_name = "Статья блога"
        verbose_name_plural = "Статьи блога"
        ordering = ["-posted"]
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('blog_detail', kwargs={'pk': self.pk})