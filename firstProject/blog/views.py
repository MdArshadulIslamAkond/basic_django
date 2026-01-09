from django.shortcuts import render
from django.http import HttpResponse
from . import models
# Create your views here.

def home(request):
    # return HttpResponse('hello world')
    blog_data = models.Blog.objects.all()
    # console.log(blog_data)  
    return render(request, 'blog/home.html', {'blog_data': blog_data})

def about_us(request):
    return HttpResponse('Thgis is About page')