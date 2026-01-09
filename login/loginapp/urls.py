from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashbord, name='dashbord'),
    path('task_list/', views.task_list_view, name='task_list'),
    path('task_create/', views.task_create, name='task_create'),
    path('user_list/', views.user_list, name='user_list'),
    
]