from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import BlogPost


def home(request):
    posts = BlogPost.objects.select_related("owner")
    return render(request, "home.html", {"posts": posts})


def signup(request):
    form = UserCreationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "form.html", {"form": form, "heading": "注册账号", "action": "注册"})


@login_required
def post_form(request, pk=None):
    if pk is None:
        post = BlogPost(owner=request.user)
        heading = "写文章"
    else:
        post = get_object_or_404(BlogPost, pk=pk, owner=request.user)
        heading = "编辑文章"
    form = PostForm(request.POST if request.method == "POST" else None, instance=post)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "editor.html", {"form": form, "heading": heading, "action": "保存"})
