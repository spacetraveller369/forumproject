from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
import app.views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', app.views.forum_home_view, name='forum_home'),
    path('category/add/', app.views.create_category_view, name='create_category'),
    path('category/<int:category_id>/', app.views.category_detail_view, name='category_detail'),
    path('category/<int:category_id>/delete/', app.views.delete_category_view, name='delete_category'),
    path('register/', app.views.register_view, name='register'),
    path('login/', app.views.login_view, name='login'),
    path('logout/', app.views.logout_view, name='logout'),
    path('profile/', app.views.profile_view, name='profile'),
    path('post/<int:post_id>/', app.views.post_detail_view, name='post_detail'),
    path('post/<int:post_id>/delete/', app.views.delete_post_view, name='delete_post'),
    path('comment/<int:comment_id>/delete/', app.views.delete_comment_view, name='delete_comment'),
    path('post/<int:post_id>/like/', app.views.like_post_view, name='like_post'),
    path('comment/<int:comment_id>/like/', app.views.like_comment_view, name='like_comment'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)