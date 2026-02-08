from django.urls import path
from django.conf.urls.static import static
from property_project import settings


from . import views

app_name = 'clients'

urlpatterns = [
    path('clients_list/', views.clients_list, name='clients_list'),
    path('add_client/<int:property_id>', views.add_client, name='add_client'),
    path('add_client_without_property/', views.add_client_without_property, name='add_client_without_property'),
    
    path('edit_client/<int:client_id>/', views.edit_client, name='edit_client'),
    path('delete_client/<int:client_id>/', views.delete_client, name='delete_client'),
    path('client-search-result/', views.client_search_result, name='client_search_result'),
    
]

