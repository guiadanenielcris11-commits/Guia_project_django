from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'student_id',
            'first_name',
            'last_name',
            'email',
            'birth_date',
            'gender',
            'address',
            'guardian_name',
            'guardian_contact',
            'educational_background',
            'course',
            'year_section',
            'status',
        ]

        widgets = {
            'birth_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'address': forms.Textarea(
                attrs={'rows': 3}
            ),
            'educational_background': forms.Textarea(
                attrs={'rows': 3}
            ),
        }