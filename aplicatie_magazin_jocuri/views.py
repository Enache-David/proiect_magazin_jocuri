import sys
sys.path.append('..')
from django.shortcuts import render
from django.http import HttpResponse
import datetime as dt
import locale
from django.contrib.auth.models import User
from .models import Categorie
from proiect_magazin_jocuri.settings import TEMPLATE_ROOT

locale.setlocale(locale.LC_TIME, 'ro_RO')

# Create your views here.

class Accesare:
    contor = 1
    def __init__(self, ip_client, request, parametri={}):
        self.id = Accesare.contor
        Accesare.contor += 1
        self.ip_client = ip_client
        self.parametri = parametri
        self.data = dt.datetime.now()
        self.request = request
        
    def lista_parametri(self):
        params = list(self.parametri.items())
        return params if params else None

    def calculeaza_data(self, format = '%A, %d %B %Y, %H:%M', data = ''):
        if data == 'zi':
            return self.data.strftime('%x').title()
        elif data == 'timp':
            return self.data.strftime('%X').title()
        else: 
            return self.data.strftime(format).title()
        
    def calculeaza_doar_data(self):
        return self.data.strftime('%x').title()
    
    def calculeaza_timpul(self):
        return self.data.strftime('%X').title()
    
    def string_url(self):
        return self.request.build_absolute_uri()
    
    def pagina(self):
        split_url = self.string_url().split('/', 4)
        return '/' + split_url[4].split('?')[0] if len(split_url) == 5 else 'root'
        
    def __str__(self):
        return f'''Accesare \n
                   ID accesare:{self.id} \n
                   IP: {self.ip_client} \n
                   url: {self.string_url()} \n
                   pagina: {self.pagina()} \n
                   data: {self.calculeaza_data()} \n
                   lista_parametri: {self.lista_parametri()}'''
                   
accesari = []

def gaseste_accesare(id):
    for accesare in accesari:
        if accesare.id == int(id):
            return accesare

from weasyprint import HTML
from django.template.loader import render_to_string

def fisier_pdf():
    try:
        cod_html=render_to_string("exemplu_template.html",
                {
                    "date":"Enache-Preoteasa David"
                })
        html = HTML(string=cod_html)
        # print(cod_html)
        html.write_pdf('temp.pdf')
    except Exception as e:
        print(f"Eroare: {e}")       
        # logger.error("Eroare")

def index(request):
    a = Accesare('', request)
    accesari.append(a)
    # fisier_pdf()
    categorii = Categorie.objects.all()
    return render(request, TEMPLATE_ROOT + 'index.html',
                  {
                      'categorii': categorii
                  })
    return HttpResponse(f'''
                        <html><body>
                            <p>Proiectul va conține un magazin de jocuri de societate. În funcție de cerințe, pot fi adăugate opțiuni de filtrare după vârstă recomandată, număr de jucători, dificultate sau durată.</p>
                            <p>ID Accesare: {a.id}</p>
                            <p>pagina: {a.pagina()}</p>
                        </body></html>''')

def produse(request):
    return render(request, TEMPLATE_ROOT + 'in_lucru.html')

def categorie(request, id):
    return render(request, TEMPLATE_ROOT + 'in_lucru.html')

def despre(request):
    return render(request, TEMPLATE_ROOT + 'despre.html')

def cos(request):
    return render(request, TEMPLATE_ROOT + 'in_lucru.html')

