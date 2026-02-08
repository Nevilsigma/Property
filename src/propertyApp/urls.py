from django.urls import path
from django.conf.urls.static import static
from property_project import settings

from . import views, models
app_name ='propertyApp'

urlpatterns = [
    path('', views.Home, name = 'Home'),
    path('add/', views.add_property, name = 'add'),
    path('delete/<int:pk>/', views.delete_property, name='delete'),
    path('edit/<int:property_id>/', views.edit_property, name = 'edit'),
    path('preview-house/<int:id>/', views.preview_house, name='preview_house'),
    
    
    path('recently_add/', views.recently_add, name = 'recently_add'),
    path('property-list/', views.Property_list, name = 'PropertyList'),
    path('property-sold/', views.Property_sold, name = 'PropertySold'),
    path('property-rented/', views.Property_rented, name = 'PropertyRented'),
    path('property-available/', views.Property_available, name = 'PropertyAvailable'),
    
    
    path('autre/', views.autre, name='autre'),
    path('house-search-result/', views.house_search_result, name='house_search_result'),
    path('image_capture_page/<int:id>/', views.image_capture_page, name='image_capture_page'),
    
    
    path('notifications/', views.Notifications, name = 'Notifications'),
    path('notifications/<str:category>/', views.Notifications, name='NotificationsByCategory'),
    path('property_notification/<int:id>/', views.property_notification ,name = 'property_notification'),
    
    path('delete-All-notif/', views.delete_all_notif, name='delete_all_notif'),
    path('delete-single-notif/<int:pk>/', views.delete_single_notif, name='delete_single_notif'),
    
    # is read and is favorite
    path('read_notif_form/<int:user_id>/', views.read_notif_form, name='read_notif_form'),
    path('favorite_notif_form/<int:user_id>/', views.favorite_notif_form, name='favorite_notif_form'),
    
    
    path('read_notif/', views.read_notif, name='read_notif'),
    path('unread_notif/', views.unread_notif, name='unread_notif'),
    
    path('unfavorite_notif/', views.unfavorite_notif, name='unfavorite_notif'),
    path('favorite_notif/', views.favorite_notif, name='favorite_notif'),
    
    
    
    # path('delete-notif/<int:id>/', views.Delete_Notif, name='delete_notif'),
    # path('delete/<int:pk>/', views.ProprieteDeleteView.as_view(), name='delete' )


    # """ CONTRAT """
    path('contrat/contratType/<int:property_id>/', views.contratType, name='contratType'),
    path('contrat/add_contrat/<int:contrat_id>/', views.addContrat, name='addContrat'),
    path('contrat/edit_contrat/<int:contrat_id>/', views.editContrat, name='editContrat'),

]

if settings.DEBUG:
    urlpatterns+= static(
    settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
)