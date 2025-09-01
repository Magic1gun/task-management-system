from django.urls import path
from . import views

app_name = 'tasks'

# ===== 前端用户系统 =====
urlpatterns = [
    # 首页
    path('', views.task_list, name='home'),
    path('tasks/', views.task_list, name='list'),
    
    # 任务CRUD
    path('tasks/create/', views.task_create, name='create'),
    path('tasks/<int:pk>/update/', views.task_update, name='update'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='delete'),
    
    # 前端用户系统
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
]

# ===== 后台管理URL保持不变 =====
# /admin/ 由Django自动处理