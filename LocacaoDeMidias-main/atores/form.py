from django import forms
from midias.models import Ator

class AtorForm(forms.ModelForm):
    class Meta:
        model = Ator
        fields = '__all__'
