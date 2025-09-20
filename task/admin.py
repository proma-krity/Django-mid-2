from django.contrib import admin
from django.utils import timezone
from .models import Employee, Task


class TaskInline(admin.TabularInline):
    """Show tasks inline in Employee detail view"""
    model = Task
    extra = 1
    fields = ("title", "due_date", "status")
    show_change_link = True


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "employee", "status", "days_until_due")
    search_fields = ("title",)              # search by title
    list_filter = ("status",)               # filter by status
    list_select_related = ("employee",)     # performance optimization

    def days_until_due(self, obj):
        """Calculated field"""
        return (obj.due_date - timezone.localdate()).days
    days_until_due.short_description = "Days Left"


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "joining_date", "pending_count")
    search_fields = ("name", "email")
    list_filter = ("department",)
    inlines = [TaskInline]

    def pending_count(self, obj):
        """Show count of pending tasks"""
        return obj.tasks.filter(status=Task.Status.PENDING).count()
    pending_count.short_description = "Pending Tasks"
