from django import forms
from .models import PlaceSubmission

class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class PlaceSubmissionForm(forms.ModelForm):
    images = forms.FileField(
        widget=MultiFileInput(attrs={'multiple': True}),
        required=False
    )

    class Meta:
        model = PlaceSubmission
        fields = ['name', 'city', 'description', 'category', 'image', 'images']
