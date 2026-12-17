from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('info', views.info, name='info'),
    path('exemplu_template', views.exemplu_template, name='exemplu_template'),
    path('exemplu_template_2', views.exemplu_template_2, name='exemplu_template_2'),
    path('ambalaje', views.afis_ambalaje, name='ambalaje'),
    path('redirectionare', views.redirectionare, name='redirectionare'),
    path('email', views.trimite_email),
    path('produse', views.produse, name='produse'),
    path('categorie/<int:id>/', views.categorie, name='categorie'),
    path('despre', views.despre, name='despre'),
    path('cos', views.cos, name='cos'),
    path('istoric', views.istoric, name='istoric'),
    path('contact', views.contact, name='contact'),
    path('mesaj_trimis', views.mesaj_trimis, name='mesaj_trimis'),
    path('log', views.log, name='log'),
    re_path(r'^accesare(\d)/$', views.accesare, name='accesare'),
]