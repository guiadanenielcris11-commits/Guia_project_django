from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'student_id',
        'first_name',
        'last_name',
        'course',
        'year_section',
        'status',
    )

    list_filter = ('course', 'status')

    search_fields = (
        'student_id',
        'first_name',
        'last_name',
    )