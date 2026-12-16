from encodings.punycode import T
from os import error
from pickle import TRUE
from django.contrib.postgres.fields import ArrayField
from django.db import models
import datetime as dt
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Ambalaj(models.Model):
    class Meta:
        verbose_name_plural = 'Ambalaje'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(nivel_rezistenta__lte=10) & models.Q(nivel_rezistenta__gte=1),
                name='limite_rezista_ambalaj',
                violation_error_message="Nivelul de rezistență trebuie să fie între 1 și 10 inclusiv!"
            )
        ]
    nume=models.CharField(max_length=200, unique=True)
    culoare=models.CharField(max_length=100, null=True)
    nivel_rezistenta=models.PositiveIntegerField(
        help_text="Valori între 1 și 10. Un număr mai mare indică rezistență mai mare",
        null=True
    )
    descriere = models.TextField(null=True)
   
    def __str__(self):
        return f"{self.nume}: {self.culoare}"

class Categorie(models.Model):
    class Meta:
        ordering = ['nume']
        
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(culoare__iexact='FFFFFF'),
                name='conditie_culoare_categorie',
                violation_error_message='Culoarea nu trebuie să fie alb.'
            )
        ]
        
    class AbstractaChoices(models.IntegerChoices):
        DA = True, "Da"
        NU = False, "Nu"
        
    nume = models.CharField(
        max_length=200,
        unique=True,
        db_index=True,
        error_messages={
            'unique': 'O categorie cu acest nume există deja în baza de date.'
        })
    descriere = models.TextField(null=True, blank=True, db_index=True)
    culoare = models.CharField(
        help_text='Codul culorii în format hexazecimal',
        max_length=6,
        default='FF0000',
        blank=True)
    sigla = models.ImageField(
        help_text='Calea către o imagine care reprezintă sigla categoriei',
        upload_to='images/categorii/',
        null=True,
        blank=True)
    abstracta = models.BooleanField(
        help_text='O categorie este considerată abstractă dacă aceasta conține jocuri de strategie fără o poveste (exemple: șah, table)',
        choices=AbstractaChoices.choices,
        default=AbstractaChoices.NU)
    
class Brand(models.Model):
    nume = models.CharField(
        max_length=200,
        unique=True,
        db_index=True,
        error_messages={
            'unique': 'Un brand cu acest nume există deja în baza de date.'
        })
    descriere = models.TextField(null=True, blank=True, db_index=True)
    data_infiintare = models.DateField(
        null=True,
        blank=True)
    sigla = models.ImageField(
        help_text='Calea către o imagine care reprezintă sigla categoriei',
        upload_to='images/categorii/',
        null=True,
        blank=True)
    
    def __str__(self):
        return f'{self.nume}'
    
class CompaniePartenera(models.Model):
    nume = models.CharField(max_length=50, unique=True)
    email = models.EmailField()

class Joc(models.Model):
    class Meta:
        ordering = ['nume']
        
        constraints = [
            models.CheckConstraint(
                condition=models.Q(varsta_minima__lte=18),
                name='limita_varsta_minima_joc',
                violation_error_message='Vârsta minimă trebuie să fie cel mult 18 ani.'
            ),
            models.CheckConstraint(
                condition=models.Q(durata__lte=999),
                name='limita_durata_joc',
                violation_error_message='Durata trebuie să fie cel mult 999 de minute.'
            ),
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name='limita_pret_joc',
                violation_error_message='Prețul trebuie să fie mai mare decât 0.'
            )
        ]
        
    categorii = models.ManyToManyField(
        Categorie,
        blank=True)
    brand = models.ForeignKey(
        Brand,
        on_delete=models.CASCADE,
        null=True,
        blank=True)
    companie_partenera = models.ForeignKey(
        CompaniePartenera,
        on_delete=models.CASCADE,
        null=True,
        blank=True)
    nume = models.CharField(
        max_length=200,
        unique=True,
        db_index=True,
        error_messages={
            'unique': 'Un joc cu acest nume există deja în baza de date.'
        })
    pret = models.DecimalField(
        max_digits=6,
        decimal_places=2)
    descriere = models.TextField(null=True, blank=True, db_index=True)
    nr_min_max_jucatori = ArrayField(
        models.PositiveIntegerField(),
        help_text='Numărul minim și numărul maxim de jucători, separate prin virgulă',
        size=2,
        null=True,
        blank=True)
    varsta_minima = models.PositiveIntegerField(default=3, blank=True)
    durata = models.PositiveIntegerField(default=30, help_text='Durata jocului în minute', blank=True)
    imagine = models.ImageField(upload_to='images/jocuri/', null=True, blank=True)
    timp_adaugare = models.DateTimeField(auto_now_add=True)
  
class Premiu(models.Model):
    joc = models.ForeignKey(
        Joc,
        on_delete=models.CASCADE,
        null=True,
        blank=True)
    nume = models.CharField(max_length=50, unique=True)
    an = models.PositiveIntegerField()

from django.contrib.auth.models import Group
from typing import Any
  
# class Utilizator(AbstractUser):
#     telefon = models.CharField(max_length=20, unique=True)
    
class Profil(models.Model):
    tara = models.CharField(max_length=50)
    judet = models.CharField(max_length=50)
    strada = models.CharField(max_length=50)
    cod_postal = models.CharField(max_length=6)