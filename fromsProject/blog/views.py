from django.shortcuts import render
from .forms import PostForm, ContactForm
# Create your views here.

def home(request):
    # print(request.POST)
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        checkbox = request.POST.get('checkbox')
        context = {
            'name': name,
            'email': email,
            'phone' : phone,
            'password' : password,
            'checkbox' : checkbox,
        }
        return render(request, 'blog/index.html', context )
    elif request.method == 'GET':
        return render(request, 'blog/index.html')

def register(request):
    if request.method == "GET":
        form = PostForm()
        return render(request, 'blog/register.html', {"form": form})
    
    
    elif request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'blog/success.html')
        pass
    
    
def contact(request):
    if request.method == "GET":
        form = ContactForm()
        return render(request, 'blog/contact.html', {"form": form})
    
    
    elif request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'blog/success.html')
        pass
    