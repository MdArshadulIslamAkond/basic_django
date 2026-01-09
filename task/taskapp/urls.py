from django.urls import path, include
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('tasks/<int:task_id>/', views.task_detail, name='task_detail'),
    path('tasks/edit/<int:task_id>/', views.task_edit, name='task_edit'),
    path('tasks/delete/<int:task_id>/', views.task_delete, name='task_delete'),
]