from django.db import models


class Student(models.Model):
    STATUS_CHOICES = [
        ('Enrolled', 'Enrolled'),
        ('Pending', 'Pending'),
        ('Dropped', 'Dropped'),
    ]

    student_id = models.CharField(max_length=30, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    birth_date = models.DateField()
    gender = models.CharField(max_length=50)
    address = models.TextField()

    guardian_name = models.CharField(max_length=150)
    guardian_contact = models.CharField(max_length=20)
    educational_background = models.TextField()

    course = models.CharField(max_length=100)
    year_section = models.CharField(max_length=50)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_id} - {self.last_name}, {self.first_name}"