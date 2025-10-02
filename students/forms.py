from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_number', 'first_name', 'last_name', 'email', 'field_of_study', 'gpa', 'current_sem']
        labels = {
            'student_number': 'Student Number',
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email',
            'field_of_study': 'Field of Study',
            'gpa': 'GPA',
            'current_sem': 'Current Sem',
        }
        widgets = {
            'student_number': forms.NumberInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'field_of_study': forms.TextInput(attrs={'class': 'form-control'}),
            'gpa': forms.NumberInput(attrs={'class': 'form-control'}),
            'current_sem': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def clean_student_number(self):
        number = self.cleaned_data.get('student_number')
        if number is None or number <= 0:
            raise forms.ValidationError("Student number must be greater than 0.")
        return number

    def clean_current_sem(self):
        sem = self.cleaned_data.get('current_sem')
        if sem is None or sem <= 0:
            raise forms.ValidationError("Current semester must be greater than 0.")
        return sem
