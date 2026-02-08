from django.contrib import admin
from .models import Propriete,Paiement,Contrat ,EtatDesLieux, Notification, ClientProperty

# Register your models here.

class propertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'client', 'date_added', 'user')
    list_filter = ('date_added', 'user')
    # search_fields = ('title', 'user')


class ContratAdmin(admin.ModelAdmin):
    list_display = ('property', 'id', 'contrat_type', 'created_at', 'client')
    list_filter = ('created_at',)
    # search_fields = ('property__title', 'contrat_type')

# admin.site.register(Propriete, propertyAdmin)
admin.site.register(Propriete, propertyAdmin)
admin.site.register(Paiement)
admin.site.register(EtatDesLieux)
admin.site.register(Notification)
admin.site.register(ClientProperty)
admin.site.register(Contrat, ContratAdmin)
