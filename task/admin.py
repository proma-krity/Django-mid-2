from django.contrib import admin
from django.db.models import Count
from .models import Student, Instructor, Course, Enrollment

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "enrollment_date")
    search_fields = ("name", "email")
    list_filter = ("department",)

class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1
    autocomplete_fields = ("student",)
    fields = ("student", "enrollment_date", "grade")

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("course_code", "title", "instructor", "enrolled_count")
    inlines = [EnrollmentInline]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_enrolled=Count("enrollments"))

    def enrolled_count(self, obj):
        return obj._enrolled

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "hire_date", "courses_count")

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_courses=Count("courses"))

    def courses_count(self, obj):
        return obj._courses

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "enrollment_date", "grade")

# Register your models here.