def istoric(request):
    return render(request, TEMPLATE_ROOT + 'istoric.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():  
            nume = form.cleaned_data['nume']
            prenume = form.cleaned_data['prenume']
            cnp = form.cleaned_data['cnp']
            data_nasterii = form.cleaned_data['data_nasterii']
            email = form.cleaned_data['email']
            confirmare_email = form.cleaned_data['confirmare_email']
            telefon = form.cleaned_data['telefon']
            tip_mesaj = form.cleaned_data['tip_mesaj']
            subiect = form.cleaned_data['subiect']
            mesaj = form.cleaned_data['mesaj']
            gdpr = form.cleaned_data['gdpr']
            cod_cerere = form.cleaned_data['cod_cerere']
            return redirect('mesaj_trimis')
    else:
        form = ContactForm()
    return render(request, TEMPLATE_ROOT + 'contact.html', {'form': form})

def mesaj_trimis(request):
    return render(request, TEMPLATE_ROOT + 'mesaj_trimis.html')

def info(request):
    # a = request.GET.get('data') # request.GET = dictionar cu parametrii din url
    a = Accesare('', request, request.GET)
    accesari.append(a)
    parametri = a.lista_parametri()
    data_param = request.GET.get('data')
    # url = request.build_absolute_uri()
    # pagina = '/' + request.build_absolute_uri().split('/', 4)[4].split('?')[0]
    user = User.objects.get(username='david')
    permission = None
    if user.has_perm('aplicatie_magazin_jocuri.view_brand'):
        permission = 'Utilizatorul poate adauga jocuri'
    return render(request, TEMPLATE_ROOT + 'info.html',
                  {
                      'timp': a.calculeaza_data(data = data_param),
                      'parametri': parametri,
                      'url': a.string_url(),
                      'pagina': a.pagina(),
                      'permission': permission
                  })
    return HttpResponse(f'''<html><head><title>Informații despre server</title></head><body>
                        <h1>Informații despre server</h1>
                        <div>
                            <h2>Data și ora</h2>
                            <p>{a.calculeaza_data(data = data_param)}</p>
                            <p>parametri = {parametri}</p>
                            <p>url = {a.string_url()}</p>
                            <p>pagina = {a.pagina()}</p>
                            <p>{permission}</p>
                        </div>
                        </body></html>''')
    
# return render(request, TEMPLATE_ROOT + 'contact.html', {'form': form})

def log(request):
    a = Accesare('', request, request.GET)
    accesari.append(a)
    nr_total_accesari = len(accesari)
    
    ultimele = request.GET.get('ultimele')
    accesari_param = request.GET.get('accesari')
    iduri = request.GET.getlist('iduri')
    dubluri = request.GET.get('dubluri', False)
    detalii = request.GET.get('detalii', False)
    tabel_param = request.GET.get('tabel')
    
    if a.lista_parametri():
        parametri = [i[0] for i in a.lista_parametri()]
        nr_parametri = len(parametri)
    else:
        parametri = None
        nr_parametri = 0
    
    if accesari_param != 'nr':
        accesari_param = None
    
    accesari_afisate = accesari[:]
    eroare_non_int = False
    eroare_index = False
    
    if ultimele != None:
        try:
            ultimele = int(ultimele)
            accesari_afisate = []
            for i in range(1, ultimele + 1):
                accesari_afisate.append(accesari[-i])
                print(accesari[-i])
        except ValueError:
            eroare_non_int = True
        except IndexError:
            eroare_index = True
    
    if iduri != []:
        temp = []
        for i in iduri:
            temp = temp + i.split(',')
        iduri = temp[:]
        
        if not dubluri:
            temp = []
            [temp.append(id) for id in iduri if id not in temp]
            iduri = temp[:]
        
        temp = []
        for id in iduri:
            for accesare in accesari:
                if accesare.id == int(id):
                    temp.append(accesare)
        accesari_afisate = temp[:]
        
    if tabel_param:
        id_tabel = 'id'
        parametri_tabel = 'parametri'
        data_tabel = 'data'
        url_tabel = 'url'
        pagina_tabel = 'pagina'
                    
        header = [id_tabel, parametri_tabel, data_tabel, url_tabel, pagina_tabel]
        
        print(header)
        
        tabel_param = tabel_param.split(',')
        print(tabel_param)
    
        if tabel_param[0] != 'tot':
            temp = header[:]
            for coloana in header:
                if coloana not in tabel_param:
                    temp.remove(coloana)
        
            header = temp[:]
            
        print(header)
        
        tabel_accesari = []
        for accesare in accesari:
            tabel_accesari.append({
                id_tabel: accesare.id,
                parametri_tabel: accesare.lista_parametri(),
                data_tabel: accesare.calculeaza_data(),
                url_tabel: accesare.string_url(),
                pagina_tabel: accesare.pagina(),
            })
    
        tabel_afisat = []
        for accesare in tabel_accesari:
            rand = []
            for coloana in header:
                rand.append(accesare[coloana])
            tabel_afisat.append(rand)
            
        print(tabel_afisat)
    else:
        header, tabel_afisat = None, None
        
    frecvente = {}
    pagini = ['/', '/info', '/log']
    for pagina in pagini:
        frecvente[pagina] = 0
    
    for accesare in accesari:
        frecvente[accesare.pagina()] += 1
        
    print(list(frecvente.keys()))
    print(list(frecvente.values()))
        
    max_accesare = 0
    min_accesare = frecvente[accesari[0].pagina()]
    min_pagina = accesari[0].pagina()
    for pagina in pagini:
        frecventa = frecvente[pagina]
        if frecventa > max_accesare:
            max_accesare = frecventa
            max_pagina = pagina
        elif frecventa < min_accesare:
            min_accesare = frecventa
            min_pagina = pagina
    
    return render(request, TEMPLATE_ROOT + 'log.html',
                  {
                    'parametri': parametri,
                    'nr_parametri': nr_parametri,
                    'accesari_afisate': accesari_afisate,
                    'header': header,
                    'tabel_afisat': tabel_afisat,
                    'max_pagina': max_pagina,
                    'min_pagina': min_pagina,
                    'nr_accesari': nr_total_accesari,
                    'ultimele': ultimele,
                    'detalii': detalii,
                    'accesari_param': accesari_param,
                    'tabel_param': tabel_param,
                    'eroare_non_int': eroare_non_int,
                    'eroare_index': eroare_index,
                  })
    
def accesare(request, id):
    accesare = gaseste_accesare(id)
    print('++++++++++++')
    print(accesare)
    print(id)
    
    return render(request, TEMPLATE_ROOT + 'accesare.html',
                  {
                      'accesare': accesare
                  })
    
from django.contrib import messages

def exemplu_template(request):
    messages.info(request, "Acesta este un mesaj informativ. :) ")
    messages.success(request, "Actiunea a avut succes! :D ")
    messages.warning(request, "Acesta este un avertisment. :| ")
    return render(request, "exemplu_template.html",
        {
            "titlu_tab":"Titlu fereastra",
            "titlu_articol":"Titlu afisat",
            "continut_articol":"Continut text"
        }
    )

def exemplu_template_2(request):
    return render(request,"template_2.html")

from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Ambalaj

def afis_ambalaje(request):
    nrPagina=request.GET.get("pagina")
    # veti trata situatia in care nu e dat un numar intreg
    produse=Ambalaj.objects.all()
    paginator = Paginator(produse, 5)
    mesajEroare=None
    try:
        obPagina = paginator.page(nrPagina)
    except EmptyPage:
        obPagina=None
        mesajEroare = "Nu mai sunt produse"
    return render(request, 'ambalaje.html',
                    {
                        'pagina': obPagina,
                        'eroare': mesajEroare
                    }
    )

from django.shortcuts import render, redirect
from .forms import ContactForm


from django.contrib import messages
from django.shortcuts import redirect

def redirectionare(request):
    messages.success(request, "Ai fost redirectionat!")
    return redirect('index')

from django.core.mail import send_mail

def trimite_email(request):
    send_mail(
        subject='Salutare!',
        message='Salut. Ce mai faci?',
        html_message='<h1>Salut</h1><p>Ce mai faci?</p>',
        from_email='david.django25@gmail.com',
        recipient_list=['david.django25@gmail.com'],
        fail_silently=False,
    )
    
# from django.shortcuts import render, redirect
# from .forms import CustomUserCreationForm

# def register_view(request):
#     if request.method == 'POST':
#         form = CustomUserCreationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('login')
#     else:
#         form = CustomUserCreationForm()
#     return render(request, 'aplicatie_magazin_jocuri/inregistrare.html', {'form': form})
