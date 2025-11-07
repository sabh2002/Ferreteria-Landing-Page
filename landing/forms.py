from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name','email','phone','message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder':'Nombre completo'}),
            'email': forms.EmailInput(attrs={'placeholder':'Correo electrónico'}),
            'phone': forms.TextInput(attrs={'placeholder':'Teléfono'}),
            'message': forms.Textarea(attrs={'placeholder':'Cuéntanos qué necesitas', 'rows':4}),
        }
