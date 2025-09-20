from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone


class Employee(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)   # unique email
    department = models.CharField(max_length=100)
    joining_date = models.DateField()

    def __str__(self):
        return self.name


class Task(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        IN_PROGRESS = "IN_PROGRESS", "In Progress"
        COMPLETED = "COMPLETED", "Completed"

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,        # employee delete → tasks delete
        related_name="tasks"
    )

    def days_left(self):
        """Return remaining days until due date"""
        return (self.due_date - timezone.localdate()).days

    def clean(self):
        """Prevent >5 pending tasks for one employee"""
        if self.employee_id:
            qs = Task.objects.filter(
                employee_id=self.employee_id,
                status=Task.Status.PENDING
            )
            if self.pk:  # exclude current task if updating
                qs = qs.exclude(pk=self.pk)
            if qs.count() >= 5 and self.status == Task.Status.PENDING:
                raise ValidationError("This employee already has 5 pending tasks.")

    def __str__(self):
        return self.title
