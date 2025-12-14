from django import forms
from django.core.validators import MinLengthValidator, EmailValidator
from .models import Blog, Comment, Feedback

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'summary', 'image', 'content')
        labels = {
            'title': 'Заголовок статьи',
            'summary': 'Краткое содержание', 
            'image': 'Изображение',
            'content': 'Полное содержание'
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'summary': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
        }

class AnketaForm(forms.Form):
    # Однострочные текстовые поля
    name = forms.CharField(
        label='Ваше имя',
        min_length=2,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите ваше имя'
        })
    )
    
    city = forms.CharField(
        label='Город',
        min_length=2,
        max_length=50,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'В каком городе вы проживаете?'
        })
    )
    
    job = forms.CharField(
        label='Специальность',
        min_length=2,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ваша профессия или должность'
        })
    )
    
    # Радиокнопки для пола
    GENDER_CHOICES = [
        ('1', 'Мужской'),
        ('2', 'Женский'),
    ]
    
    gender = forms.ChoiceField(
        label='Пол',
        choices=GENDER_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        initial='1'
    )
    
    # Раскрывающийся список для использования интернета
    INTERNET_CHOICES = [
        ('1', 'Каждый день'),
        ('2', 'Несколько раз в день'),
        ('3', 'Несколько раз в неделю'),
        ('4', 'Несколько раз в месяц'),
    ]
    
    internet = forms.ChoiceField(
        label='Как часто вы используете интернет?',
        choices=INTERNET_CHOICES,
        initial='1',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    # Поле email
    email = forms.EmailField(
        label='E-mail',
        min_length=7,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@email.com'
        })
    )
    
    # Флажок для согласия на новости
    notice = forms.BooleanField(
        label='Получать новости сайта',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    # Многострочное поле для резюме
    message = forms.CharField(
        label='Краткое резюме',
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Расскажите немного о себе, ваших навыках и опыте... (необязательно)'
        })
    )

class FeedbackForm(forms.Form):
    # Текстовые поля
    name = forms.CharField(
        label='Ваше имя',
        max_length=100,
        validators=[MinLengthValidator(2, "Имя должно содержать минимум 2 символа")],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите ваше имя'
        })
    )
    
    email = forms.EmailField(
        label='Email',
        validators=[EmailValidator("Введите корректный email адрес")],
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@mail.ru'
        })
    )
    
    # Радиокнопки - общая оценка сайта
    RATING_CHOICES = [
        ('5', 'Отлично'),
        ('4', 'Хорошо'),
        ('3', 'Удовлетворительно'),
        ('2', 'Плохо'),
        ('1', 'Очень плохо'),
    ]
    
    rating = forms.ChoiceField(
        label='Общая оценка сайта',
        choices=RATING_CHOICES,
        widget=forms.RadioSelect(attrs={
            'class': 'form-check-input'
        })
    )
    
    # Флажки - что понравилось
    LIKED_FEATURES = [
        ('design', 'Дизайн сайта'),
        ('usability', 'Удобство использования'),
        ('products', 'Ассортимент товаров'),
        ('prices', 'Цены'),
        ('delivery', 'Условия доставки'),
        ('support', 'Работа поддержки'),
    ]
    
    liked_features = forms.MultipleChoiceField(
        label='Что вам понравилось? (можно выбрать несколько)',
        choices=LIKED_FEATURES,
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'form-check-input'
        })
    )
    
    # Выпадающий список - как узнали о сайте
    DISCOVERY_CHOICES = [
        ('search', 'Поисковая система (Google, Yandex)'),
        ('friend', 'От друзей/знакомых'),
        ('social', 'Социальные сети'),
        ('ad', 'Реклама'),
        ('other', 'Другое'),
    ]
    
    discovery = forms.ChoiceField(
        label='Как вы узнали о нашем сайте?',
        choices=DISCOVERY_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # Текстовое поле для пожеланий
    suggestions = forms.CharField(
        label='Ваши пожелания и предложения',
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Что мы можем улучшить? Ваши идеи и предложения...'
        })
    )
    
    # Флажок - согласие на обработку данных
    agree = forms.BooleanField(
        label='Я согласен на обработку персональных данных',
        required=True,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input'
        })
    )
    
    def clean_name(self):
        name = self.cleaned_data['name']
        if len(name.strip()) < 2:
            raise forms.ValidationError("Имя должно содержать минимум 2 символа")
        return name.strip()
    
    def clean_suggestions(self):
        suggestions = self.cleaned_data['suggestions']
        if suggestions and len(suggestions.strip()) < 10:
            raise forms.ValidationError("Пожалуйста, напишите более развернутый отзыв (минимум 10 символов)")
        return suggestions.strip()

class BlogCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Комментарий"}
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Введите ваш комментарий...'
            }),
        }