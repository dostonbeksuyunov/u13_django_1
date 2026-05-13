
from django import forms


class BooksForm(forms.Form):
    title = forms.CharField(max_length=100)
    description = forms.CharField()
    price = forms.DecimalField(max_digits=10, decimal_places=2)

