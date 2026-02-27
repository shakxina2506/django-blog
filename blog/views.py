from django.shortcuts import render, get_object_or_404

# Create your views here.
from.models import  Post


def home(request):
    post=Post.objects.all()
    context={
    'post':post
    }
    return render(request, 'home.html', context)


def post_detail(request,slug):
        post=get_object_or_404(Post,slug=slug)
        context={
        'post':post
        }
        return render(request, 'post_detail.html', context)