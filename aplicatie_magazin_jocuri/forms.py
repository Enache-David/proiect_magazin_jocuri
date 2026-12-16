from django import forms

class ContactForm(forms.Form):
    nume = forms.CharField(max_length=100, label='Nume', required=True)
    email = forms.EmailField(label='Email', required=True)
    mesaj = forms.CharField(widget=forms.Textarea, label='Mesaj', required=True)
    
# from django.contrib.auth.forms import UserCreationForm
# from django import forms
# from .models import Utilizator  # Model personalizat

# class CustomUserCreationForm(UserCreationForm):
#     class Meta:
#         model = Utilizator
#         fields = ("username", "email", "telefon", "password1", "password2")
        
#     telefon = forms.CharField(required=True)
    
#     def save(self, commit=True):
#         user = super().save(commit=False)
#         user.telefon = self.cleaned_data["telefon"]
#         if commit:
#             user.save()
#         return user
    
#     def clean_email(self):
#         email = self.cleaned_data.get('email')
#         if "gmail.com" not in email:
#             raise forms.ValidationError("Va rugam, folositi o adresa de gmail.")
#         return email