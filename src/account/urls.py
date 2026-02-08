from django.urls import path
from django.contrib.auth import views as authViews
from . import views


app_name = 'account'


urlpatterns = [
    path('login/', views.log_in, name='login'),
    path('logout/', views.log_out, name='logout'),
    path('profil/', views.profil, name='profil'),
    path("change_image/", views.change_image, name='change_image'),
    
    path('add_member/', views.add_member, name='add_member'),
    path('list_members/', views.list_members, name='list_members'),
    path('list_members_2/', views.list_members_2, name='list_members_2'),
    path('change_user_status/<int:user_id>/', views.change_user_status, name='change_user_status'),
    
    
    path('change_password/', views.password_change,name='change_password'),
    path('reset_password/', views.password_reset, name='reset_password'),
    
    path('edit_profil/<int:user_id>', views.edit_profil, name='edit_profil'),
    path('user-search-result/', views.user_search_result, name='user_search_result'),
    path('delete/<int:pk>/', views.delete_member, name='delete_member'),
]