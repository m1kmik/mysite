from django.contrib import admin

# Register your models here.
from .models import Task, TaskGroup

class TaskInline(admin.TabularInline):
    model = Task
    
class TaskGroupAdmin(admin.ModelAdmin):
    model = TaskGroup
    inlines = [TaskInline]

class TaskAdmin(admin.ModelAdmin):
    model = Task
    search_fields = ('name',)
    list_display = ('name', 'due_date', 'task_group')
    list_filter = ('due_date', 'task_group' )

    fieldsets = [
        ('Details', {
            'fields': [
                ('name','task_group'), 'due_date',
                'task_image'
            ]
        })
    ]

admin.site.register(TaskGroup, TaskGroupAdmin)
admin.site.register(Task, TaskAdmin)