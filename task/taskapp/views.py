from django.shortcuts import get_object_or_404, render
from .models import Task
from django.http import HttpResponse
# Create your views here.

def home(request):
    task = Task.objects.all()
    
    if request.method == 'GET':
        return render(request, 'task/index.html', {'tasks':task})
    else:
        task_title = request.POST.get('task')
        task_details = request.POST.get('task_details')
        Task.objects.create(title = task_title, user = request.user, description = task_details, completed = True)
        return render(request, 'task/index.html', {'tasks':task})

def task_detail(request, task_id):
    task = Task.objects.get(id=task_id)
    return render(request, 'task/task_detail.html', {'task':task})


def task_edit(request, task_id):
    # task = Task.objects.get(id=task_id)
    task = get_object_or_404(Task, id=task_id)
    
    if request.method == 'GET':
        return render(request, 'task/task_edit.html', {'task':task})
    else:
        task_title = request.POST.get('task')
        task_details = request.POST.get('task_details')
        
        task.title = task_title
        task.description = task_details
        
        task.save()
        return render(request, 'task/task_edit.html', {'task':task})
        
        
def task_delete(request, task_id):
    # task = Task.objects.get(id=task_id)
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return HttpResponse('Task deleted successfully.')

