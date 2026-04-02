from django import forms
from .models import Traiteur

class TraiteurForm (forms.ModelForm):
    class Meta:
        model = Traiteur
        fields = ['nomcomplet', 'specialites', 'description', 'adresse', 'est_actif', 'email', 'telephone', 'image']
        widgets = {
            'nomcomplet': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom complet'}),
            'specialites': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Spécialités'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Description'}),
            'adresse': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Adresse'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Téléphone'}),
        }
