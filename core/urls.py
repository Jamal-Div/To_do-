from django import path, views
from django.conf import settings


urlpatterns = [
    path('tasks/', views.task_list, name='task_list'),
    path('', views.to_do, name='home'),
    
]
