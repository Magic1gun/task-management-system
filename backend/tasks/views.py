from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from .models import Task, Project
from .forms import TaskForm

from accounts.forms import CustomUserCreationForm

def register(request):
    """User registration with email"""
    if request.user.is_authenticated:
        return redirect('tasks:home')
        
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome {user.username}! Account created successfully.')
            return redirect('tasks:home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def dashboard(request):
    """Dashboard showing task statistics"""
    user_tasks = Task.objects.filter(
        Q(assignee=request.user) | Q(reporter=request.user)
    )
    
    context = {
        'total_tasks': user_tasks.count(),
        'pending_tasks': user_tasks.filter(status='todo').count(),
        'in_progress_tasks': user_tasks.filter(status='in_progress').count(),
        'completed_tasks': user_tasks.filter(status='done').count(),
        'recent_tasks': user_tasks.order_by('-created_at')[:5]
    }
    return render(request, 'tasks/dashboard.html', context)

@login_required
def task_list(request):
    """Task list page with filtering"""
    tasks = Task.objects.filter(
        Q(assignee=request.user) | Q(reporter=request.user)
    ).select_related('project', 'assignee', 'reporter')
    
    # Filtering
    status_filter = request.GET.get('status')
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    
    priority_filter = request.GET.get('priority')
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
    
    context = {
        'tasks': tasks,
        'status_choices': Task.STATUS_CHOICES,
        'priority_choices': Task.PRIORITY_CHOICES,
    }
    return render(request, 'tasks/task_list.html', context)

@login_required
def task_create(request):
    """Create new task with assignee"""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.reporter = request.user
            task.assignee = request.user  # ✅ 自动设置assignee
            task.save()
            messages.success(request, 'Task created successfully!')
            return redirect('tasks:list')
    else:
        form = TaskForm()
        form.fields['assignee'].initial = request.user  # ✅ 默认当前用户
    
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Create Task'})

@login_required
def task_update(request, pk):
    """Update existing task"""
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('tasks:list')  # 修正URL名称
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Update Task'})

@login_required
def task_delete(request, pk):
    """Delete task"""
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('tasks:list')  # 修正URL名称
    
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})



# ===== 登录登出视图 =====
from django.contrib.auth import logout as auth_logout

def user_login(request):
    """前端登录"""
    if request.user.is_authenticated:
        return redirect('tasks:home')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('tasks:home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')

def user_logout(request):
    """前端登出"""
    auth_logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('tasks:login')