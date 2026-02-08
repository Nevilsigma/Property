from django.core.paginator import Paginator
from django.db.models.functions import Extract
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required

from account.models import User
from .forms import ProprieteForm, AddImgForm, ContratTypeForm, ContratForm
from .models import Propriete, Paiement, Notification, Contrat, Client, ClientProperty

from django.utils import timezone
from datetime import timedelta, date
import django.contrib.messages as messages


# Create your views here.
@login_required
def Home(request):
    properties= Propriete.objects.all().order_by('-id').filter(is_delete=False)
    client_property = ClientProperty.objects.all()
    
    now = timezone.now()
    # Note, lorsque l'on va modifier la durée du timedelta sur 1 mois, il faudra aussi le faire sur la fonction recently_add qui s'occupe de la vue des propriétés récemments ajoutés
    one_day_ago = now - timedelta(days=31) 
       
    recently_add= Propriete.objects.filter(date_added__date__gte=one_day_ago).order_by('-date_added').filter(is_delete=False)    
    recently_add_number = recently_add.count()
    
    proprietes_en_location = properties.filter(etat='en location').filter(is_delete=False).count()
    proprietes_vendus = properties.filter(etat='vendu').filter(is_delete=False).count()
    available_property = properties.filter(etat='disponible').filter(is_delete=False).count()    
    liste_des_proprietes = properties.count()
  
    context={
        'properties': properties,
        'property_sold': proprietes_vendus, 
        'property_rented' : proprietes_en_location,    
        'available_property' : available_property,
        'recently_add_number':recently_add_number,
        "liste_des_proprietes":liste_des_proprietes,
        "client_property": client_property,
    }
    
    return render(request, "propertyApp/Home.html" , context)

@login_required
def recently_add(request):
    now = timezone.now()
    
    # Note, lorsque l'on va modifier la durée du timedelta sur 1 mois, il faudra aussi le faire sur la fonction Home qui s'occupe de la vue de la page Home
    one_day_ago = now - timedelta(days=31) 
       
    recently_add= Propriete.objects.filter(date_added__date__gte=one_day_ago).order_by('-date_added').filter(is_delete=False)    
    recently = recently_add.count()

    return render (request, 'propertyApp/recently_add.html', {'properties': recently_add, 'is_recent': recently})

@login_required
def Property_list(request):
    properties = Propriete.objects.all().order_by('-id').filter(is_delete=False)
    nombreProprietes = properties.count()
    return render(request, 'propertyApp/list_properties.html', {'properties' : properties, 'nombreProperty' : nombreProprietes})


@login_required
def Property_sold(request):
    properties = Propriete.objects.filter(etat='vendu').order_by('-id').filter(is_delete=False)
    proprietes_vendus = properties.filter(etat='vendu').count()
    return render(request, 'propertyApp/property_sold.html', {'properties' : properties, 'property_sold': proprietes_vendus, })


@login_required
def Property_rented(request):
    properties = Propriete.objects.filter(etat='en location').order_by('-id').filter(is_delete=False)
    proprietes_en_location = properties.filter(etat='en location').count()
    return render(request, 'propertyApp/property_rented.html', {'properties' : properties, 'property_rented':proprietes_en_location})


@login_required
def Property_available(request):
    properties = Propriete.objects.filter(etat='disponible').order_by('-id').filter(is_delete=False)
    available_property = properties.filter(etat='disponible').count()
    return render(request, 'propertyApp/property_available.html', {'properties' : properties, 'available_property' : available_property,})


@login_required
def add_property(request):    
    client = Client.objects.all()
    if request.method == 'POST':
        form = ProprieteForm(request.POST, request.FILES)
        if form.is_valid():
            house = form.save(commit=False)
            house.user = request.user
            house.save()


            # Création de la notification
            Notification.objects.create(
                user=request.user,
                property=house,
                message=f"créé la propriété '{house.title}'",  # Notification pour l'utilisateur connecté
                category='add',  # Spécifiez la catégorie
            )
            return redirect("propertyApp:preview_house", house.id) 
    else:
        form = ProprieteForm()

    return render(request, 'propertyApp/addPro.html', {'form': form, 'clients': client})


