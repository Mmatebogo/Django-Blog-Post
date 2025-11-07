from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import BlogPostForm

def home(request):
    posts = Post.objects.order_by('-date_posted')
    return render(request, 'home.html', {'posts': posts})

def blog_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog_detail.html', {'post': post})

def blog_create(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BlogPostForm()
    return render(request, 'blog_create.html', {'form': form})

# Create your views here.
