from django.shortcuts import redirect, render, get_object_or_404
from django.http import HttpResponse
from .models import Task


def todo(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        current_filter = request.POST.get('current_filter', 'all')
        
        if action == 'create':
            title = (request.POST.get('title') or '').strip()
            description = (request.POST.get('description') or '').strip()
            if title:
                Task.objects.create(title=title, description=description)
        
        elif action == 'toggle':
            task_id = request.POST.get('task_id')
            if task_id:
                task = get_object_or_404(Task, id=task_id)
                task.completed = not task.completed
                task.save()
        
        elif action == 'delete':
            task_id = request.POST.get('task_id')
            if task_id:
                task = get_object_or_404(Task, id=task_id)
                task.delete()
        
        # Redirect with filter parameter
        if current_filter and current_filter != 'all':
            return redirect(f'/?filter={current_filter}')
        return redirect('todo')

    # Get filter parameter
    current_filter = request.GET.get('filter', 'all')
    
    # Get all tasks
    all_tasks = Task.objects.all()
    
    # Calculate counts
    counts = {
        'all': all_tasks.count(),
        'active': all_tasks.filter(completed=False).count(),
        'done': all_tasks.filter(completed=True).count(),
    }
    
    # Filter tasks based on the filter parameter
    if current_filter == 'active':
        tasks = all_tasks.filter(completed=False).order_by('-id')
    elif current_filter == 'done':
        tasks = all_tasks.filter(completed=True).order_by('-id')
    else:
        tasks = all_tasks.order_by('-id')
    
    context = {
        'tasks': tasks,
        'current_filter': current_filter,
        'counts': counts,
    }
    
    return render(request, 'todo.html', context)


def task_list(request):
    tasks = Task.objects.all().order_by('-id')
    return render(request, 'todo.html', {'tasks': tasks})


