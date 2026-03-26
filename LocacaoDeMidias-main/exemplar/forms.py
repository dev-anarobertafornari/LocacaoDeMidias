from django import forms
from midias.models import Exemplar, Midia

class ExemplarForm(forms.ModelForm):
    class Meta:
        model = Exemplar
        fields = ['midia']


class CriarVariosExemplaresForm(forms.Form):
    midia = forms.ModelChoiceField(queryset=Midia.objects.all(), label="Mídia")
    quantidade = forms.IntegerField(min_value=1, label="Quantidade de exemplares")
