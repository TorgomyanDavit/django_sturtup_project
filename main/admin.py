from django.contrib import admin
from .models import (
    Entity, EntityType, Priority, Task, TaskFile,
    TaskRequiredItem, TaskStatusHistory, User
)

@admin.register(EntityType)
class EntityTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'created_at', 'updated_at')
    search_fields = ('name',)
    list_filter = ('created_at', 'updated_at')
    ordering = ('name',)

@admin.register(Entity)
class EntityAdmin(admin.ModelAdmin):
    list_display = ('id', 'unique_code', 'name', 'entity_type', 'lat', 'lng', 'created_at')
    search_fields = ('unique_code', 'name')
    list_filter = ('entity_type', 'created_at')
    raw_id_fields = ('entity_type',)

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'employee_id', 'name', 'surname', 'email', 'phone', 'role', 'entity', 'created_at')
    search_fields = ('employee_id', 'name', 'surname', 'email')
    list_filter = ('role', 'entity', 'created_at')
    raw_id_fields = ('entity',)

@admin.register(Priority)
class PriorityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'color')
    search_fields = ('name',)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_by', 'entity', 'priority', 'current_status', 'current_handler', 'created_at', 'expected_finish')
    search_fields = ('title', 'description')
    list_filter = ('priority', 'created_at', 'expected_finish')
    raw_id_fields = ('created_by', 'entity', 'priority', 'current_status', 'current_handler')

@admin.register(TaskStatusHistory)
class TaskStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'task', 'status', 'color', 'changed_by', 'changed_at')
    search_fields = ('task__title', 'status')
    list_filter = ('status', 'changed_at')
    raw_id_fields = ('task', 'changed_by')

@admin.register(TaskRequiredItem)
class TaskRequiredItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'task', 'name', 'quantity', 'unit', 'status', 'created_at')
    list_filter = ('status', 'task')
    search_fields = ('name', 'task__id')
    ordering = ('-created_at',)

@admin.register(TaskFile)
class TaskFileAdmin(admin.ModelAdmin):
    list_display = ('id', 'file_type', 'file', 'task', 'required_item', 'uploaded_by', 'uploaded_at')
    list_filter = ('file_type', 'uploaded_at')
    search_fields = ('file', 'task__title', 'required_item__name', 'uploaded_by__name')
    ordering = ('-uploaded_at',)
