from django import forms
from .models import Asset, Comment, Rating


class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        # 🆕 Se agregó el campo 'file' para permitir subir archivos descargables
        fields = ['title', 'description', 'category', 'cover_image', 'file']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Título del asset...'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe tu asset...'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Escribe un comentario...'
            }),
        }


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['score']
        widgets = {
            'score': forms.NumberInput(attrs={
                'min': 1,
                'max': 5,
                'placeholder': 'Puntúa del 1 al 5 ⭐'
            })
        }
