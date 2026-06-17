from django.contrib import admin
from .models import ForumUser, Category, Post, Comment

admin.site.register(ForumUser)
admin.site.register(Category)
admin.site.register(Post)
admin.site.register(Comment)
