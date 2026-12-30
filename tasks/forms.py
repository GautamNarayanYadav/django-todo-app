from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'category', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'What needs to be done?'}),
            'description': forms.Textarea(
                attrs={'rows': 3, 'placeholder': 'Add a short description (optional)'}
            ),
            'category': forms.TextInput(attrs={'placeholder': 'e.g. Work, Personal, Study'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
