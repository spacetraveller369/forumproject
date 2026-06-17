from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import ForumUser, Category, Post, Comment
from .forms import ForumUserRegisterForm, ProfileForm, CategoryForm, PostForm, CommentForm

def forum_home_view(request):
    categories = Category.objects.all()
    return render(request, 'app/forum_home.html', {'categories': categories})

def create_category_view(request):
    if not request.user.is_authenticated:
        return redirect('register')
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('forum_home')
    else:
        form = CategoryForm()
    return render(request, 'app/create_category.html', {'form': form})

def register_view(request):
    if request.method == "POST":
        form = ForumUserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('forum_home')
    else:
        form = ForumUserRegisterForm()
    return render(request, 'app/register.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('forum_home')
    else:
        form = AuthenticationForm()
    return render(request, 'app/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('forum_home')

@login_required
def profile_view(request):
    user = request.user
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            updated_user = form.save(commit=False)
            password = form.cleaned_data.get('password')
            if password:
                updated_user.set_password(password)
            updated_user.save()
            login(request, updated_user)
            return redirect('profile')
    else:
        form = ProfileForm(instance=user)
    return render(request, 'app/profile.html', {'form': form})

def category_detail_view(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    posts = category.posts.all().order_by('-created_at')
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect('login')
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.category = category
            post.author = request.user
            post.save()
            return redirect('category_detail', category_id=category.id)
    else:
        form = PostForm()
    return render(request, 'app/category_detail.html', {'category': category, 'posts': posts, 'form': form})

@login_required
def delete_category_view(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    category.delete()
    return redirect('forum_home')

def post_detail_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all().order_by('created_at')
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('post_detail', post_id=post.id)
    else:
        form = CommentForm()
    return render(request, 'app/post_detail.html', {'post': post, 'comments': comments, 'form': form})

@login_required
def delete_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    category_id = post.category.id
    if post.author == request.user:
        post.delete()
    return redirect('category_detail', category_id=category_id)

@login_required
def delete_comment_view(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    post_id = comment.post.id
    if comment.author == request.user:
        comment.delete()
    return redirect('post_detail', post_id=post_id)

@login_required
def like_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('category_detail', category_id=post.category.id)

@login_required
def like_comment_view(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if request.user in comment.likes.all():
        comment.likes.remove(request.user)
    else:
        comment.likes.add(request.user)
    return redirect('post_detail', post_id=comment.post.id)
