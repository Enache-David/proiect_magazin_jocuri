from django.contrib import admin
from django.http import HttpResponse
from django.utils.html import format_html
from .models import Ambalaj
from .models import Joc
from .models import Categorie
from .models import Brand
from .models import CompaniePartenera
from .models import Premiu

def marcheaza_abstracta(modeladmin, request, queryset):
    queryset.update(abstracta=True)
    
def marcheaza_nonabstracta(modeladmin, request, queryset):
    queryset.update(abstracta=False)
    
# Register your models here.

class AmbalajAdmin(admin.ModelAdmin):
    list_display = ['nume', 'culoare', 'nivel_rezistenta']
    ordering = ['-culoare']
    
class JocAdmin(admin.ModelAdmin):
    @admin.display()
    def pret_formatat(self, obj):
        if obj.pret:
            return format_html('<i><p style="color:red;">{}</p></i>',
                               obj.pret)
        return None
        
    list_display = ['nume', 'pret', 'brand', 'nr_min_max_jucatori', 'varsta_minima', 'durata', 'timp_adaugare']
    ordering = ['pret']
    exclude = ['timp_adaugare']
    search_fields = ['nume', 'descriere']
    search_help_text = 'Caută după nume sau descriere'
    list_filter = ['pret', 'varsta_minima', 'durata', 'brand']
    list_per_page = 5
    fieldsets = [
        ('Date obligatorii', {
            'fields': ['nume', 'pret']
        }),
        ('Date opționale', {
            'fields': ['categorii', 'brand', 'companie_partenera', 'descriere', 'nr_min_max_jucatori', 'varsta_minima', 'durata', 'imagine'],
            'classes': ['collapse']
        })
    ]
    
class CategorieAdmin(admin.ModelAdmin):        
    list_display = ['nume', 'descriere', 'culoare', 'abstracta', 'sigla']
    ordering = ['nume']
    search_fields = ['nume', 'descriere']
    search_help_text = 'Caută după nume sau descriere'
    actions = [marcheaza_abstracta, marcheaza_nonabstracta]

class BrandAdmin(admin.ModelAdmin):
    list_display = ['nume', 'descriere', 'data_infiintare', 'sigla']
    search_fields = ['nume', 'descriere']
    search_help_text = 'Caută după nume sau descriere'
    
class PremiuAdmin(admin.ModelAdmin):
    list_display = ['nume', 'an']
    search_fields = ['nume', 'an']
    search_help_text = 'Caută după nume sau an'
    
    
admin.site.register(Ambalaj, AmbalajAdmin)
admin.site.register(Joc, JocAdmin)
admin.site.register(Categorie, CategorieAdmin)
admin.site.register(Brand, BrandAdmin)
admin.site.register(CompaniePartenera)
admin.site.register(Premiu, PremiuAdmin)

admin.site.site_header = 'Panou de administrare site'
admin.site.site_title = 'BGU - Administrare'
admin.site.index_title = 'Bine ai venit în panoul de administrare'
admin.site.site_url = '/aplicatie_magazin_jocuri'