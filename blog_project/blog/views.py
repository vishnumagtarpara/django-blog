from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.core.paginator import Paginator

from .models import Post, Comment
from .forms import PostForm, RegisterForm


def home(request):
    posts = Post.objects.all().order_by('-id')

    paginator = Paginator(posts, 6)
    page = request.GET.get('page')
    posts = paginator.get_page(page)

    return render(request, 'home.html', {'posts': posts})


@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = PostForm()

    return render(request, 'create_post.html', {'form': form})


def add_comment(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == 'POST':
        text = request.POST.get('text')
        if text:
            Comment.objects.create(post=post, text=text)

    return redirect('/')


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'post_detail.html', {'post': post})

def signup(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = RegisterForm()

    return render(request, 'signup.html', {'form': form})