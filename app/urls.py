from django.urls import path

from . import views

from . views import AddTaskView

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('task/', views.task, name='task'),
    path('tasks/<int:task_id>/toggle/', views.toggle_task_status, name='toggle_task'),
    
    
    # path('add_task/', views.add_task, name='add_task'),

    path('add_task/', AddTaskView.as_view(), name='add_task'),
    path('tasks/<int:pk>/update/', views.UpdateTaskView.as_view(), name='update_task'),

    
    
]
