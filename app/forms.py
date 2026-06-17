from django import forms
from .models import ForumUser, Category, Post, Comment

class ForumUserRegisterForm(forms.ModelForm):
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput(attrs={'class': 'validate'}))
    first_name = forms.CharField(label="Имя", max_length=30)
    last_name = forms.CharField(label="Фамилия", max_length=30)
    
    class Meta:
        model = ForumUser
        fields = ['username', 'email', 'first_name', 'last_name', 'birthday']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'validate'}),
            'email': forms.EmailInput(attrs={'class': 'validate'}),
            'birthday': forms.DateInput(attrs={'type': 'date'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user

class ProfileForm(forms.ModelForm):
    password = forms.CharField(label="Новый пароль (оставьте пустым)", widget=forms.PasswordInput(attrs={'class': 'validate'}), required=False)

    class Meta:
        model = ForumUser
        fields = ['username', 'first_name', 'birthday', 'avatar']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'validate'}),
            'first_name': forms.TextInput(attrs={'class': 'validate'}),
            'birthday': forms.DateInput(attrs={'type': 'date'}),
        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'icon']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'validate'}),
            'description': forms.Textarea(attrs={'class': 'materialize-textarea'}),
        }

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'class': 'materialize-textarea', 'placeholder': 'Что у вас нового?'}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'class': 'materialize-textarea', 'placeholder': 'Напишите комментарий...', 'rows': 2}),
        }