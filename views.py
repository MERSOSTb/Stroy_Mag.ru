from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Blog, Comment, Feedback
from .forms import BlogForm, AnketaForm, BlogCommentForm
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

def register(request):
    """Регистрация нового пользователя"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, f'Аккаунт создан для {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = UserCreationForm()
    
    return render(request, 'app/register.html', {'form': form})
@login_required
def profile(request):
    """Страница профиля пользователя"""
    return render(request, 'app/profile.html', {'user': request.user})

def index(request):
    """Главная страница"""
    return render(request, 'app/index.html')

def about(request):
    """Страница о компании"""
    return render(request, 'app/about.html')

def links(request):
    """Страница с полезными ссылками"""
    return render(request, 'app/links.html')

def contact(request):
    """Страница контактов"""
    return render(request, 'app/contact.html')

def catalog(request):
    """Каталог товаров"""
    return render(request, 'app/catalog.html')

def delivery(request):
    """Доставка и оплата"""
    return render(request, 'app/delivery.html')

def blog(request):
    """Список статей блога"""
    posts = Blog.objects.all()
    return render(request, 'app/blog.html', {'posts': posts})

def blogpost(request, parametr):
    """Отдельная статья блога"""
    post_1 = get_object_or_404(Blog, id=parametr)
    comments = Comment.objects.filter(post=post_1)
    
    if request.method == "POST":
        form = BlogCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = post_1
            comment.save()
            return redirect('blogpost', parametr=post_1.id)
    else:
        form = BlogCommentForm()
    
    return render(request, 'app/blogpost.html', {
        'post_1': post_1, 
        'comments': comments, 
        'form': form
    })

def newpost(request):
    """Добавление новой статьи (только для администратора)"""
    if not request.user.is_superuser:
        return redirect('home')
    
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('blog')
    else:
        form = BlogForm()
    
    return render(request, 'app/newpost.html', {'form': form})

def videopost(request):
    """Страница с видео"""
    return render(request, 'app/videopost.html')

def anketa(request):
    """Анкета пользователя"""
    if request.method == 'POST':
        form = AnketaForm(request.POST)
        if form.is_valid():
            # Словари для отображения выбранных значений
            gender_dict = {'1': 'Мужской', '2': 'Женский'}
            internet_dict = {
                '1': 'Каждый день',
                '2': 'Несколько раз в день', 
                '3': 'Несколько раз в неделю',
                '4': 'Несколько раз в месяц',
            }
            
            data = {
                'name': form.cleaned_data['name'],
                'city': form.cleaned_data['city'],
                'job': form.cleaned_data['job'],
                'gender': gender_dict.get(form.cleaned_data['gender'], ''),
                'internet': internet_dict.get(form.cleaned_data['internet'], ''),
                'email': form.cleaned_data['email'],
                'notice': 'Да' if form.cleaned_data['notice'] else 'Нет',
                'message': form.cleaned_data['message'],
            }
            return render(request, 'app/anketa.html', {'data': data})
    else:
        form = AnketaForm()
    
    return render(request, 'app/anketa.html', {'form': form})