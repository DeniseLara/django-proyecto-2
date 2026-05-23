from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        labels = {
            'rating': 'Puntuación (1 al 5)',
            'comment': 'Comentario'
        }
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5})
        }