from django.db import models
from django.contrib.auth.models import AbstractUser


class ForumUser(AbstractUser):
    birthday = models.DateField(null=True, blank=True, verbose_name="Дата рождения")
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True, verbose_name="Аватарка")

    def __str__(self):
        return self.username

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название категории")
    description = models.TextField(verbose_name="Описание категории")
    icon = models.ImageField(upload_to='category_icons/', null=True, blank=True, verbose_name="Иконка категории")

    def __str__(self):
        return self.name

class Post(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts', verbose_name="Категория")
    author = models.ForeignKey(ForumUser, on_delete=models.CASCADE, related_name='posts', verbose_name="Автор")
    text = models.TextField(verbose_name="Текст поста")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    likes = models.ManyToManyField(ForumUser, blank=True, related_name='liked_posts', verbose_name="Лайки")

    def __str__(self):
        return f"Пост от {self.author.username} в {self.category.name}"

    @property
    def total_likes(self):
        return self.likes.count()

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', verbose_name="Пост")
    author = models.ForeignKey(ForumUser, on_delete=models.CASCADE, related_name='comments', verbose_name="Автор")
    text = models.TextField(verbose_name="Текст комментария")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    likes = models.ManyToManyField(ForumUser, blank=True, related_name='liked_comments', verbose_name="Лайки")

    def __str__(self):
        return f"Коммент от {self.author.username} к посту {self.post.id}"

    @property
    def total_likes(self):
        return self.likes.count()