from django import forms
from .models import Attraction

class AttractionForm(forms.ModelForm):
    class Meta:
        model = Attraction
        fields = '__all__'