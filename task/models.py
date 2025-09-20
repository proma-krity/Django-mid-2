from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=80)
    enrollment_date = models.DateField()

    def __str__(self):
        return f"{self.name} ({self.department})"


class Instructor(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=80)
    hire_date = models.DateField()

    def __str__(self):
        return f"{self.name} ({self.department})"


class Course(models.Model):
    course_code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=200)
    credits = models.PositiveSmallIntegerField()
    instructor = models.ForeignKey(
        Instructor, on_delete=models.PROTECT, related_name="courses"
    )

    def __str__(self):
        return f"{self.course_code} — {self.title}"


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="enrollments")
    course  = models.ForeignKey(Course,  on_delete=models.CASCADE, related_name="enrollments")
    enrollment_date = models.DateField()
    grade = models.CharField(max_length=2, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["student", "course"], name="uniq_student_course")
        ]

    def __str__(self):
        return f"{self.student} → {self.course}"
# Create your models here.
