from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Profile, Task, TaskCategory
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
    return render(request, 'loginapp/home.html')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('first_name')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        date_of_birth = request.POST.get('date_of_birth')
        image = request.FILES.get('image')
        
        # if not all([username, first_name, last_name, password, email, phone, address, date_of_birth]):
        #     error_message = "All fields are required."
        #     return render(request, 'loginapp/register.html', {'error_message': error_message})
        
        if User.objects.filter(username=username).exists():
            error_message = "Username already exists."
            return render(request, 'loginapp/register.html', {'error_message': error_message})
        
        user = User.objects.create_user(username=username, password=password, email=email, first_name=first_name, last_name=last_name)
        # print("User created:", user)
        # user.save()
        Profile.objects.create(user=user, phone=phone, address=address, date_of_birth=date_of_birth, image=image)
        return render(request, 'loginapp/register.html')
    else:
        return render(request, 'loginapp/register.html')
    
def login_view(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        # Authentication logic would go here
        try:
            profile = Profile.objects.get(phone=phone)
            user = authenticate(username=profile.user.username, password=password)
            
            if user:
                login(request, user)
                return redirect('home')
            else:
                return render(request, 'loginapp/login.html', {'error_message': 'Invalid credentials.'})
        except Profile.DoesNotExist:
            return render(request, 'loginapp/login.html', {'error_message': 'Profile with this phone number does not exist.'})

    return render(request, 'loginapp/login.html')

def logout_view(request):
    # Logout logic would go here
    logout(request)
    return HttpResponse("Logout successful!")

@login_required
def dashbord(request):
    
    return HttpResponse("Welcome to the dashboard!")

@login_required
def task_list_view(request):
    if request.method == 'GET':
        task_list = Task.objects.all()
        return render(request, 'task/task_list.html', {'task_list': task_list})

@login_required
def task_create(request):
    if request.method == 'GET':
        categories = TaskCategory.objects.all()
        return render(request, 'task/task_create.html', {'categories': categories})
    else:
        title=request.POST.get('title'),
        discription=request.POST.get('discription'),
        completed=request.POST.get('completed'),
        due_date=request.POST.get('due_date')
        category_id = request.POST.get('category')
       
        
        task = Task.objects.create(
            user=request.user,
            title=title,
            discription=discription,
            completed=True if completed == 'on' else False,
            due_date=due_date,
             category = TaskCategory.objects.get(id=category_id) if category_id else None
        )
        
        return redirect('task_list')
    
def user_list(request):
    users = Profile.objects.all()
    return render(request, 'loginapp/user_list.html', {'users': users})