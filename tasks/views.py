from django.contrib import messages
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task

FILTERS = ('all', 'pending', 'completed', 'high')


def task_list(request):
    """List tasks with search, filters and summary stats."""
    tasks = Task.objects.all()

    query = request.GET.get('q', '').strip()
    if query:
        tasks = tasks.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(category__icontains=query)
        )

    active_filter = request.GET.get('filter', 'all')
    if active_filter not in FILTERS:
        active_filter = 'all'
    if active_filter == 'pending':
        tasks = tasks.filter(is_completed=False)
    elif active_filter == 'completed':
        tasks = tasks.filter(is_completed=True)
    elif active_filter == 'high':
        tasks = tasks.filter(priority=Task.Priority.HIGH, is_completed=False)

    stats = Task.objects.aggregate(
        total=Count('id'),
        completed=Count('id', filter=Q(is_completed=True)),
        pending=Count('id', filter=Q(is_completed=False)),
        high=Count(
            'id',
            filter=Q(priority=Task.Priority.HIGH, is_completed=False),
        ),
    )
    progress = round(stats['completed'] * 100 / stats['total']) if stats['total'] else 0

    context = {
        'tasks': tasks,
        'form': TaskForm(),
        'query': query,
        'active_filter': active_filter,
        'stats': stats,
        'progress': progress,
    }
    return render(request, 'tasks/task_list.html', context)


@require_POST
def task_create(request):
    form = TaskForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, 'Task added successfully.')
    else:
        messages.error(request, 'Please enter a task title.')
    return redirect('task_list')


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully.')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'task': task})


@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = not task.is_completed
    task.save(update_fields=['is_completed', 'updated_at'])
    return redirect('task_list')


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


@require_POST
def clear_completed(request):
    deleted, _ = Task.objects.filter(is_completed=True).delete()
    if deleted:
        messages.success(request, f'{deleted} completed task(s) cleared.')
    return redirect('task_list')
