from django import forms
from .models import URLMapping

class URLForm(forms.ModelForm):
    class Meta:
        model = URLMapping
        fields = ['original_url']
        widgets = {
            'original_url': forms.URLInput(attrs={
                'placeholder': 'Paste your long URL here',
                'required': True,
                'autocomplete': 'off',
            }),
        }