@login_required
def edit_property(request, property_id):
    property_obj = get_object_or_404(Propriete, id=property_id)
    titre_en_gras = f"<strong>{property_obj.title}</strong>"

    if request.method == 'POST':
        form = ProprieteForm(request.POST, request.FILES, instance=property_obj)
        
        
        """ J'enregistre les anciennes informations avant modification"""
        # Titre, référence, description, prix
        old_title = property_obj.title  
        old_ref = property_obj.ref
        old_description = property_obj.description
        old_price = property_obj.price
        
        # Statut, état, type de propriété, images
        old_statut = property_obj.statut
        old_etat = property_obj.etat
        old_property_type = property_obj.property_type
        
        # les 4 images
        old_image_1 = property_obj.image
        old_image_2 = property_obj.image2
        old_image_3 = property_obj.image3
        old_image_4 = property_obj.image4
        
        # Superficie, adresse, client
        old_superficie = property_obj.superficie
        old_adresse = property_obj.adresse
        old_client = property_obj.client
        
        if form.is_valid():            
            if form.cleaned_data['title'] != old_title:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la propriété '{old_title}' en '{form.cleaned_data['title']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['ref'] != old_ref:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la référence '{old_ref}' de la propriété {property_obj.title} en '{form.cleaned_data['ref']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['description'] != old_description:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la description '{old_description}' de la propriété '{property_obj.title}' en '{form.cleaned_data['description']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['price'] != old_price:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié le prix '{old_price}' de la propriété '{property_obj.title}' en '{form.cleaned_data['price']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['statut'] != old_statut:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié le statut '{old_statut}' de la propriété '{property_obj.title}' en '{form.cleaned_data['statut']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['etat'] != old_etat:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié l'état '{old_etat}' de la propriété '{property_obj.title}' en '{form.cleaned_data['etat']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['property_type'] != old_property_type:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié le type de propriété de '{old_property_type}' à '{form.cleaned_data['property_type']}' pour la propriété '{property_obj.title}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['image'] != old_image_1:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la première image de la propriété '{property_obj.title}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['image2'] != old_image_2:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la deuxième image de la propriété '{property_obj.title}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['image3'] != old_image_3:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la troisième image de la propriété '{property_obj.title}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['image4'] != old_image_4:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la quatrième image de la propriété '{property_obj.title}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['superficie'] != old_superficie:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la superficie '{old_superficie}' de la propriété '{property_obj.title}' en '{form.cleaned_data['superficie']}' m²",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['adresse'] != old_adresse:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié l'adresse '{old_adresse}' de la propriété '{property_obj.title}' en '{form.cleaned_data['adresse']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            elif form.cleaned_data['client'] != old_client:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié le client '{old_client}' associé à la propriété '{property_obj.title}' par '{form.cleaned_data['client']}'",
                    category='edit'  # Spécifiez la catégorie
                )
            # Si aucune des conditions ci-dessus n'est remplie, on envoie une notification générique
            else:
                Notification.objects.create(
                    user=request.user,
                    property=property_obj,
                    message=f"modifié la propriété '{property_obj.title}'",
                    category='edit'  # Spécifiez la catégorie
                ) 
                
            
            house = form.save()            
            
            return redirect("propertyApp:preview_house", house.id) 
    else:
        form = ProprieteForm(instance=property_obj)

    return render(request, 'propertyApp/edit.html', {'form': form, 'property': property_obj, 'titre_en_gras': titre_en_gras})


@login_required
def delete_property(request, pk):
    property_obj = get_object_or_404(Propriete, pk=pk)
    
    if request.method == "POST":
        
        # Création de la notification              
        Notification.objects.create(
            property=property_obj,  # Associe la notification à la propriété
            user=request.user,
            message=f"supprimé la propriété '{property_obj.title}'",  # Notification pour l'utilisateur connecté
            category='delete',  # Spécifiez la catégorie
        )
        
        property_obj.is_delete = True
        property_obj.save()
        

        
        messages.success(request, "La propriété a bien été supprimée")
        return redirect('propertyApp:Home')

    return render(request, 'propertyApp/Home.html', {'property': property_obj})



@login_required
def preview_house(request, id):
    house = get_object_or_404(Propriete, id=id)
    return render(request, 'propertyApp/preview_house.html', {'house': house})  


@login_required
def image_capture_page(request, id):
    house = get_object_or_404(Propriete, id=id)
    return render(request, 'propertyApp/partials/image_capture_page.html', {'house': house}) 


def autre(request):
    return render(request, "propertyApp/sidebar.html")


@login_required
def house_search_result(request):
    if request.method == "GET":
        title_house = request.GET.get('title-house')
        ref_house = request.GET.get('ref')
        search_by_date_start = request.GET.get('date_start')
        search_by_date_end = request.GET.get('date_end')
        
        resultats = Propriete.objects.all().order_by('-date_added')

        if title_house:
            resultats = resultats.filter(title__icontains=title_house).filter(is_delete=False)
            
        if ref_house:
            resultats = resultats.filter(ref__icontains=ref_house).filter(is_delete=False)
        
        if search_by_date_start and not search_by_date_end:
            resultats = resultats.filter(date_added__date=search_by_date_start).filter(is_delete=False)

        elif search_by_date_start and search_by_date_end:
            resultats = resultats.filter(
                date_added__date__gte=search_by_date_start,
                date_added__date__lte=search_by_date_end
            ).filter(is_delete=False)
        elif not search_by_date_start and search_by_date_end:
            resultats = resultats.filter(date_added__date=search_by_date_end).filter(is_delete=False)
        
    return render(request, 'propertyApp/partials/search_house_list.html', {'properties' : resultats})



@login_required
def Notifications(request, category=None):
    if category:
        notifications = Notification.objects.filter(category=category).order_by('-created_at')
    else:
        notifications = Notification.objects.all().order_by('-created_at')
    
    notifications_number = notifications.count()
    
    context = {
        'notifications': notifications,
        'notifications_number': notifications_number,    
        'selected_category': category,                                                                                                                                                                                                                                                                                                                                                                                                                                              
    }
    
    return render(request, 'propertyApp/notifications.html', context)


@login_required
def delete_single_notif(request, pk):
    notif = get_object_or_404(Notification, id=pk)
    if request.method == "POST":
        notif.delete()
        messages.success(request, "La notification a été supprimée")
        return redirect('propertyApp:Notifications')
    return render(request, 'propertyApp/notifications.html', {'notifications': notif})


@login_required
def delete_all_notif(request):
    notifs = Notification.objects.all()
    if request.method == "POST":
        for notif in notifs:
            notif.delete()
        messages.success(request, "Toutes les notifications ont été supprimées")
        return redirect('propertyApp:Notifications')
    return render(request, 'propertyApp/notifications.html', {'notifs': notifs})



@login_required
def property_notification(request, id):
    property_obj = get_object_or_404(Propriete, id=id)
    notifications = Notification.objects.filter(property=property_obj).order_by('-id')
    
    context = {
        'property': property_obj,
        'notifications': notifications,
    }
    
    return render(request, 'propertyApp/notification_content.html', context)


@login_required
def read_notif_form(request, notid_id):
    notif = get_object_or_404(Notification, id=notid_id) 
    if request.method == 'POST':
        is_read=request.POST.get("is_active")
        notif.is_read = not notif.is_read
        notif.save()
        return redirect('propertyApp:Notifications') 
    
    
@login_required
def favorite_notif_form(request, notid_id):
    notif = get_object_or_404(Notification, id=notid_id) 
    if request.method == 'POST':
        is_favorite=request.POST.get("is_active")
        notif.is_favorite = not notif.is_favorite
        notif.save()
        return redirect('propertyApp:Notifications') 
    

@login_required
def read_notif(request):
    notif = Notification.objects.all()
    notif_is_read = notif.filter(is_read=True)
    notifications_number = notif_is_read.count()
    
    context = {
        'notifications': notif_is_read,
        'notifications_number': notifications_number,    
    }
    
    # if not notif.exists():
    #     messages.info(request, "Aucune notification non lue.")
    #     return redirect('propertyApp:Notifications')
    return render(request, 'propertyApp/notifications.html', context)
    

@login_required
def unread_notif(request):
    notif = Notification.objects.all().filter(is_read=False)
    return render(request, 'propertyApp/notifications.html', {'notifications': notif})
    

@login_required
def favorite_notif(request):
    notif = Notification.objects.all().filter(is_favorite=True)
    # if not notif.exists():
    #     messages.info(request, "Aucune notification favorite.")
    #     return redirect('propertyApp:Notifications')
    return render(request, 'propertyApp/notifications.html', {'notifications': notif})
    

@login_required
def unfavorite_notif(request):
    notif = Notification.objects.all().filter(is_favorite=False)
    return render(request, 'propertyApp/notifications.html', {'notifications': notif})
    
    
    
    

"""
    La table Contrat
"""
@login_required
# def contratType(request):
def contratType(request, property_id):
    property_obj = get_object_or_404(Propriete, id=property_id)
    # Si la propriété n'a pas de contrat, continuez avec le formulaire 
    
    if Contrat.objects.filter(property=property_obj).exists():
        messages.error(request, "Cette propriété a déjà un contrat associé.")
        return redirect('propertyApp:Home')
   
   
    # Vérifie que la propriété a un client
    if not property_obj.client:
        messages.error(request, "Aucun client n'est associé à cette propriété.")
        return redirect('propertyApp:Home')
   
    if request.method == 'POST':
        form = ContratTypeForm(request.POST)
        if form.is_valid():
            contrat_type = form.cleaned_data['contrat_type']
            # Vous pouvez ajouter ici la logique pour traiter le type de contrat sélectionné
            print("Le type de contrat sélectionné est :", contrat_type)

            contrat = Contrat.objects.create(
                contrat_type=contrat_type,
                property=property_obj,
                client=property_obj.client,  # Associe le contrat au client de la propriété
            )
            
            print(f"L'id du contrat est : {contrat.id}")
 
            return redirect('propertyApp:addContrat', contrat_id=contrat.id)  # Redirige vers la vue d'ajout de contrat
    else:
        form = ContratTypeForm()   
    return render(request, 'propertyApp/contrat/contrat_type.html', {'form': form, 'property': property_obj})


@login_required
def addContrat(request, contrat_id):
    contrat = get_object_or_404(Contrat, id=contrat_id)
    if request.method == 'POST':
        form = ContratForm(request.POST, request.FILES, instance=contrat)
        if form.is_valid():
            # Récupération des dates
            start_date = form.cleaned_data.get('start_date')
            end_date = form.cleaned_data.get('end_date')
            payement_date = form.cleaned_data.get('fixed_or_deadline_or_aquisition_date')
            purchase_date = form.cleaned_data.get('purchase_date')
            acquisition_date = payement_date  # alias pour plus de clarté

            # Vérification selon le type de contrat
            if contrat.contrat_type == 'bail':
                # 1. Vérification start_date <= end_date
                if start_date and end_date and start_date > end_date:
                    form.add_error('start_date', "La date de début de location ne peut pas être après la date de fin de location.")
                    form.add_error('end_date', "La date de fin de location ne peut pas être avant la date de début de location.")

                # 2. Vérification payement_date ne dépasse pas d'un an start_date ou end_date
                one_year = timedelta(days=365)
                if payement_date:
                    if start_date and (payement_date - start_date > one_year):
                        form.add_error('fixed_or_deadline_or_aquisition_date', "La date de paiement ne doit pas dépasser d'une année la date de début de location.")
                    if end_date and (payement_date - end_date > one_year):
                        form.add_error('fixed_or_deadline_or_aquisition_date', "La date de paiement ne doit pas dépasser d'une année la date de fin de location.")

            elif contrat.contrat_type == 'vente':
                # 3. Vérification achat < acquisition
                if purchase_date and acquisition_date and purchase_date > acquisition_date:
                    # msg = "Une propriété ne peut être acquise tant qu'elle n'est pas achetée (la date d'achat ne doit pas venir après la date d'acquisition)."
                    msg = "la date d'achat ne doit pas venir après la date d'acquisition."
                    form.add_error('purchase_date', msg)
                    form.add_error('fixed_or_deadline_or_aquisition_date', msg)

            # Si erreurs, on réaffiche le formulaire avec les messages
            if form.errors:
                return render(request, 'propertyApp/contrat/add_contrat.html', {'form': form, 'contrat': contrat})

            # Si tout est OK, on sauvegarde
            contrat = form.save()
            return redirect('propertyApp:Home')
    else:
        form = ContratForm(instance=contrat)
    return render(request, 'propertyApp/contrat/add_contrat.html', {'form': form, 'contrat': contrat})




def editContrat(request, contrat_id):
    contrat_obj = get_object_or_404(Contrat, id=contrat_id)
    form = ContratForm(instance=contrat_obj)
    
    if request.method == 'POST':
        form = ContratForm(request.POST, instance=contrat_obj)
        if form.is_valid():
            form.save()
            # return redirect('propertyApp:list_contrat')
        else:
            form = ContratForm(instance=contrat_obj)
            print(form.errors.as_json())
    return render(request, "propertyApp/contrat/edit_contrat.html", {"form": form, "contrat": contrat_obj})
    

#  La vue addContrat sans la validation des dates !! 
# def addContrat(request, contrat_id):
#     contrat = get_object_or_404(Contrat, id=contrat_id)
#     if request.method == 'POST':
#         form = ContratForm(request.POST, instance=contrat) 
#         if form.is_valid():
#             contrat = form.save()
#             messages.success(request, "Le contrat a été ajouté avec succès.")
#             return redirect('propertyApp:Home')
#     else:
#         form = ContratForm()
#     return render(request, 'propertyApp/contrat/add_contrat.html', {'form': form, 'contrat': contrat})