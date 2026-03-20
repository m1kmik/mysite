from django.urls import path
from .views import index, TaskListView, TaskDetailView, TaskCreateView

urlpatterns = [
    path('', index, name='index'),
    path('create', TaskCreateView.as_view(), name='task-create'),
    path('list', TaskListView.as_view(), name='task-list'),
    path('<int:pk>/detail', TaskDetailView.as_view(), name='task-detail')

]

app_name = 'tasks'