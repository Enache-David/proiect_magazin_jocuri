from email.policy import default
from locale import currency

from django import forms
from django.db import models
from random import choices
from datetime import datetime
import re
import string

from django.forms.widgets import HiddenInput

def generare_cod():
    cod = ''.join(choices(string.digits, k=6))
    cod = cod + ''.join(choices(string.ascii_letters, k=10))
    return cod

def yearsago(years, from_date=None):
    if from_date is None:
        from_date = datetime.now()
    try:
        return from_date.replace(year=from_date.year - years)
    except ValueError:
        # Must be 2/29!
        return from_date.replace(month=2, day=28,
                                 year=from_date.year-years)
        
def text_valid(str):
    allowed = r'[a-zA-Z- ]+'
    if str[0] != str[0].upper():
        return False
    elif not re.fullmatch(allowed, str):
        return False
    return True

def validare_majuscula(str):
    for cuvant in str.split(' '):
        if cuvant[0] != cuvant[0].upper():
            return False
        
    for cuvant in str.split('-'):
        if cuvant[0] != cuvant[0].upper():
            return False
    
    return True
        
class ContactForm(forms.Form):
    class TipMesajChoices(models.IntegerChoices):
        NESELECTAT = 0, 'Neselectat'
        RECLAMATIE = 1, 'Reclamație'
        INTREBARE = 2, 'Întrebare'
        RECENZIE = 3, 'Recenzie'
        CERERE = 4, 'Cerere'
        PROGRAMARE = 5, 'Programare'
        
    # nume = forms.CharField(max_length=10, label='Nume')
    # prenume = forms.CharField(max_length=30, label='Prenume', help_text='Prenumele pot fi separate prin spațiu sau liniuță', required=False)
    # cnp = forms.CharField(min_length=13, max_length=13, label='CNP', required=False)
    # data_nasterii = forms.DateField(
    #     widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
    #     input_formats=["%Y-%m-%d"],
    #     label='Data nașterii')
    # email = forms.EmailField(label='E-mail')
    # confirmare_email = forms.EmailField(label='Confirmare e-mail')
    # telefon = forms.CharField(max_length=10, help_text='07...', label='Telefon', required=False)
    # tip_mesaj = forms.ChoiceField(label='Tip mesaj', choices=TipMesajChoices.choices, initial=TipMesajChoices.NESELECTAT)
    # subiect = forms.CharField(max_length=100)
    # minim_zile_asteptare = forms.IntegerField(min_value=0, label='Pentru review-uri/cereri minimul de zile de asteptare trebuie setat de la 4 incolo iar pentru cereri/intrebari de la 2 incolo. Maximul e 30.')
    mesaj = forms.CharField(widget=forms.Textarea, label='Mesaj (vă rugăm să vă semnați)')
    # gdpr = forms.BooleanField(initial=False)
    # cod_cerere = forms.CharField(widget=forms.HiddenInput, initial=generare_cod())
    
    def clean_data_nasterii(self):
        data_nasterii = self.cleaned_data.get('data_nasterii')
                
        if not yearsago(18).date() >= data_nasterii:
            raise forms.ValidationError('Trebuie să aveți peste 18 ani.')
        return data_nasterii
    
    def clean_tip_mesaj(self):
        tip_mesaj = self.cleaned_data.get('tip_mesaj')
        if tip_mesaj == str(self.TipMesajChoices.NESELECTAT):
            raise forms.ValidationError('Trebuie să alegeți tipul mesajului.')
    
    def clean_cnp(self):
        cnp = self.cleaned_data.get('cnp')
        if not cnp.isdigit():
            raise forms.ValidationError('CNP-ul trebuie să conțină doar cifre.')
        if int(cnp[0]) not in [1, 2, 5, 6]:
            raise forms.ValidationError('CNP-ul trebuie să înceapă cu cifra 1, 2, 5 sau 6.')
        
    def clean_email(self):
        email = self.cleaned_data.get('email')
        domeniu = email.split('@')[1]
        if domeniu in ['guerillamail.com', 'yopmail.com']:
            raise forms.ValidationError('Nu puteți folosi un e-mail temporar.')
    
    def clean_nume(self):
        nume = self.cleaned_data.get('nume')
        if not text_valid(nume) or not validare_majuscula(nume):
            raise forms.ValidationError('Fiecare nume trebuie să înceapă cu literă mare și să conțină numai litere, cratimă și spații.')
        
    def clean_prenume(self):
        prenume = self.cleaned_data.get('prenume')
        if prenume != '' and not text_valid(prenume) or not validare_majuscula(prenume):
            raise forms.ValidationError('Fiecare prenume trebuie să înceapă cu literă mare și să conțină numai litere, cratimă și spații.')
        
    def clean_subiect(self):
        subiect = self.cleaned_data.get('subiect')
        if not text_valid(subiect):
            raise forms.ValidationError('Subiectul trebuie să înceapă cu literă mare și să conțină numai litere, cratimă și spații.')
        
    def clean_mesaj(self):
        mesaj = self.cleaned_data.get('mesaj')
        cuvinte = re.findall(r'[a-zA-Z0-9:/]+', mesaj)
        
        link = False
        
        for cuvant in cuvinte:                
            if cuvant.startswith('http://') or \
               cuvant.startswith('https://'):
                link = True
                break
            
        cuvinte = re.findall(r'[a-zA-Z0-9]+', mesaj)
        nr_cuvinte = len(cuvinte)
        # print(cuvinte)
        # print(nr_cuvinte)
        
        lungime_maxima = 0
        
        for cuvant in cuvinte:
            if lungime_maxima < len(cuvant):
                lungime_maxima = len(cuvant)
        
        if not 5 <= nr_cuvinte <= 100 or \
           lungime_maxima > 15 or \
           link:
            raise forms.ValidationError('Mesajul trebuie să conțină între 5 și 100 de cuvinte. Fiecare cuvânt trebuie să aibă maxim 15 caractere. Mesajul nu poate conține link-uri.')
        
    def clean_gdpr(self):
        gdpr = self.cleaned_data.get('gdpr')
        if not gdpr == True:
            raise forms.ValidationError('Trebuie să vă dați acordul pentru prelucrarea datelor.')
        
    def clean_cod_cerere(self):
        cod_cerere = self.cleaned_data.get('cod_cerere')
        if not cod_cerere[:6].isdigit() or \
           not re.fullmatch(r'[a-zA-Z]+', cod_cerere[6:]):
            raise forms.ValidationError('Formularul nu este autentic.')
        
        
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