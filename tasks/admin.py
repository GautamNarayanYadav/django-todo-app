from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'category', 'due_date', 'is_completed', 'created_at']
    list_filter = ['is_completed', 'priority', 'category']
    search_fields = ['title', 'description', 'category']
    list_editable = ['is_completed']
